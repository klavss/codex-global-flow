#!/usr/bin/env python3
from __future__ import annotations

import argparse
import filecmp
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from sync_check import (
    WorkflowSettings,
    detect_default_trunk,
    github_remote_names,
    load_workflow_settings,
    workflow_config_path,
    workflow_config_findings,
    write_workflow_settings,
)


class RepoKitError(Exception):
    pass


WORKFLOW_AGENT_NAMES = (
    "planner",
    "clean_slate_reviewer",
    "architecture_reviewer",
    "code_reviewer",
    "qa_reviewer",
    "docs_researcher",
    "context_keeper",
)

WORKFLOW_TEMPLATE_NAMES = (
    "working-memory.md",
    "plan.md",
    "research-note.md",
    "review-report.md",
    "test-report.md",
    "backlog.md",
    "release-rollout-note.md",
)

REPO_KIT_COPY_PATHS = (
    "AGENTS.md",
    ".codex",
    ".agents/skills/botbrigade",
    ".agents/skills/botbrigade-plan",
    ".agents/skills/botbrigade-review",
    "docs/workflow.md",
    "docs/task-packets.md",
    "docs/execution/templates",
    "docs/adr/ADR-template.md",
    "scripts/workflow",
)

REPO_KIT_REQUIRED_FILES = (
    "AGENTS.md",
    ".codex/config.toml",
    ".codex/workflow.toml",
    ".agents/skills/botbrigade/SKILL.md",
    ".agents/skills/botbrigade-plan/SKILL.md",
    ".agents/skills/botbrigade-review/SKILL.md",
    "docs/workflow.md",
    "docs/task-packets.md",
    "docs/adr/ADR-template.md",
    "scripts/workflow/common.sh",
    "scripts/workflow/setup-worktree.sh",
    "scripts/workflow/init-task-packet.sh",
    "scripts/workflow/validate-worktree.sh",
    "scripts/workflow/preflight.sh",
    "scripts/workflow/ship-check.sh",
    "scripts/workflow/run-repo-tests.sh",
    "scripts/workflow/sync-check.sh",
    "scripts/workflow/sync_check.py",
    "scripts/workflow/workflow_guard.py",
    "scripts/workflow/repo_kit.py",
)

IGNORED_NAMES = {".git", "__pycache__", ".pytest_cache", ".DS_Store"}
EXPECTED_SKILL_PATHS = {
    "../.agents/skills/botbrigade",
    "../.agents/skills/botbrigade-plan",
    "../.agents/skills/botbrigade-review",
}


def repo_root_from_here() -> Path:
    return Path(__file__).resolve().parents[2]


def run_git(repo_root: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(repo_root), *args],
        capture_output=True,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        raise RepoKitError(completed.stderr.strip() or f"git {' '.join(args)} failed")
    return completed.stdout.strip()


def resolve_repo_path(path_text: str | None, default: Path) -> Path:
    candidate = Path(path_text).resolve() if path_text else default.resolve()
    if not candidate.exists():
        raise RepoKitError(f"Repo path does not exist: {candidate}")
    return candidate


def require_git_repo(repo_path: Path) -> Path:
    top_level = run_git(repo_path, "rev-parse", "--show-toplevel")
    return Path(top_level).resolve()


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def remove_path(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
        return
    if path.is_dir():
        shutil.rmtree(path)


def confirm_or_exit(yes: bool) -> None:
    if yes:
        return
    response = input("Proceed with these changes? [y/N] ").strip().lower()
    if response not in {"y", "yes"}:
        raise RepoKitError("Repo-kit update cancelled.")


def iter_repo_kit_files(source_repo: Path) -> list[tuple[Path, str]]:
    entries: list[tuple[Path, str]] = []
    for relative_path in REPO_KIT_COPY_PATHS:
        source_path = source_repo / relative_path
        if not source_path.exists():
            raise RepoKitError(f"Repo-kit source path is missing: {source_path}")
        if source_path.is_dir():
            for child in sorted(source_path.rglob("*")):
                if child.is_dir():
                    continue
                if any(part in IGNORED_NAMES for part in child.parts):
                    continue
                if child.name.endswith(".pyc"):
                    continue
                entries.append((child, child.relative_to(source_repo).as_posix()))
            continue
        entries.append((source_path, relative_path))
    return entries


def file_contents_match(source_path: Path, target_path: Path) -> bool:
    if not target_path.exists() or target_path.is_dir():
        return False
    return filecmp.cmp(source_path, target_path, shallow=False)


def plan_repo_kit_sync(source_repo: Path, target_repo: Path, *, overwrite: bool) -> tuple[list[dict[str, str]], list[str]]:
    actions: list[dict[str, str]] = []
    conflicts: list[str] = []

    for source_path, relative_path in iter_repo_kit_files(source_repo):
        target_path = target_repo / relative_path
        if relative_path == ".codex/workflow.toml" and target_path.exists():
            actions.append({"action": "keep", "path": relative_path})
            continue
        if not (target_path.exists() or target_path.is_symlink()):
            actions.append({"action": "create", "path": relative_path})
            continue
        if target_path.is_dir():
            conflicts.append(relative_path)
            continue
        if file_contents_match(source_path, target_path):
            actions.append({"action": "keep", "path": relative_path})
            continue
        if overwrite:
            actions.append({"action": "update", "path": relative_path})
            continue
        conflicts.append(relative_path)

    return actions, conflicts


def apply_repo_kit_sync(source_repo: Path, target_repo: Path, actions: list[dict[str, str]]) -> None:
    for action in actions:
        if action["action"] not in {"create", "update"}:
            continue
        relative_path = action["path"]
        source_path = source_repo / relative_path
        target_path = target_repo / relative_path
        if target_path.exists() or target_path.is_symlink():
            remove_path(target_path)
        ensure_parent(target_path)
        shutil.copy2(source_path, target_path)


def summarize_repo_kit_changes(actions: list[dict[str, str]]) -> dict[str, int]:
    summary = {"create": 0, "update": 0, "keep": 0}
    for action in actions:
        summary[action["action"]] = summary.get(action["action"], 0) + 1
    return summary


def print_summary(heading: str, lines: list[str]) -> None:
    print(heading)
    print("=" * len(heading))
    for line in lines:
        print(line)


def build_summary(
    *,
    command_name: str,
    source_repo: Path,
    target_repo: Path,
    actions: list[dict[str, str]],
    conflicts: list[str],
    overwrite: bool,
) -> list[str]:
    summary = summarize_repo_kit_changes(actions)
    lines = [
        f"- Command: {command_name}",
        f"- Source repo: {source_repo}",
        f"- Target repo: {target_repo}",
        f"- Overwrite managed files: {'yes' if overwrite else 'no'}",
        f"- Files to create: {summary['create']}",
        f"- Files to update: {summary['update']}",
        f"- Files already matching: {summary['keep']}",
        "- Live task packets under docs/execution/tasks/ are never touched by this command.",
    ]
    if conflicts:
        lines.append(f"- Conflicts: {len(conflicts)}")
        for relative_path in conflicts[:10]:
            lines.append(f"  - {relative_path}")
        if len(conflicts) > 10:
            lines.append(f"  - ... {len(conflicts) - 10} more")
    return lines


def repo_kit_required_files() -> list[str]:
    required = list(REPO_KIT_REQUIRED_FILES)
    required.extend(f".codex/agents/{name}.toml" for name in WORKFLOW_AGENT_NAMES)
    required.extend(f"docs/execution/templates/{name}" for name in WORKFLOW_TEMPLATE_NAMES)
    return required


def help_command_findings(repo_root: Path) -> list[str]:
    findings: list[str] = []
    commands = [
        [sys.executable, "scripts/workflow/repo_kit.py", "--help"],
        ["./scripts/workflow/setup-worktree.sh", "--help"],
        ["./scripts/workflow/init-task-packet.sh", "--help"],
        ["./scripts/workflow/validate-worktree.sh", "--help"],
        ["./scripts/workflow/preflight.sh", "--help"],
        ["./scripts/workflow/ship-check.sh", "--help"],
        ["./scripts/workflow/sync-check.sh", "--help"],
    ]
    for command in commands:
        result = subprocess.run(
            command,
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=False,
        )
        combined = (result.stdout + result.stderr).lower()
        if result.returncode != 0 or "usage:" not in combined:
            findings.append(f"Help command failed: {' '.join(command)}")
    return findings


def config_findings(repo_root: Path) -> list[str]:
    findings: list[str] = []
    config_path = repo_root / ".codex" / "config.toml"
    if not config_path.exists():
        return findings

    config_text = config_path.read_text(encoding="utf-8")
    config = tomllib.loads(config_text)
    agents = config.get("agents", {})
    registered_agent_names = {name for name, value in agents.items() if isinstance(value, dict)}
    expected_agents = set(WORKFLOW_AGENT_NAMES)
    if registered_agent_names != expected_agents:
        findings.append(
            f".codex/config.toml registers {sorted(registered_agent_names)} instead of {sorted(expected_agents)}."
        )

    skills = config.get("skills", {}).get("config", [])
    enabled_paths = {entry["path"] for entry in skills if entry.get("enabled")}
    if enabled_paths != EXPECTED_SKILL_PATHS:
        findings.append(".codex/config.toml does not enable the expected BotBrigade skills.")

    features = config.get("features", {})
    if "codex_hooks" in features:
        findings.append(".codex/config.toml still declares `features.codex_hooks`.")

    return findings


def marker_findings(repo_root: Path) -> list[str]:
    findings: list[str] = []
    marker_expectations = {
        "AGENTS.md": (
            "docs/execution/tasks/<task-id>/",
            "./scripts/workflow/preflight.sh",
            "./scripts/workflow/ship-check.sh",
        ),
        "docs/workflow.md": (
            "setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate",
            "python3 scripts/workflow/repo_kit.py init",
            "python3 scripts/workflow/repo_kit.py doctor",
        ),
        "docs/task-packets.md": (
            "docs/execution/tasks/<task-id>/",
            "working-memory.md",
            "plan.md",
        ),
    }
    for relative_path, markers in marker_expectations.items():
        target_path = repo_root / relative_path
        if not target_path.exists():
            continue
        text = target_path.read_text(encoding="utf-8")
        for marker in markers:
            if marker not in text:
                findings.append(f"Missing contract marker in {relative_path}: {marker}")
    return findings


def doctor_findings(repo_root: Path) -> list[str]:
    findings: list[str] = []

    for relative_path in repo_kit_required_files():
        if not (repo_root / relative_path).exists():
            findings.append(f"Missing required repo-kit file: {relative_path}")

    tasks_dir = repo_root / "docs" / "execution" / "tasks"
    if not tasks_dir.is_dir():
        findings.append("Missing required repo-kit directory: docs/execution/tasks")

    findings.extend(config_findings(repo_root))
    findings.extend(workflow_config_findings(repo_root))
    findings.extend(marker_findings(repo_root))
    findings.extend(help_command_findings(repo_root))
    return findings


def resolve_collaboration_mode(mode: str) -> str:
    if mode == "auto":
        return "solo"
    return mode


def desired_workflow_settings(target_repo: Path, args: argparse.Namespace) -> WorkflowSettings:
    config_path = workflow_config_path(target_repo)
    if (
        config_path.exists()
        and args.collaboration == "auto"
        and args.trunk_branch is None
        and args.remote_name == "origin"
    ):
        return load_workflow_settings(target_repo)

    collaboration_mode = resolve_collaboration_mode(args.collaboration)
    trunk_branch = args.trunk_branch or detect_default_trunk(target_repo, args.remote_name)
    return WorkflowSettings(
        collaboration_mode=collaboration_mode,
        remote_name=args.remote_name,
        trunk_branch=trunk_branch,
    )


def init_repo_kit(args: argparse.Namespace) -> int:
    source_repo = require_git_repo(resolve_repo_path(args.source, repo_root_from_here()))
    target_repo = require_git_repo(resolve_repo_path(args.repo, Path.cwd()))

    actions, conflicts = plan_repo_kit_sync(source_repo, target_repo, overwrite=args.overwrite)
    heading = "Dry-run repo-kit init" if args.dry_run else "Repo-kit init"
    print_summary(
        heading,
        build_summary(
            command_name="init",
            source_repo=source_repo,
            target_repo=target_repo,
            actions=actions,
            conflicts=conflicts,
            overwrite=args.overwrite,
        ),
    )

    if conflicts:
        raise RepoKitError("Repo-kit init found conflicting files. Re-run with `--overwrite` only if that is intentional.")
    if args.dry_run:
        return 0

    confirm_or_exit(args.yes)
    apply_repo_kit_sync(source_repo, target_repo, actions)
    (target_repo / "docs" / "execution" / "tasks").mkdir(parents=True, exist_ok=True)
    workflow_settings = desired_workflow_settings(target_repo, args)
    write_workflow_settings(target_repo, workflow_settings)
    print("Repo workflow kit init complete.")
    print("Trust the repo, run `python3 scripts/workflow/repo_kit.py doctor`, then start the task with `./scripts/workflow/setup-worktree.sh`.")
    print(
        f"Collaboration mode: {workflow_settings.collaboration_mode} "
        f"(remote `{workflow_settings.remote_name}`, trunk `{workflow_settings.trunk_branch}`)."
    )
    github_remotes = github_remote_names(target_repo)
    if args.collaboration == "auto" and github_remotes:
        print(
            "GitHub remote detected. The repo still defaulted to `solo` mode. "
            "Use `--collaboration co-op` when shared GitHub or shared deploy truth should be enforced."
        )
    if workflow_settings.collaboration_mode == "co-op" and not github_remotes:
        print(
            "Co-op mode is enabled without a detected GitHub remote. "
            "That is allowed, but sync checks will expect the configured shared remote to exist."
        )
    return 0


def doctor_repo_kit(args: argparse.Namespace) -> int:
    target_repo = require_git_repo(resolve_repo_path(args.repo, Path.cwd()))
    findings = doctor_findings(target_repo)
    settings = load_workflow_settings(target_repo)

    print(f"Repo workflow kit doctor for `{target_repo}`")
    if findings:
        print("Result: failed")
        for finding in findings:
            print(f"- {finding}")
        return 1

    print("Result: passed")
    print("Repo workflow kit surfaces are present and the lean contract is intact.")
    print(
        f"Collaboration mode: {settings.collaboration_mode} "
        f"(remote `{settings.remote_name}`, trunk `{settings.trunk_branch}`)."
    )
    print("Use `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate` for non-trivial task start.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Bootstrap or validate the repo workflow kit.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="Bootstrap the repo workflow kit into a repo.")
    init_parser.add_argument("--repo", help="Path to the target Git repo. Defaults to the current directory.")
    init_parser.add_argument("--source", help="Path to the source workflow-kit checkout. Defaults to this checkout.")
    init_parser.add_argument("--overwrite", action="store_true", help="Replace conflicting managed files.")
    init_parser.add_argument("--dry-run", action="store_true", help="Print planned changes only.")
    init_parser.add_argument("--yes", action="store_true", help="Skip confirmation prompts.")
    init_parser.add_argument(
        "--collaboration",
        choices=["auto", "solo", "co-op"],
        default="auto",
        help="Choose `co-op` only for repos where shared GitHub or deploy truth should be enforced.",
    )
    init_parser.add_argument(
        "--remote-name",
        default="origin",
        help="Shared remote name used when `co-op` mode is enabled.",
    )
    init_parser.add_argument(
        "--trunk-branch",
        help="Designated long-lived trunk branch. Defaults to the remote HEAD branch when detectable, otherwise `main`.",
    )

    doctor_parser = subparsers.add_parser("doctor", help="Validate that the repo workflow kit is healthy.")
    doctor_parser.add_argument("--repo", help="Path to the target Git repo. Defaults to the current directory.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "init":
        return init_repo_kit(args)
    return doctor_repo_kit(args)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RepoKitError as exc:
        print(f"REPO KIT ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
