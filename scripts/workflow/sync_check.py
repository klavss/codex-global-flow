#!/usr/bin/env python3
from __future__ import annotations

import argparse
import subprocess
import sys
import tomllib
from dataclasses import dataclass, field
from pathlib import Path


VALID_COLLABORATION_MODES = {"solo", "co-op"}


@dataclass(frozen=True)
class WorkflowSettings:
    collaboration_mode: str = "solo"
    remote_name: str = "origin"
    trunk_branch: str = "main"


@dataclass(frozen=True)
class SyncFinding:
    rule_id: str
    severity: str
    summary: str
    fix: str


@dataclass
class SyncAudit:
    phase: str
    settings: WorkflowSettings
    current_branch: str
    head_sha: str
    remote_ref: str
    remote_sha: str | None
    worktree_clean: bool
    deployed_branch: str | None
    deployed_sha: str | None
    findings: list[SyncFinding] = field(default_factory=list)

    @property
    def drift_class(self) -> str:
        if any(finding.severity == "error" for finding in self.findings):
            return "major"
        if self.findings:
            return "minor"
        return "none"

    @property
    def summary_line(self) -> str:
        remote_sha = self.remote_sha or "missing"
        deploy_branch = self.deployed_branch or "unchecked"
        deploy_sha = self.deployed_sha or "unchecked"
        worktree = "clean" if self.worktree_clean else "dirty"
        return (
            f"state-audit({self.phase}): mode={self.settings.collaboration_mode} "
            f"trunk={self.remote_ref}@{remote_sha} branch={self.current_branch} "
            f"local={worktree} deploy={deploy_sha}({deploy_branch}) drift={self.drift_class}"
        )


def run_git(
    repo_root: Path,
    *args: str,
    check: bool = True,
) -> subprocess.CompletedProcess[str]:
    completed = subprocess.run(
        ["git", "-C", str(repo_root), *args],
        capture_output=True,
        text=True,
        check=False,
    )
    if check and completed.returncode != 0:
        raise subprocess.CalledProcessError(
            completed.returncode,
            completed.args,
            output=completed.stdout,
            stderr=completed.stderr,
        )
    return completed


def git_stdout(repo_root: Path, *args: str) -> str:
    return run_git(repo_root, *args).stdout.strip()


def workflow_config_path(repo_root: Path) -> Path:
    return repo_root / ".codex" / "workflow.toml"


def render_workflow_settings(settings: WorkflowSettings) -> str:
    return (
        "# Repo-local workflow defaults copied by repo_kit.\n"
        "#\n"
        "# `solo` keeps the lean default.\n"
        "# Switch to `co-op` when multiple people or multiple Codex instances can\n"
        "# change code in the same GitHub-backed repo.\n\n"
        "[collaboration]\n"
        f'mode = "{settings.collaboration_mode}"\n'
        f'remote_name = "{settings.remote_name}"\n'
        f'trunk_branch = "{settings.trunk_branch}"\n'
    )


def load_workflow_settings(repo_root: Path) -> WorkflowSettings:
    path = workflow_config_path(repo_root)
    if not path.exists():
        return WorkflowSettings()

    data = tomllib.loads(path.read_text(encoding="utf-8"))
    section = data.get("collaboration", {})
    mode = str(section.get("mode", "solo")).strip()
    remote_name = str(section.get("remote_name", "origin")).strip()
    trunk_branch = str(section.get("trunk_branch", "main")).strip()
    return WorkflowSettings(
        collaboration_mode=mode or "solo",
        remote_name=remote_name or "origin",
        trunk_branch=trunk_branch or "main",
    )


def workflow_config_findings(repo_root: Path) -> list[str]:
    findings: list[str] = []
    path = workflow_config_path(repo_root)
    if not path.exists():
        return findings

    try:
        settings = load_workflow_settings(repo_root)
    except tomllib.TOMLDecodeError as exc:
        return [f".codex/workflow.toml is not valid TOML: {exc}"]

    if settings.collaboration_mode not in VALID_COLLABORATION_MODES:
        findings.append(
            ".codex/workflow.toml must set collaboration.mode to `solo` or `co-op`."
        )
    if not settings.remote_name:
        findings.append(".codex/workflow.toml must set a non-empty collaboration.remote_name.")
    if not settings.trunk_branch:
        findings.append(".codex/workflow.toml must set a non-empty collaboration.trunk_branch.")
    return findings


def write_workflow_settings(repo_root: Path, settings: WorkflowSettings) -> None:
    path = workflow_config_path(repo_root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_workflow_settings(settings), encoding="utf-8")


def detect_repo_root(explicit_repo_root: str | None) -> Path:
    if explicit_repo_root:
        repo_root = Path(explicit_repo_root).resolve()
        if not repo_root.exists():
            raise SystemExit(f"Repo root does not exist: {repo_root}")
        return repo_root

    try:
        return Path(git_stdout(Path.cwd(), "rev-parse", "--show-toplevel"))
    except subprocess.CalledProcessError as exc:
        raise SystemExit("Run this command inside the repo, or pass `--repo-root`.") from exc


def current_branch(repo_root: Path) -> str:
    try:
        return git_stdout(repo_root, "symbolic-ref", "--quiet", "--short", "HEAD")
    except subprocess.CalledProcessError:
        return "detached-head"


def short_head_sha(repo_root: Path) -> str:
    try:
        return git_stdout(repo_root, "rev-parse", "--short", "HEAD")
    except subprocess.CalledProcessError:
        return "unborn-head"


def list_remote_urls(repo_root: Path) -> dict[str, str]:
    completed = run_git(repo_root, "remote", check=False)
    if completed.returncode != 0:
        return {}

    remotes: dict[str, str] = {}
    for name in (line.strip() for line in completed.stdout.splitlines() if line.strip()):
        url_result = run_git(repo_root, "remote", "get-url", name, check=False)
        if url_result.returncode == 0:
            remotes[name] = url_result.stdout.strip()
    return remotes


def github_remote_names(repo_root: Path) -> list[str]:
    names: list[str] = []
    for name, url in list_remote_urls(repo_root).items():
        normalized = url.lower()
        if "github.com" in normalized:
            names.append(name)
    return sorted(names)


def detect_default_trunk(repo_root: Path, remote_name: str = "origin") -> str:
    head_ref = f"refs/remotes/{remote_name}/HEAD"
    remote_head = run_git(repo_root, "symbolic-ref", "--quiet", "--short", head_ref, check=False)
    if remote_head.returncode == 0:
        value = remote_head.stdout.strip()
        if "/" in value:
            return value.split("/", 1)[1]

    branch = current_branch(repo_root)
    if branch not in {"", "detached-head"}:
        return branch
    return "main"


def merged_stale_local_branches(repo_root: Path, remote_ref: str, current: str, trunk: str) -> list[str]:
    branch_result = run_git(
        repo_root,
        "for-each-ref",
        "--format=%(refname:short)",
        "refs/heads",
        check=False,
    )
    if branch_result.returncode != 0:
        return []

    stale: list[str] = []
    for branch in (line.strip() for line in branch_result.stdout.splitlines() if line.strip()):
        if branch in {current, trunk}:
            continue
        merged = run_git(repo_root, "merge-base", "--is-ancestor", branch, remote_ref, check=False)
        if merged.returncode == 0:
            stale.append(branch)
    return stale


def run_sync_audit(
    repo_root: Path,
    phase: str,
    *,
    deployed_branch: str | None = None,
    deployed_sha: str | None = None,
    allow_deploy_exception: bool = False,
    fetch: bool = True,
) -> SyncAudit:
    settings = load_workflow_settings(repo_root)
    branch = current_branch(repo_root)
    head_sha = short_head_sha(repo_root)
    remote_ref = f"{settings.remote_name}/{settings.trunk_branch}"
    worktree_clean = run_git(repo_root, "status", "--porcelain", check=False).stdout.strip() == ""
    findings: list[SyncFinding] = []

    remotes = list_remote_urls(repo_root)
    remote_sha: str | None = None

    if settings.collaboration_mode == "co-op":
        if settings.remote_name not in remotes:
            findings.append(
                SyncFinding(
                    "WF-SYNC-REMOTE",
                    "error",
                    f"Co-op mode expects a reachable Git remote named `{settings.remote_name}`.",
                    "Add the shared remote, or switch `.codex/workflow.toml` back to `solo` until the repo is truly shared.",
                )
            )
        elif fetch:
            fetch_result = run_git(repo_root, "fetch", settings.remote_name, "--prune", check=False)
            if fetch_result.returncode != 0:
                findings.append(
                    SyncFinding(
                        "WF-SYNC-REMOTE",
                        "error",
                        f"Failed to refresh `{settings.remote_name}` before the sync audit: {fetch_result.stderr.strip() or 'unknown git fetch error'}.",
                        f"Fix the remote connection, then rerun `./scripts/workflow/sync-check.sh {phase}`.",
                    )
                )

        remote_sha_result = run_git(repo_root, "rev-parse", "--short", remote_ref, check=False)
        if remote_sha_result.returncode == 0:
            remote_sha = remote_sha_result.stdout.strip()
        elif settings.remote_name in remotes:
            findings.append(
                SyncFinding(
                    "WF-SYNC-REMOTE",
                    "error",
                    f"Co-op mode expects the designated trunk ref `{remote_ref}` to exist.",
                    "Push or fetch the shared trunk branch, or update `.codex/workflow.toml` to the correct trunk branch name.",
                )
            )

        if phase == "start" and not worktree_clean:
            findings.append(
                SyncFinding(
                    "WF-SYNC-DIRTY",
                    "error",
                    "Start-of-session sync checks require a clean worktree in co-op mode.",
                    "Commit, stash, or discard the local edits you fully understand, then rerun `./scripts/workflow/sync-check.sh start`.",
                )
            )

        if remote_sha:
            merge_base_result = run_git(repo_root, "merge-base", "HEAD", remote_ref, check=False)
            merge_base = merge_base_result.stdout.strip() if merge_base_result.returncode == 0 else ""
            if merge_base != remote_sha:
                findings.append(
                    SyncFinding(
                        "WF-SYNC-BRANCH",
                        "error",
                        f"The current checkout is not reconciled with the latest `{remote_ref}`.",
                        f"Rebase or merge `{remote_ref}` into the working branch, rerun proof as needed, then rerun `./scripts/workflow/sync-check.sh {phase}`.",
                    )
                )

            if branch == settings.trunk_branch and (not worktree_clean or head_sha != remote_sha):
                findings.append(
                    SyncFinding(
                        "WF-SYNC-TRUNK",
                        "error",
                        f"Co-op mode does not allow ongoing local work directly on `{settings.trunk_branch}`.",
                        f"Reset local `{settings.trunk_branch}` to `{remote_ref}` if needed, then continue the task on a short-lived branch or detached worktree.",
                    )
                )

            stale_branches = merged_stale_local_branches(
                repo_root,
                remote_ref,
                current=branch,
                trunk=settings.trunk_branch,
            )
            if stale_branches:
                preview = ", ".join(stale_branches[:5])
                if len(stale_branches) > 5:
                    preview += ", ..."
                findings.append(
                    SyncFinding(
                        "WF-SYNC-STALE-BRANCH",
                        "warning",
                        f"Local branches already merged into `{remote_ref}` are still hanging around: {preview}.",
                        "Prune or delete merged local branches when you are done with them so local state does not drift away from GitHub truth.",
                    )
                )

        if deployed_branch and deployed_branch != settings.trunk_branch and not allow_deploy_exception:
            findings.append(
                SyncFinding(
                    "WF-SYNC-DEPLOY-BRANCH",
                    "error",
                    f"The checked deploy reports branch `{deployed_branch}` instead of trunk `{settings.trunk_branch}`.",
                    "Treat this as an explicit temporary exception, or move the shared deploy back to trunk before continuing.",
                )
            )

        if deployed_sha and remote_sha:
            deployed_ok = run_git(
                repo_root,
                "merge-base",
                "--is-ancestor",
                deployed_sha,
                remote_ref,
                check=False,
            )
            if deployed_ok.returncode != 0:
                findings.append(
                    SyncFinding(
                        "WF-SYNC-DEPLOY-SHA",
                        "error",
                        f"The checked deploy SHA `{deployed_sha}` is not reachable from `{remote_ref}`.",
                        "Confirm what commit is live, then align the deploy with trunk or record a temporary deploy exception before more work continues.",
                    )
                )

    return SyncAudit(
        phase=phase,
        settings=settings,
        current_branch=branch,
        head_sha=head_sha,
        remote_ref=remote_ref,
        remote_sha=remote_sha,
        worktree_clean=worktree_clean,
        deployed_branch=deployed_branch,
        deployed_sha=deployed_sha,
        findings=findings,
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a local/remote/deploy sync audit for the repo workflow kit.")
    parser.add_argument("phase", choices=["start", "end"])
    parser.add_argument("--repo-root")
    parser.add_argument("--deployed-branch")
    parser.add_argument("--deployed-sha")
    parser.add_argument(
        "--allow-deploy-exception",
        action="store_true",
        help="Allow a temporary non-trunk deploy during this audit.",
    )
    parser.add_argument("--no-fetch", action="store_true", help="Skip `git fetch --prune` before auditing.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = detect_repo_root(args.repo_root)
    audit = run_sync_audit(
        repo_root,
        args.phase,
        deployed_branch=args.deployed_branch,
        deployed_sha=args.deployed_sha,
        allow_deploy_exception=args.allow_deploy_exception,
        fetch=not args.no_fetch,
    )

    print(audit.summary_line)
    for finding in audit.findings:
        print()
        print(f"[{finding.severity.upper()}] {finding.rule_id}")
        print(f"- Problem: {finding.summary}")
        print(f"- Fix: {finding.fix}")

    if any(finding.severity == "error" for finding in audit.findings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
