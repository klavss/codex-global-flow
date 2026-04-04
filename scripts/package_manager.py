from __future__ import annotations

import argparse
import filecmp
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class PackageError(Exception):
    pass


FULL_PROFILE = "full"
BOTBRIGADE_ONLY_PROFILE = "botbrigade-only"
REPO_KIT_COMMANDS = ("init", "doctor", "upgrade")
WORKFLOW_AGENT_NAMES = (
    "planner",
    "clean_slate_reviewer",
    "architecture_reviewer",
    "implementation_worker",
    "code_reviewer",
    "qa_reviewer",
    "docs_researcher",
    "context_keeper",
    "workflow_steward",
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
    "CURRENT_WORK.md",
    "BACKLOG.md",
    ".codex",
    ".agents/skills/botbrigade",
    ".agents/skills/botbrigade-plan",
    ".agents/skills/botbrigade-review",
    "docs/codex-app-workflow.md",
    "docs/execution/README.md",
    "docs/execution/tasks/README.md",
    "docs/execution/templates",
    "docs/worktree-protocol.md",
    "docs/workflow-enforcement.md",
    "docs/workflow-research-and-retro.md",
    "docs/automation-recipes.md",
    "docs/adr/ADR-template.md",
    "package/install-spec.json",
    "package/codex-home",
    "scripts/package_manager.py",
    "scripts/install.sh",
    "scripts/install-botbrigade.sh",
    "scripts/uninstall.sh",
    "scripts/uninstall-botbrigade.sh",
    "scripts/workflow",
)
REPO_KIT_REQUIRED_FILES = (
    "AGENTS.md",
    "CURRENT_WORK.md",
    "BACKLOG.md",
    ".codex/config.toml",
    ".codex/README.md",
    ".codex/hooks.json",
    ".agents/skills/botbrigade/SKILL.md",
    ".agents/skills/botbrigade-plan/SKILL.md",
    ".agents/skills/botbrigade-review/SKILL.md",
    "docs/codex-app-workflow.md",
    "docs/execution/README.md",
    "docs/execution/tasks/README.md",
    "docs/worktree-protocol.md",
    "docs/workflow-enforcement.md",
    "docs/workflow-research-and-retro.md",
    "docs/automation-recipes.md",
    "docs/adr/ADR-template.md",
    "package/install-spec.json",
    "package/codex-home/README.md",
    "package/codex-home/AGENTS.md",
    "package/codex-home/config.workflow.toml",
    "scripts/package_manager.py",
    "scripts/install.sh",
    "scripts/install-botbrigade.sh",
    "scripts/uninstall.sh",
    "scripts/uninstall-botbrigade.sh",
    "scripts/workflow/setup-worktree.sh",
    "scripts/workflow/init-task-packet.sh",
    "scripts/workflow/validate-worktree.sh",
    "scripts/workflow/preflight.sh",
    "scripts/workflow/audit-workflow.sh",
    "scripts/workflow/commit-check.sh",
    "scripts/workflow/ship-check.sh",
    "scripts/workflow/run-repo-tests.sh",
    "scripts/workflow/common.sh",
    "scripts/workflow/workflow_guard.py",
    "scripts/workflow/codex_hook.py",
)
REPO_KIT_CONTRACT_MARKERS: dict[str, tuple[str, ...]] = {
    "AGENTS.md": (
        "docs/execution/tasks/<task-id>/",
        "package/codex-home/*",
        "Use the companion skills when the user explicitly wants one stage only",
    ),
    ".codex/README.md": (
        "scripts/package_manager.py doctor",
        "scripts/workflow/init-task-packet.sh",
        "trusted repo",
    ),
    "docs/codex-app-workflow.md": (
        "scripts/package_manager.py init",
        "scripts/package_manager.py doctor",
        "scripts/package_manager.py upgrade",
        "docs/execution/tasks/<task-id>/",
    ),
    "docs/execution/README.md": (
        "canonical active packet for `T1` and `T2`",
        "compatibility fallback only on non-task branches",
        "scripts/package_manager.py init",
    ),
    "docs/execution/tasks/README.md": (
        "scripts/workflow/init-task-packet.sh",
        "repo workflow kit lifecycle is separate",
    ),
    "docs/worktree-protocol.md": (
        "scripts/package_manager.py init",
        "scripts/workflow/init-task-packet.sh",
        "docs/execution/tasks/<task-id>/",
    ),
    "docs/workflow-enforcement.md": (
        "scripts/package_manager.py doctor",
        "does not replace `preflight.sh`",
        "./scripts/workflow/preflight.sh",
    ),
    "package/codex-home/README.md": (
        "portable global base",
        "repo workflow kit",
        "scripts/package_manager.py install",
    ),
}

PROFILE_DEFINITIONS: dict[str, dict[str, Any]] = {
    FULL_PROFILE: {
        "label": "Full package",
        "package_name": "Codex Global Flow",
        "data_dir_name": "codex-global-flow",
        "managed_sources": None,
    },
    BOTBRIGADE_ONLY_PROFILE: {
        "label": "BotBrigade-only",
        "package_name": "Codex Global Flow (BotBrigade-only)",
        "data_dir_name": "codex-global-flow-botbrigade",
        "managed_sources": {
            ".agents/skills/botbrigade",
            ".agents/skills/botbrigade-plan",
            ".agents/skills/botbrigade-review",
        },
    },
}


def repo_root_from_here() -> Path:
    return Path(__file__).resolve().parents[1]


def profile_definition(profile: str) -> dict[str, Any]:
    try:
        return PROFILE_DEFINITIONS[profile]
    except KeyError as exc:
        raise PackageError(f"Unknown install profile: {profile}") from exc


def default_data_dir(home: Path, profile: str) -> Path:
    data_dir_name = profile_definition(profile)["data_dir_name"]
    xdg = os.environ.get("XDG_DATA_HOME")
    if xdg:
        return Path(xdg) / data_dir_name
    return home / ".local" / "share" / data_dir_name


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def load_spec(repo_root: Path) -> dict[str, Any]:
    return load_json(repo_root / "package" / "install-spec.json")


def select_profile_spec(spec: dict[str, Any], profile: str) -> dict[str, Any]:
    definition = profile_definition(profile)
    managed_sources = definition["managed_sources"]
    if managed_sources is None:
        return spec

    return {
        "manifest_version": spec["manifest_version"],
        "managed_links": [link for link in spec["managed_links"] if link["source"] in managed_sources],
        "config": {
            "workflow_fragment": spec["config"]["workflow_fragment"],
            "managed_tables": [],
            "managed_feature_keys": [],
        },
    }


def resolve_home_path(path_text: str, home: Path) -> Path:
    if path_text == "~":
        return home
    if path_text.startswith("~/"):
        return home / path_text[2:]
    return Path(path_text)


def get_source_commit(source_repo: Path) -> str | None:
    git_dir = source_repo / ".git"
    if not git_dir.exists():
        return None
    result = subprocess.run(
        ["git", "-C", str(source_repo), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return None
    return result.stdout.strip() or None


def resolve_repo_path(path_text: str | None, default: Path) -> Path:
    candidate = Path(path_text).resolve() if path_text else default.resolve()
    if not candidate.exists():
        raise PackageError(f"Repo path does not exist: {candidate}")
    return candidate


def require_git_repo(repo_path: Path) -> Path:
    result = subprocess.run(
        ["git", "-C", str(repo_path), "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise PackageError(f"Target repo is not a Git repo: {repo_path}")
    return Path(result.stdout.strip()).resolve()


def repo_kit_required_files() -> list[str]:
    required = list(REPO_KIT_REQUIRED_FILES)
    required.extend(f".codex/agents/{name}.toml" for name in WORKFLOW_AGENT_NAMES)
    required.extend(f"docs/execution/templates/{name}" for name in WORKFLOW_TEMPLATE_NAMES)
    required.extend(f"package/codex-home/agents/{name}.toml" for name in WORKFLOW_AGENT_NAMES)
    return required


def iter_repo_kit_files(source_repo: Path) -> list[tuple[Path, str]]:
    entries: list[tuple[Path, str]] = []
    ignored_names = {".git", "__pycache__", ".pytest_cache", ".DS_Store"}

    for relative_path in REPO_KIT_COPY_PATHS:
        source_path = source_repo / relative_path
        if not source_path.exists():
            raise PackageError(f"Repo-kit source path is missing: {source_path}")

        if source_path.is_dir():
            for child in sorted(source_path.rglob("*")):
                if child.is_dir():
                    continue
                if any(part in ignored_names for part in child.parts):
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


def build_repo_kit_summary(
    *,
    command_name: str,
    source_repo: Path,
    target_repo: Path,
    actions: list[dict[str, str]],
    conflicts: list[str],
    dry_run: bool,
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
    ]
    if conflicts:
        lines.append(f"- Conflicts: {len(conflicts)}")
        for relative_path in conflicts[:10]:
            lines.append(f"  - {relative_path}")
        if len(conflicts) > 10:
            lines.append(f"  - ... {len(conflicts) - 10} more")
    return lines


def repo_kit_doctor_findings(repo_root: Path) -> list[str]:
    findings: list[str] = []

    for relative_path in repo_kit_required_files():
        if not (repo_root / relative_path).exists():
            findings.append(f"Missing required repo-kit file: {relative_path}")

    for relative_path, markers in REPO_KIT_CONTRACT_MARKERS.items():
        target_path = repo_root / relative_path
        if not target_path.exists():
            continue
        text = target_path.read_text(encoding="utf-8")
        for marker in markers:
            if marker not in text:
                findings.append(f"Missing contract marker in {relative_path}: {marker}")

    package_manager_path = repo_root / "scripts" / "package_manager.py"
    package_manager_text = (
        package_manager_path.read_text(encoding="utf-8") if package_manager_path.exists() else ""
    )
    parser_markers = {
        "init": 'subparsers.add_parser("init"',
        "doctor": 'subparsers.add_parser("doctor"',
        "upgrade": 'subparsers.add_parser("upgrade"',
        "install": 'subparsers.add_parser("install"',
        "uninstall": 'subparsers.add_parser("uninstall"',
    }
    for command_name, marker in parser_markers.items():
        if marker not in package_manager_text:
            findings.append(f"Package manager is missing the `{command_name}` command parser.")

    help_commands = [
        ["./scripts/workflow/init-task-packet.sh", "--help"],
        ["./scripts/workflow/validate-worktree.sh", "--help"],
        ["./scripts/workflow/preflight.sh", "--help"],
        ["./scripts/workflow/ship-check.sh", "--help"],
        ["./scripts/install.sh", "--help"],
        ["./scripts/install-botbrigade.sh", "--help"],
    ]
    for command in help_commands:
        result = subprocess.run(
            command,
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0 or "usage:" not in result.stdout.lower():
            findings.append(f"Help command failed: {' '.join(command)}")

    return findings


def print_preflight(lines: list[str], dry_run: bool) -> None:
    heading = "Dry-run preflight" if dry_run else "Install preflight"
    print_summary(heading, lines)


def print_summary(heading: str, lines: list[str]) -> None:
    print(heading)
    print("=" * len(heading))
    for line in lines:
        print(line)


def confirm_or_exit(yes: bool) -> None:
    if yes:
        return
    response = input("Proceed with these changes? [y/N] ").strip().lower()
    if response not in {"y", "yes"}:
        raise PackageError("Install cancelled.")


def ignore_repo_copy(_: str, names: list[str]) -> set[str]:
    ignored = {".git", "__pycache__", ".pytest_cache", ".DS_Store"}
    return {name for name in names if name in ignored or name.endswith(".pyc")}


def copy_repo_tree(source_repo: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source_repo, destination, ignore=ignore_repo_copy, symlinks=True)


def load_existing_manifest(manifest_path: Path) -> dict[str, Any] | None:
    if not manifest_path.exists():
        return None
    return load_json(manifest_path)


def remove_path(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
        return
    if path.is_dir():
        shutil.rmtree(path)


def backup_name_for(target: Path, home: Path) -> str:
    try:
        relative = target.relative_to(home)
        name = str(relative)
    except ValueError:
        name = str(target)
    return name.replace("/", "__")


def backup_target(target: Path, backup_path: Path) -> None:
    backup_path.parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink():
        os.symlink(os.readlink(target), backup_path)
        return
    if target.is_dir():
        shutil.copytree(target, backup_path, symlinks=True)
        return
    shutil.copy2(target, backup_path)


def restore_backup(backup_path: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if backup_path.is_symlink():
        os.symlink(os.readlink(backup_path), target)
        return
    if backup_path.is_dir():
        shutil.copytree(backup_path, target, symlinks=True)
        return
    shutil.copy2(backup_path, target)


def ensure_backup(
    target: Path,
    backup_root: Path,
    home: Path,
    existing_entries: dict[str, dict[str, Any]],
) -> str | None:
    entry = existing_entries.get(str(target))
    if entry:
        backup = entry.get("backup")
        if backup and not (Path(backup).exists() or Path(backup).is_symlink()):
            raise PackageError(f"Recorded backup is missing for {target}: {backup}")
        return backup
    if not (target.exists() or target.is_symlink()):
        return None
    backup_path = backup_root / backup_name_for(target, home)
    if backup_path.exists() or backup_path.is_symlink():
        raise PackageError(f"Backup path already exists: {backup_path}")
    backup_target(target, backup_path)
    return str(backup_path)


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def create_symlink(source: Path, target: Path) -> None:
    ensure_parent(target)
    if target.exists() or target.is_symlink():
        remove_path(target)
    os.symlink(source, target)


def parse_toml_chunks(text: str) -> tuple[list[str], list[dict[str, Any]]]:
    lines = text.splitlines()
    preamble: list[str] = []
    sections: list[dict[str, Any]] = []
    current_header: str | None = None
    current_lines: list[str] = []

    for line in lines:
        stripped = line.strip()
        match = re.match(r"^\[([^\]]+)\]\s*$", stripped)
        if match:
            if current_header is None:
                if current_lines:
                    preamble.extend(current_lines)
            else:
                sections.append({"header": current_header, "lines": current_lines[:]})
            current_header = match.group(1)
            current_lines = [line]
            continue
        current_lines.append(line)

    if current_header is None:
        preamble.extend(current_lines)
    else:
        sections.append({"header": current_header, "lines": current_lines[:]})
    return preamble, sections


def render_toml_chunks(preamble: list[str], sections: list[dict[str, Any]]) -> str:
    parts: list[str] = []
    preamble_text = "\n".join(preamble).strip()
    if preamble_text:
        parts.append(preamble_text)
    for section in sections:
        section_text = "\n".join(section["lines"]).strip()
        if section_text:
            parts.append(section_text)
    if not parts:
        return ""
    return "\n\n".join(parts).rstrip() + "\n"


def parse_fragment_sections(fragment_text: str) -> dict[str, str]:
    _, sections = parse_toml_chunks(fragment_text)
    return {section["header"]: "\n".join(section["lines"]).strip() for section in sections}


def upsert_section(sections: list[dict[str, Any]], header: str, block_text: str) -> None:
    lines = block_text.splitlines()
    for section in sections:
        if section["header"] == header:
            section["lines"] = lines[:]
            return
    sections.append({"header": header, "lines": lines[:]})


def upsert_key_in_section(sections: list[dict[str, Any]], header: str, key: str, value_literal: str) -> None:
    for section in sections:
        if section["header"] != header:
            continue
        pattern = re.compile(rf"^\s*{re.escape(key)}\s*=")
        replaced = False
        new_lines: list[str] = []
        for line in section["lines"]:
            if pattern.match(line):
                new_lines.append(f'{key} = {value_literal}')
                replaced = True
            else:
                new_lines.append(line)
        if not replaced:
            if new_lines and new_lines[-1].strip():
                new_lines.append("")
            new_lines.append(f'{key} = {value_literal}')
        section["lines"] = new_lines
        return
    sections.append({"header": header, "lines": [f"[{header}]", f"{key} = {value_literal}"]})


def strip_key_from_section(sections: list[dict[str, Any]], header: str, key: str) -> None:
    for index, section in enumerate(sections):
        if section["header"] != header:
            continue
        pattern = re.compile(rf"^\s*{re.escape(key)}\s*=")
        new_lines = [section["lines"][0]]
        new_lines.extend(line for line in section["lines"][1:] if not pattern.match(line))
        has_real_content = any(line.strip() and not line.strip().startswith("#") for line in new_lines[1:])
        if has_real_content:
            section["lines"] = new_lines
        else:
            sections.pop(index)
        return


def feature_value_literal(value: Any) -> str:
    if value is True:
        return "true"
    if value is False:
        return "false"
    raise PackageError(f"Unsupported feature value in workflow config: {value!r}")


def merge_config_text(
    current_text: str,
    fragment_text: str,
    managed_tables: list[str],
    managed_feature_keys: list[str],
    obsolete_tables: list[str] | None = None,
    obsolete_feature_keys: list[str] | None = None,
    obsolete_restore_text: str = "",
) -> str:
    obsolete_tables = obsolete_tables or []
    obsolete_feature_keys = obsolete_feature_keys or []
    filtered_headers = set(managed_tables) | set(obsolete_tables)
    preamble, sections = parse_toml_chunks(current_text)
    feature_section: dict[str, Any] | None = None
    filtered_sections: list[dict[str, Any]] = []
    for section in sections:
        if section["header"] == "features":
            feature_section = {"header": section["header"], "lines": section["lines"][:]}
            continue
        if section["header"] in filtered_headers:
            continue
        filtered_sections.append(section)
    sections = filtered_sections
    fragment_sections = parse_fragment_sections(fragment_text)
    for table in managed_tables:
        block_text = fragment_sections.get(table)
        if block_text is None:
            raise PackageError(f"workflow config fragment missing table [{table}]")
        upsert_section(sections, table, block_text)

    feature_data = tomllib.loads(fragment_text).get("features", {})
    restore_data = tomllib.loads(obsolete_restore_text) if obsolete_restore_text.strip() else {}
    restore_sections = parse_fragment_sections(obsolete_restore_text) if obsolete_restore_text.strip() else {}
    if feature_section is not None:
        sections.append(feature_section)
    for key in set(managed_feature_keys) | set(obsolete_feature_keys):
        strip_key_from_section(sections, "features", key)
    for table in obsolete_tables:
        block_text = restore_sections.get(table)
        if block_text is not None:
            upsert_section(sections, table, block_text)
    restore_features = restore_data.get("features", {})
    for key in obsolete_feature_keys:
        if key in managed_feature_keys:
            continue
        if key in restore_features:
            upsert_key_in_section(sections, "features", key, feature_value_literal(restore_features[key]))
    for key in managed_feature_keys:
        if key not in feature_data:
            raise PackageError(f"workflow config fragment missing features.{key}")
        upsert_key_in_section(sections, "features", key, feature_value_literal(feature_data[key]))
    return render_toml_chunks(preamble, sections)


def strip_managed_config_text(current_text: str, managed_tables: list[str], managed_feature_keys: list[str]) -> str:
    preamble, sections = parse_toml_chunks(current_text)
    sections = [section for section in sections if section["header"] not in managed_tables]
    for key in managed_feature_keys:
        strip_key_from_section(sections, "features", key)
    return render_toml_chunks(preamble, sections)


def normalize_toml_shape(text: str) -> tuple[tuple[str, ...], tuple[tuple[str, tuple[str, ...]], ...]]:
    preamble, sections = parse_toml_chunks(text)
    normalized_preamble = tuple(line.strip() for line in preamble if line.strip())
    normalized_sections = []
    for section in sections:
        normalized_lines = tuple(line.strip() for line in section["lines"] if line.strip())
        normalized_sections.append((section["header"], normalized_lines))
    normalized_sections.sort(key=lambda item: item[0])
    return normalized_preamble, tuple(normalized_sections)


def restore_managed_config_text(
    current_text: str,
    backup_text: str,
    managed_tables: list[str],
    managed_feature_keys: list[str],
) -> str:
    preamble, sections = parse_toml_chunks(current_text)
    backup_sections = parse_fragment_sections(backup_text)
    for table in managed_tables:
        block_text = backup_sections.get(table)
        if block_text is not None:
            upsert_section(sections, table, block_text)

    backup_data = tomllib.loads(backup_text) if backup_text.strip() else {}
    backup_features = backup_data.get("features", {})
    for key in managed_feature_keys:
        if key in backup_features:
            value = backup_features[key]
            value_literal = "true" if value is True else "false"
            upsert_key_in_section(sections, "features", key, value_literal)
        else:
            strip_key_from_section(sections, "features", key)
    return render_toml_chunks(preamble, sections)


def write_text(path: Path, text: str) -> None:
    ensure_parent(path)
    path.write_text(text, encoding="utf-8")


def has_managed_config(spec: dict[str, Any]) -> bool:
    return bool(spec["config"]["managed_tables"] or spec["config"]["managed_feature_keys"])


def validate_recorded_backup(entry: dict[str, Any]) -> None:
    backup = entry.get("backup")
    if backup and not (Path(backup).exists() or Path(backup).is_symlink()):
        raise PackageError(f"Recorded backup is missing for {entry['target']}: {backup}")


def restore_managed_link(entry: dict[str, Any]) -> None:
    target = Path(entry["target"])
    source = Path(entry["source"])
    if target.exists() or target.is_symlink():
        remove_path(target)
    if not source.exists():
        raise PackageError(f"Managed source is missing while restoring {target}: {source}")
    create_symlink(source, target)


def retire_obsolete_entry(entry: dict[str, Any]) -> None:
    target = Path(entry["target"])
    if target.exists() or target.is_symlink():
        remove_path(target)
    backup = entry.get("backup")
    if backup:
        restore_backup(Path(backup), target)


def restore_failed_install_entry(entry: dict[str, Any], existing_entries: dict[str, dict[str, Any]]) -> None:
    target = Path(entry["target"])
    if target.exists() or target.is_symlink():
        remove_path(target)

    backup = entry.get("backup")
    if backup:
        restore_backup(Path(backup), target)
        return

    if entry["kind"] == "merged-config":
        previous_text = entry.get("previous_text")
        if previous_text:
            write_text(target, previous_text)
        return

    previous_entry = existing_entries.get(entry["target"])
    if previous_entry is not None:
        restore_managed_link(previous_entry)


def managed_target_layer_note(target_text: str) -> str:
    if target_text.startswith("~/.codex/"):
        return "portable global base"
    if target_text.startswith("~/.agents/skills/"):
        return "reusable skill bundle"
    return ""


def build_install_summary(home: Path, data_dir: Path, spec: dict[str, Any], profile: str) -> list[str]:
    definition = profile_definition(profile)
    lines = [
        f"Profile: {definition['label']}",
        f"Home: {home}",
        f"Managed data dir: {data_dir}",
        "Managed targets:",
    ]
    for link in spec["managed_links"]:
        layer_note = managed_target_layer_note(link["target"])
        suffix = f" ({layer_note})" if layer_note else ""
        lines.append(f"- {link['target']} <- {link['source']}{suffix}")
    if has_managed_config(spec):
        lines.append("- ~/.codex/config.toml <- merged workflow-owned sections and feature keys (portable global base)")
    return lines


def install(args: argparse.Namespace) -> int:
    source_repo = Path(args.source).resolve() if args.source else repo_root_from_here()
    if not source_repo.exists():
        raise PackageError(f"Source repo does not exist: {source_repo}")

    profile = args.profile
    definition = profile_definition(profile)
    home = Path(args.home).resolve() if args.home else Path.home()
    data_dir = Path(args.data_dir).resolve() if args.data_dir else default_data_dir(home, profile)
    managed_repo = data_dir / "repo"
    manifest_path = data_dir / "manifest.json"

    spec = select_profile_spec(load_spec(source_repo), profile)
    print_preflight(build_install_summary(home, data_dir, spec, profile), dry_run=args.dry_run)
    if args.dry_run:
        return 0

    confirm_or_exit(args.yes)
    existing_manifest = load_existing_manifest(manifest_path)
    existing_entries = {
        entry["target"]: entry
        for entry in (existing_manifest.get("entries", []) if existing_manifest else [])
    }

    if existing_manifest and existing_manifest.get("backup_root"):
        backup_root = Path(existing_manifest["backup_root"])
    else:
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        backup_root = data_dir / "backups" / timestamp

    data_dir.parent.mkdir(parents=True, exist_ok=True)
    previous_repo: Path | None = None
    with tempfile.TemporaryDirectory(dir=str(data_dir.parent)) as tmp_dir:
        staged_repo = Path(tmp_dir) / "repo"
        previous_repo_candidate = Path(tmp_dir) / "previous-repo"
        copy_repo_tree(source_repo, staged_repo)
        managed_spec = select_profile_spec(load_spec(staged_repo), profile)
        for link in managed_spec["managed_links"]:
            source = staged_repo / link["source"]
            if not source.exists():
                raise PackageError(f"Managed source missing after sync: {source}")
        if has_managed_config(managed_spec):
            staged_fragment_path = staged_repo / managed_spec["config"]["workflow_fragment"]
            if not staged_fragment_path.exists():
                raise PackageError(f"Workflow config fragment missing after sync: {staged_fragment_path}")
        if managed_repo.exists():
            managed_repo.replace(previous_repo_candidate)
            previous_repo = previous_repo_candidate
        managed_repo.parent.mkdir(parents=True, exist_ok=True)
        staged_repo.replace(managed_repo)

    managed_spec = select_profile_spec(load_spec(managed_repo), profile)
    resolved_links: list[dict[str, Any]] = []
    for link in managed_spec["managed_links"]:
        source = managed_repo / link["source"]
        target = resolve_home_path(link["target"], home)
        resolved_links.append({"link": link, "source": source, "target": target})
    resolved_targets = {str(item["target"]) for item in resolved_links}

    fragment_path = managed_repo / managed_spec["config"]["workflow_fragment"]

    entries: list[dict[str, Any]] = []
    applied_entries: list[dict[str, Any]] = []
    retired_entries: list[dict[str, Any]] = []
    obsolete_entries: list[dict[str, Any]] = []
    obsolete_tables: list[str] = []
    obsolete_feature_keys: list[str] = []
    obsolete_restore_text = ""

    config_target = home / ".codex" / "config.toml"
    if existing_manifest:
        previous_config = existing_manifest.get("config", {})
        obsolete_tables = [
            table
            for table in previous_config.get("managed_tables", [])
            if table not in managed_spec["config"]["managed_tables"]
        ]
        obsolete_feature_keys = [
            key
            for key in previous_config.get("managed_feature_keys", [])
            if key not in managed_spec["config"]["managed_feature_keys"]
        ]
        for entry in existing_manifest.get("entries", []):
            if entry["kind"] == "merged-config":
                validate_recorded_backup(entry)
                if entry.get("target") == str(config_target) and (obsolete_tables or obsolete_feature_keys):
                    backup = entry.get("backup")
                    if backup:
                        obsolete_restore_text = Path(backup).read_text(encoding="utf-8")
                continue
            if entry["target"] not in resolved_targets:
                validate_recorded_backup(entry)
                obsolete_entries.append(entry)

    try:
        for resolved in resolved_links:
            target = resolved["target"]
            source = resolved["source"]
            link = resolved["link"]
            backup = ensure_backup(target, backup_root, home, existing_entries)
            create_symlink(source, target)
            entry = {
                "target": str(target),
                "source": str(source),
                "kind": f"link:{link['kind']}",
                "backup": backup,
            }
            entries.append(entry)
            applied_entries.append(entry)

        if has_managed_config(managed_spec):
            current_text = config_target.read_text(encoding="utf-8") if config_target.exists() else ""
            fragment_text = fragment_path.read_text(encoding="utf-8")
            merged_text = merge_config_text(
                current_text,
                fragment_text,
                managed_spec["config"]["managed_tables"],
                managed_spec["config"]["managed_feature_keys"],
                obsolete_tables=obsolete_tables,
                obsolete_feature_keys=obsolete_feature_keys,
                obsolete_restore_text=obsolete_restore_text,
            )
            config_backup = ensure_backup(config_target, backup_root, home, existing_entries)
            write_text(config_target, merged_text)
            config_entry = {
                "target": str(config_target),
                "source": str(fragment_path),
                "kind": "merged-config",
                "backup": config_backup,
                "previous_text": current_text,
            }
            entries.append(config_entry)
            applied_entries.append(config_entry)

        for entry in obsolete_entries:
            retire_obsolete_entry(entry)
            retired_entries.append(entry)
        manifest = {
            "manifest_version": managed_spec["manifest_version"],
            "package_name": definition["package_name"],
            "install_profile": profile,
            "installed_at": datetime.now(timezone.utc).isoformat(),
            "home": str(home),
            "data_dir": str(data_dir),
            "managed_repo": str(managed_repo),
            "backup_root": str(backup_root),
            "source_repo": str(source_repo),
            "source_commit": get_source_commit(source_repo),
            "config": {
                "managed_tables": managed_spec["config"]["managed_tables"],
                "managed_feature_keys": managed_spec["config"]["managed_feature_keys"],
            },
            "entries": entries,
        }
        data_dir.mkdir(parents=True, exist_ok=True)
        write_text(manifest_path, json.dumps(manifest, indent=2, sort_keys=True) + "\n")
        if previous_repo and previous_repo.exists():
            shutil.rmtree(previous_repo)
    except Exception:
        if previous_repo and previous_repo.exists():
            if managed_repo.exists():
                shutil.rmtree(managed_repo)
            previous_repo.replace(managed_repo)
        for entry in reversed(applied_entries):
            restore_failed_install_entry(entry, existing_entries)
        for entry in reversed(retired_entries):
            restore_managed_link(entry)
        if existing_manifest is None and data_dir.exists():
            shutil.rmtree(data_dir)
        raise

    print("Install complete.")
    print("Start a new Codex thread or restart Codex so the new global base files are loaded.")
    return 0


def build_uninstall_summary(manifest: dict[str, Any]) -> list[str]:
    lines = [
        f"Package: {manifest.get('package_name', 'Codex Global Flow')}",
        f"Managed data dir: {manifest['data_dir']}",
        f"Managed repo: {manifest['managed_repo']}",
        "Targets to restore or remove:",
    ]
    for entry in manifest["entries"]:
        backup = entry.get("backup")
        action = "restore backup" if backup else "remove managed file"
        layer_note = managed_target_layer_note(entry["target"])
        suffix = f"; {layer_note}" if layer_note else ""
        lines.append(f"- {entry['target']} ({action}{suffix})")
    return lines
def uninstall(args: argparse.Namespace) -> int:
    home = Path(args.home).resolve() if args.home else Path.home()
    data_dir = Path(args.data_dir).resolve() if args.data_dir else default_data_dir(home, args.profile)
    manifest_path = data_dir / "manifest.json"
    manifest = load_existing_manifest(manifest_path)
    if manifest is None:
        raise PackageError(f"No install manifest found at {manifest_path}")

    print_preflight(build_uninstall_summary(manifest), dry_run=args.dry_run)
    if args.dry_run:
        return 0

    for entry in manifest["entries"]:
        backup = entry.get("backup")
        if backup and not (Path(backup).exists() or Path(backup).is_symlink()):
            raise PackageError(f"Recorded backup is missing for {entry['target']}: {backup}")

    confirm_or_exit(args.yes)
    for entry in manifest["entries"]:
        target = Path(entry["target"])
        if entry["kind"] == "merged-config":
            if target.exists():
                current_text = target.read_text(encoding="utf-8")
                current_stripped = strip_managed_config_text(
                    current_text,
                    manifest["config"]["managed_tables"],
                    manifest["config"]["managed_feature_keys"],
                )
                backup = entry.get("backup")
                if backup:
                    backup_text = Path(backup).read_text(encoding="utf-8")
                    backup_stripped = strip_managed_config_text(
                        backup_text,
                        manifest["config"]["managed_tables"],
                        manifest["config"]["managed_feature_keys"],
                    )
                    if normalize_toml_shape(current_stripped) == normalize_toml_shape(backup_stripped):
                        final_text = backup_text
                    else:
                        final_text = restore_managed_config_text(
                            current_stripped,
                            backup_text,
                            manifest["config"]["managed_tables"],
                            manifest["config"]["managed_feature_keys"],
                        )
                else:
                    final_text = current_stripped
                if final_text.strip():
                    write_text(target, final_text)
                else:
                    remove_path(target)
            elif entry.get("backup"):
                restore_backup(Path(entry["backup"]), target)
            continue

        if target.exists() or target.is_symlink():
            remove_path(target)
        backup = entry.get("backup")
        if backup:
            restore_backup(Path(backup), target)

    if data_dir.exists():
        shutil.rmtree(data_dir)
    print("Uninstall complete.")
    return 0


def init_repo_kit(args: argparse.Namespace) -> int:
    source_repo = require_git_repo(resolve_repo_path(args.source, repo_root_from_here()))
    target_repo = require_git_repo(resolve_repo_path(args.repo, Path.cwd()))

    actions, conflicts = plan_repo_kit_sync(source_repo, target_repo, overwrite=False)
    print_summary(
        "Dry-run repo-kit init" if args.dry_run else "Repo-kit init",
        build_repo_kit_summary(
            command_name="init",
            source_repo=source_repo,
            target_repo=target_repo,
            actions=actions,
            conflicts=conflicts,
            dry_run=args.dry_run,
            overwrite=False,
        ),
    )
    if conflicts:
        raise PackageError(
            "Repo-kit init found existing conflicting files. Run `doctor` first, then use `upgrade` for an existing repo-kit checkout."
        )
    if args.dry_run:
        return 0

    confirm_or_exit(args.yes)
    apply_repo_kit_sync(source_repo, target_repo, actions)
    print("Repo workflow kit init complete.")
    print("This bootstraps repo workflow surfaces only. Task packets are still initialized separately with `./scripts/workflow/init-task-packet.sh`.")
    print("Next: trust the repo, run `python3 scripts/package_manager.py doctor`, and only then start a task packet.")
    return 0


def doctor_repo_kit(args: argparse.Namespace) -> int:
    target_repo = require_git_repo(resolve_repo_path(args.repo, Path.cwd()))
    findings = repo_kit_doctor_findings(target_repo)

    print(f"Repo workflow kit doctor for `{target_repo}`")
    if findings:
        print("Result: failed")
        for finding in findings:
            print(f"- {finding}")
        return 1

    print("Result: passed")
    print("Repo workflow kit surfaces are present and the contract markers are intact.")
    print("Task packets remain a separate lifecycle: use `./scripts/workflow/init-task-packet.sh` for per-task setup.")
    print("Use `./scripts/workflow/preflight.sh` and `./scripts/workflow/ship-check.sh` for live task enforcement.")
    return 0


def upgrade_repo_kit(args: argparse.Namespace) -> int:
    source_repo = require_git_repo(resolve_repo_path(args.source, repo_root_from_here()))
    target_repo = require_git_repo(resolve_repo_path(args.repo, Path.cwd()))

    anchor_paths = [
        target_repo / "AGENTS.md",
        target_repo / ".codex" / "config.toml",
        target_repo / "scripts" / "workflow" / "init-task-packet.sh",
    ]
    if not all(path.exists() for path in anchor_paths):
        raise PackageError("Repo-kit upgrade needs an existing bootstrapped repo. Run `init` first.")

    actions, conflicts = plan_repo_kit_sync(source_repo, target_repo, overwrite=True)
    if conflicts:
        raise PackageError("Repo-kit upgrade found conflicting path types that need manual cleanup before upgrade.")

    print_summary(
        "Dry-run repo-kit upgrade" if args.dry_run else "Repo-kit upgrade",
        build_repo_kit_summary(
            command_name="upgrade",
            source_repo=source_repo,
            target_repo=target_repo,
            actions=actions,
            conflicts=conflicts,
            dry_run=args.dry_run,
            overwrite=True,
        ),
    )
    if args.dry_run:
        return 0

    confirm_or_exit(args.yes)
    apply_repo_kit_sync(source_repo, target_repo, actions)
    print("Repo workflow kit upgrade complete.")
    print("Live task packets were not touched by this command.")
    print("Next: run `python3 scripts/package_manager.py doctor` and then continue using task packets as the canonical non-trivial path.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Manage the Workflow V2 repo kit and optional Codex Global Flow install profiles.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="Bootstrap the Workflow V2 repo workflow kit into a repo.")
    init_parser.add_argument("--repo", help="Path to the target Git repo. Defaults to the current directory.")
    init_parser.add_argument("--source", help="Path to the source workflow-kit checkout. Defaults to this checkout.")
    init_parser.add_argument("--dry-run", action="store_true", help="Print planned changes only.")
    init_parser.add_argument("--yes", action="store_true", help="Skip confirmation prompts.")

    doctor_parser = subparsers.add_parser("doctor", help="Validate that the repo workflow kit is healthy.")
    doctor_parser.add_argument("--repo", help="Path to the target Git repo. Defaults to the current directory.")

    upgrade_parser = subparsers.add_parser("upgrade", help="Refresh an existing repo workflow kit from a source checkout.")
    upgrade_parser.add_argument("--repo", help="Path to the target Git repo. Defaults to the current directory.")
    upgrade_parser.add_argument("--source", help="Path to the source workflow-kit checkout. Defaults to this checkout.")
    upgrade_parser.add_argument("--dry-run", action="store_true", help="Print planned changes only.")
    upgrade_parser.add_argument("--yes", action="store_true", help="Skip confirmation prompts.")

    install_parser = subparsers.add_parser("install", help="Install Codex Global Flow.")
    install_parser.add_argument("--source", help="Path to the source repo checkout.")
    install_parser.add_argument("--home", help="Override HOME for testing.")
    install_parser.add_argument("--data-dir", help="Override managed data dir for testing.")
    install_parser.add_argument(
        "--profile",
        choices=[FULL_PROFILE, BOTBRIGADE_ONLY_PROFILE],
        default=FULL_PROFILE,
        help="Choose whether to install the full package or only the BotBrigade skill bundle.",
    )
    install_parser.add_argument("--dry-run", action="store_true", help="Print planned changes only.")
    install_parser.add_argument("--yes", action="store_true", help="Skip confirmation prompts.")

    uninstall_parser = subparsers.add_parser("uninstall", help="Uninstall Codex Global Flow.")
    uninstall_parser.add_argument("--home", help="Override HOME for testing.")
    uninstall_parser.add_argument("--data-dir", help="Override managed data dir for testing.")
    uninstall_parser.add_argument(
        "--profile",
        choices=[FULL_PROFILE, BOTBRIGADE_ONLY_PROFILE],
        default=FULL_PROFILE,
        help="Choose which install profile to uninstall.",
    )
    uninstall_parser.add_argument("--dry-run", action="store_true", help="Print planned changes only.")
    uninstall_parser.add_argument("--yes", action="store_true", help="Skip confirmation prompts.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "init":
        return init_repo_kit(args)
    if args.command == "doctor":
        return doctor_repo_kit(args)
    if args.command == "upgrade":
        return upgrade_repo_kit(args)
    if args.command == "install":
        return install(args)
    return uninstall(args)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except PackageError as exc:
        print(f"PACKAGE ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
