#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


PACKET_FILES = [
    "working-memory.md",
    "plan.md",
    "research-note.md",
    "review-report.md",
    "test-report.md",
    "backlog.md",
    "release-rollout-note.md",
]

TIER_ORDER = {"T0": 0, "T1": 1, "T2": 2}

RULE_GUIDANCE = {
    "WF-PLAN": "Create or refresh the active `working-memory.md` and `plan.md`, then rerun `./scripts/workflow/preflight.sh`.",
    "WF-PACKET-FRESHNESS": "Update the active execution packet in the same slice or record an explicit waiver before commit or ship.",
    "WF-TEST-EVIDENCE": "Refresh `test-report.md` with commands, evidence, and gaps, or record a tracked waiver.",
    "WF-ADR": "Add or update the required ADR and keep the plan ADR path current, or record a tracked waiver.",
    "WF-REVIEW": "Refresh `review-report.md` before final ship or merge.",
    "WF-RELEASE-HYGIENE": "Refresh `release-rollout-note.md` for T2 workflow, install, migration, or maintainer-facing changes, or record a tracked waiver.",
}

DOC_PLACEHOLDERS = {
    "working-memory.md": [
        "Record why this tier fits the real risk.",
        "Record what is actually true right now.",
    ],
    "plan.md": [
        "State the concrete goal.",
        "Restate the accepted task in execution language.",
        "Record known constraints.",
        "Write enough detail that a fresh agent can resume from the working tree and this plan alone.",
    ],
    "review-report.md": [
        "Record what was reviewed.",
        "Record what still carries risk after review.",
    ],
    "test-report.md": [
        "Summarize the important proof.",
        "Record what remains unproven and why.",
        "| `` |  |  |",
    ],
    "release-rollout-note.md": [
        "Summarize the change in plain language.",
        "Record any user, maintainer, or workflow migration steps.",
    ],
}

FIELD_PREFIXES = {
    "working-memory.md": [
        "Task ID",
        "Task",
        "Tier",
        "Current gate",
        "Current milestone",
        "Last updated",
    ],
    "plan.md": [
        "Task ID",
        "Selected tier",
        "Owner",
        "Execution packet",
    ],
    "review-report.md": [
        "Task ID",
        "Execution packet",
        "Branch or worktree",
    ],
    "test-report.md": [
        "Task ID",
        "Execution packet",
        "Branch or worktree",
    ],
}

BEHAVIOR_PREFIXES = (
    ".agents/",
    ".codex/",
    "package/",
    "scripts/",
    "tests/",
)
BEHAVIOR_FILES = {
    "AGENTS.md",
    "package/codex-home/AGENTS.md",
}

ADR_REQUIRED_PREFIXES = (
    ".agents/",
    ".codex/",
    "package/",
    "scripts/workflow/",
)
ADR_REQUIRED_FILES = {
    "AGENTS.md",
    "package/codex-home/AGENTS.md",
    "docs/workflow-v2-design.md",
}


@dataclass
class Finding:
    rule_id: str
    severity: str
    summary: str
    fix: str


@dataclass
class PacketContext:
    repo_root: Path
    packet_dir: Path
    packet_rel: str
    task_id: str | None
    branch: str
    tier: str
    current_gate: str
    waivers: set[str]

    def file_path(self, name: str) -> Path:
        return self.packet_dir / name

    def file_rel(self, name: str) -> str:
        return f"{self.packet_rel}/{name}"


def run_git(repo_root: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(repo_root), *args],
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout.strip()


def detect_repo_root(explicit_repo_root: str | None) -> Path:
    if explicit_repo_root:
        repo_root = Path(explicit_repo_root).resolve()
        if not repo_root.exists():
            raise SystemExit(f"Repo root does not exist: {repo_root}")
        return repo_root

    try:
        return Path(run_git(Path.cwd(), "rev-parse", "--show-toplevel"))
    except subprocess.CalledProcessError as exc:
        raise SystemExit("Run this command inside the repo, or pass `--repo-root`.") from exc


def current_branch(repo_root: Path) -> str:
    try:
        return run_git(repo_root, "symbolic-ref", "--quiet", "--short", "HEAD")
    except subprocess.CalledProcessError:
        return "detached-head"


def branch_task_id(branch: str) -> str | None:
    if not branch.startswith("codex/"):
        return None
    return branch.split("/", 1)[1] or None


def packet_dir_for(repo_root: Path, task_id: str | None) -> tuple[Path, str]:
    if task_id:
        packet_rel = f"docs/execution/tasks/{task_id}"
        return repo_root / packet_rel, packet_rel
    return repo_root / "docs/execution", "docs/execution"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def read_optional(path: Path) -> str:
    if not path.exists():
        return ""
    return read_text(path)


def parse_list_field(text: str, field_name: str) -> str:
    pattern = re.compile(rf"^- {re.escape(field_name)}:\s*(.*)$", re.MULTILINE)
    match = pattern.search(text)
    return match.group(1).strip() if match else ""


def normalize_field_value(value: str) -> str:
    normalized = value.strip().strip("`").strip()
    return normalized


def doc_has_required_fields(text: str, required_fields: list[str]) -> bool:
    for field_name in required_fields:
        value = normalize_field_value(parse_list_field(text, field_name))
        if not value:
            return False
    return True


def doc_has_placeholders(doc_name: str, text: str) -> bool:
    for placeholder in DOC_PLACEHOLDERS.get(doc_name, []):
        if placeholder in text:
            return True
    return False


def doc_ready(doc_name: str, path: Path) -> bool:
    if not path.exists():
        return False
    text = read_text(path)
    if doc_has_placeholders(doc_name, text):
        return False
    required_fields = FIELD_PREFIXES.get(doc_name)
    if required_fields and not doc_has_required_fields(text, required_fields):
        return False
    return True


def collect_waiver_ids(packet_dir: Path) -> set[str]:
    waiver_pattern = re.compile(r"Waiver ID:\s*(WF-[A-Z-]+)")
    waivers: set[str] = set()
    for file_name in PACKET_FILES:
        file_path = packet_dir / file_name
        if not file_path.exists():
            continue
        waivers.update(waiver_pattern.findall(read_text(file_path)))
    return waivers


def detect_tier(packet_dir: Path, explicit_tier: str | None) -> str:
    if explicit_tier:
        return explicit_tier

    working_memory = read_optional(packet_dir / "working-memory.md")
    tier_value = normalize_field_value(parse_list_field(working_memory, "Tier"))
    if tier_value in TIER_ORDER:
        return tier_value

    plan = read_optional(packet_dir / "plan.md")
    selected_tier = normalize_field_value(parse_list_field(plan, "Selected tier"))
    if selected_tier in TIER_ORDER:
        return selected_tier

    return "T0"


def detect_current_gate(packet_dir: Path) -> str:
    working_memory = read_optional(packet_dir / "working-memory.md")
    return normalize_field_value(parse_list_field(working_memory, "Current gate"))


def build_context(repo_root: Path, task_id: str | None, explicit_tier: str | None) -> PacketContext:
    branch = current_branch(repo_root)
    if task_id:
        effective_task_id = task_id
    else:
        branch_task = branch_task_id(branch)
        if branch_task and (repo_root / f"docs/execution/tasks/{branch_task}").exists():
            effective_task_id = branch_task
        else:
            effective_task_id = None
    packet_dir, packet_rel = packet_dir_for(repo_root, effective_task_id)
    tier = detect_tier(packet_dir, explicit_tier)
    current_gate = detect_current_gate(packet_dir)
    waivers = collect_waiver_ids(packet_dir)
    return PacketContext(
        repo_root=repo_root,
        packet_dir=packet_dir,
        packet_rel=packet_rel,
        task_id=effective_task_id,
        branch=branch,
        tier=tier,
        current_gate=current_gate,
        waivers=waivers,
    )


def packet_file_paths(context: PacketContext) -> set[str]:
    return {context.file_rel(file_name) for file_name in PACKET_FILES}


def resolve_changed_files(
    context: PacketContext,
    changed_files_override: list[str],
    staged: bool,
    stage: str,
) -> list[str]:
    if changed_files_override:
        return changed_files_override

    if stage == "preflight":
        return []

    git_args = ["diff", "--name-only"]
    if staged:
        git_args.append("--cached")
    else:
        git_args.append("HEAD")

    output = run_git(context.repo_root, *git_args)
    changed_files = {line for line in output.splitlines() if line.strip()}

    if not staged:
        try:
            untracked = run_git(context.repo_root, "ls-files", "--others", "--exclude-standard")
        except subprocess.CalledProcessError:
            untracked = ""
        changed_files.update(line for line in untracked.splitlines() if line.strip())

    return sorted(changed_files)


def is_behavior_change(path: str) -> bool:
    return path in BEHAVIOR_FILES or path.startswith(BEHAVIOR_PREFIXES)


def is_adr_required_change(path: str) -> bool:
    return path in ADR_REQUIRED_FILES or path.startswith(ADR_REQUIRED_PREFIXES)


def parse_adr_path(context: PacketContext) -> Path | None:
    plan_text = read_optional(context.file_path("plan.md"))
    adr_path = normalize_field_value(parse_list_field(plan_text, "Path"))
    if not adr_path:
        return None
    return context.repo_root / adr_path


def has_adr_ready(context: PacketContext) -> bool:
    plan_text = read_optional(context.file_path("plan.md"))
    adr_required = normalize_field_value(parse_list_field(plan_text, "ADR required"))
    adr_path = parse_adr_path(context)
    if context.tier == "T2" and adr_required.lower() != "yes":
        return False
    if not adr_path:
        return False
    if adr_path.name == "ADR-template.md":
        return False
    if not adr_path.exists():
        return False
    return read_text(adr_path).strip() != ""


def missing_doc_fix(context: PacketContext, doc_name: str) -> str:
    return (
        f"Create or refresh `{context.file_rel(doc_name)}`. "
        f"If you intentionally bypass this, record `Waiver ID: WF-PLAN` in "
        f"`{context.file_rel('working-memory.md')}` with `Gate`, `Why`, and `Risk accepted`."
    )


def add_finding(
    findings: list[Finding],
    context: PacketContext,
    rule_id: str,
    severity: str,
    summary: str,
) -> None:
    if rule_id in context.waivers:
        return
    findings.append(
        Finding(
            rule_id=rule_id,
            severity=severity,
            summary=summary,
            fix=f"{RULE_GUIDANCE[rule_id]} If you must bypass it, record `Waiver ID: {rule_id}` in `{context.file_rel('working-memory.md')}`.",
        )
    )


def apply_preflight_checks(context: PacketContext, findings: list[Finding]) -> None:
    if TIER_ORDER[context.tier] < TIER_ORDER["T1"]:
        return

    if not doc_ready("working-memory.md", context.file_path("working-memory.md")):
        add_finding(
            findings,
            context,
            "WF-PLAN",
            "error",
            f"The active working-memory artifact is missing or still looks like a template: `{context.file_rel('working-memory.md')}`.",
        )

    if not doc_ready("plan.md", context.file_path("plan.md")):
        add_finding(
            findings,
            context,
            "WF-PLAN",
            "error",
            f"The active plan artifact is missing or still looks like a template: `{context.file_rel('plan.md')}`.",
        )

    if context.task_id and not context.packet_dir.exists():
        add_finding(
            findings,
            context,
            "WF-PLAN",
            "error",
            f"The task packet directory does not exist yet: `{context.packet_rel}`.",
        )

    if context.tier == "T2":
        plan_text = read_optional(context.file_path("plan.md"))
        rollback_placeholder = "Record rollback path, stop condition, and required signals when relevant."
        if rollback_placeholder in plan_text:
            add_finding(
                findings,
                context,
                "WF-PLAN",
                "error",
                "The T2 plan still has placeholder rollback, reversibility, or observability guidance.",
            )

        if not has_adr_ready(context):
            add_finding(
                findings,
                context,
                "WF-ADR",
                "error",
                "This T2 task needs a real ADR path and decision record before broad implementation starts.",
            )


def packet_files_changed(changed_files: list[str], context: PacketContext) -> bool:
    packet_paths = packet_file_paths(context)
    return any(path in packet_paths for path in changed_files)


def behavior_changes(changed_files: list[str]) -> bool:
    return any(is_behavior_change(path) for path in changed_files)


def adr_required_changes(changed_files: list[str]) -> bool:
    return any(is_adr_required_change(path) for path in changed_files)


def summarize_changed_paths(changed_files: list[str]) -> str:
    preview = ", ".join(changed_files[:5])
    if len(changed_files) > 5:
        preview += ", ..."
    return preview or "no changed files detected"


def test_report_ready(context: PacketContext) -> bool:
    return doc_ready("test-report.md", context.file_path("test-report.md"))


def review_report_ready(context: PacketContext) -> bool:
    return doc_ready("review-report.md", context.file_path("review-report.md"))


def release_note_ready(context: PacketContext) -> bool:
    return doc_ready("release-rollout-note.md", context.file_path("release-rollout-note.md"))


def severity_for_packet_freshness(stage: str, tier: str) -> str:
    if stage == "audit":
        return "warning"
    if stage == "commit":
        return "warning" if tier == "T1" else "error"
    return "error"


def severity_for_test_evidence(stage: str, tier: str) -> str:
    if stage == "audit":
        return "warning"
    if stage == "commit":
        return "warning" if tier == "T1" else "error"
    return "error"


def apply_change_checks(
    context: PacketContext,
    changed_files: list[str],
    findings: list[Finding],
    stage: str,
) -> None:
    if TIER_ORDER[context.tier] < TIER_ORDER["T1"]:
        return

    substantive_changes = [path for path in changed_files if path not in packet_file_paths(context)]
    if substantive_changes and not packet_files_changed(changed_files, context):
        add_finding(
            findings,
            context,
            "WF-PACKET-FRESHNESS",
            severity_for_packet_freshness(stage, context.tier),
            f"The current slice changes `{summarize_changed_paths(substantive_changes)}` but no execution-packet files are updated in the same slice.",
        )

    if behavior_changes(changed_files) and not test_report_ready(context):
        add_finding(
            findings,
            context,
            "WF-TEST-EVIDENCE",
            severity_for_test_evidence(stage, context.tier),
            "Behavior-sensitive surfaces changed, but the active `test-report.md` is missing or still looks like a template.",
        )

    if adr_required_changes(changed_files) and not has_adr_ready(context):
        severity = "error" if context.tier == "T2" else "warning"
        add_finding(
            findings,
            context,
            "WF-ADR",
            severity,
            "Control-surface changes require a recorded ADR, but the active plan does not point at a ready decision record.",
        )


def apply_ship_checks(context: PacketContext, findings: list[Finding]) -> None:
    if TIER_ORDER[context.tier] < TIER_ORDER["T1"]:
        return

    if not review_report_ready(context):
        add_finding(
            findings,
            context,
            "WF-REVIEW",
            "error",
            "Final ship or merge checks need a ready `review-report.md` for non-trivial work.",
        )

    if not test_report_ready(context):
        add_finding(
            findings,
            context,
            "WF-TEST-EVIDENCE",
            "error",
            "Final ship or merge checks need a ready `test-report.md` for non-trivial work.",
        )

    if context.tier == "T2" and not release_note_ready(context):
        add_finding(
            findings,
            context,
            "WF-RELEASE-HYGIENE",
            "error",
            "T2 ship or merge checks need a ready `release-rollout-note.md` unless you record a waiver.",
        )


def print_findings(stage: str, context: PacketContext, findings: list[Finding], advisory: bool) -> int:
    header = f"Workflow {stage} check for `{context.packet_rel}` on `{context.branch}`"
    print(header)
    print(f"Tier: {context.tier}")

    if not findings:
        print("Result: passed")
        return 0

    errors = [finding for finding in findings if finding.severity == "error"]
    warnings = [finding for finding in findings if finding.severity == "warning"]

    for finding in findings:
        print()
        print(f"[{finding.severity.upper()}] {finding.rule_id}")
        print(f"- Problem: {finding.summary}")
        print(f"- Fix: {finding.fix}")

    if errors and not advisory:
        print()
        print("Result: failed")
        return 1

    print()
    if errors and advisory:
        print("Result: advisory failure")
    elif warnings:
        print("Result: warnings")
    else:
        print("Result: passed")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Workflow V2 enforcement checks.")
    parser.add_argument("stage", choices=["preflight", "audit", "commit", "ship"])
    parser.add_argument("--repo-root")
    parser.add_argument("--task-id")
    parser.add_argument("--tier", choices=["T0", "T1", "T2"])
    parser.add_argument("--staged", action="store_true")
    parser.add_argument("--changed-file", action="append", default=[])
    parser.add_argument("--advisory", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = detect_repo_root(args.repo_root)
    context = build_context(repo_root, args.task_id, args.tier)
    changed_files = resolve_changed_files(context, args.changed_file, args.staged, args.stage)

    findings: list[Finding] = []
    apply_preflight_checks(context, findings)

    if args.stage in {"audit", "commit", "ship"}:
        apply_change_checks(context, changed_files, findings, args.stage)

    if args.stage == "ship":
        apply_ship_checks(context, findings)

    return print_findings(args.stage, context, findings, args.advisory)


if __name__ == "__main__":
    sys.exit(main())
