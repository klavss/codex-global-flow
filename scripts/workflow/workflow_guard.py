#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from sync_check import load_workflow_settings, run_sync_audit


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
        "Collaboration profile",
        "Designated trunk",
        "Continue building on this milestone",
        "Required reopen before continuing",
        "Current drift class",
        "Why this drift class fits",
        "Last updated",
    ],
    "plan.md": [
        "Task ID",
        "Selected tier",
        "Owner",
        "Execution packet",
        "Architecture gate required",
        "Triggered by",
        "ADR required",
        "Why",
        "Path",
        "Status",
        "Decision owner",
        "Rollback owner",
        "Rollback action",
        "Reversibility limits",
        "Stop condition",
        "Observability signals to watch",
        "Expected failure modes",
    ],
    "review-report.md": [
        "Task ID",
        "Execution packet",
        "Branch or worktree",
        "Review mode",
        "Reviewer lane",
        "Inputs reviewed",
        "Packet-only review possible",
        "Confidence statement",
        "Criteria fully evidenced",
        "Criteria still missing evidence",
        "Evidence trust level for next-slice continuation",
        "Safe to build on",
        "Drift class seen",
        "Reopened gate",
        "Continue to next slice",
        "Recommendation",
        "ADR state checked",
        "Waivers checked",
        "Steward follow-up required",
    ],
    "test-report.md": [
        "Task ID",
        "Execution packet",
        "Branch or worktree",
        "Changed surface",
        "Chosen test level",
        "Why this level is enough",
        "Happy path covered",
        "Edge, failure, or regression covered",
    ],
}

SECTION_HEADINGS = {
    "working-memory.md": [
        "## Task Snapshot",
        "## Tier Entry Rationale",
        "## Gate Status",
        "## Current Milestone",
        "## Milestone Continuation",
        "## Decisions",
        "## Drift And Replan",
        "## Blockers And Waivers",
        "## Next Steps",
        "## Resume Here",
    ],
    "plan.md": [
        "## Objective",
        "## Tier And Entry Check",
        "## Accepted Execution Brief",
        "## Plan Acceptance Criteria",
        "## Success Criteria",
        "## Constraints And Assumptions",
        "## Non-Goals",
        "## Research Triggers",
        "## Architecture And Control-Surface Triggers",
        "## ADR And Architecture Decision Record",
        "## Clean-Slate Challenge Gate",
        "## Rollback, Reversibility, And Observability",
        "## Affected Surfaces",
        "## Milestones And Review Loops",
        "## Codex App Routing",
        "## Validation Strategy",
        "## Docs, Rollout, And Deferred Impact",
        "## Resume Guide",
    ],
    "review-report.md": [
        "## Packet Context",
        "## Scope",
        "## Isolation And Review Mode",
        "## Review Lenses",
        "## Findings",
        "## Acceptance Trace Review",
        "## Milestone Decision",
        "## Merge Or Completion Gate",
        "## Residual Risk And Waivers",
        "## Workflow Retro Signals",
    ],
    "test-report.md": [
        "## Execution Context",
        "## Commands",
        "## Changed Surface And Test-Level Rationale",
        "## Behavior Matrix",
        "## Acceptance Criteria Trace",
        "## Evidence",
        "## Rollback And Observability Checks",
        "## Coverage Gaps And Follow-Ups",
    ],
    "release-rollout-note.md": [
        "## Change Summary",
        "## Migration Notes",
        "## Rollback And Stop Conditions",
        "## Fallback And Compatibility",
        "## Open Risks",
    ],
}

BEHAVIOR_PREFIXES = (
    ".agents/",
    ".codex/",
    "docs/",
    "scripts/",
    "tests/",
)
BEHAVIOR_FILES = {
    "AGENTS.md",
    "README.md",
}

ADR_REQUIRED_PREFIXES = (
    ".agents/",
    ".codex/",
    "scripts/workflow/",
)
ADR_REQUIRED_FILES = {
    "AGENTS.md",
    "docs/workflow.md",
    "docs/task-packets.md",
}

RELEASE_HYGIENE_PREFIXES = (
    ".agents/",
    ".codex/",
    "docs/",
    "scripts/workflow/",
)
RELEASE_HYGIENE_FILES = {
    "AGENTS.md",
    "README.md",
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
    task_id: str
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
    task_id = branch.split("/", 1)[1]
    return task_id or None


def packet_dir_for(repo_root: Path, task_id: str) -> tuple[Path, str]:
    packet_rel = f"docs/execution/tasks/{task_id}"
    return repo_root / packet_rel, packet_rel


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def read_optional(path: Path) -> str:
    if not path.exists():
        return ""
    return read_text(path)


def parse_list_field(text: str, field_name: str) -> str:
    pattern = re.compile(rf"^- {re.escape(field_name)}:[ \t]*(.*)$", re.MULTILINE)
    match = pattern.search(text)
    return match.group(1).strip() if match else ""


def normalize_field_value(value: str) -> str:
    return value.strip().strip("`").strip()


def doc_has_required_fields(text: str, required_fields: list[str]) -> bool:
    for field_name in required_fields:
        value = normalize_field_value(parse_list_field(text, field_name))
        if not value:
            return False
    return True


def missing_required_fields(text: str, required_fields: list[str]) -> list[str]:
    missing: list[str] = []
    for field_name in required_fields:
        value = normalize_field_value(parse_list_field(text, field_name))
        if not value:
            missing.append(field_name)
    return missing


def doc_has_placeholders(doc_name: str, text: str) -> bool:
    return any(placeholder in text for placeholder in DOC_PLACEHOLDERS.get(doc_name, []))


def doc_has_required_sections(doc_name: str, text: str) -> bool:
    return all(heading in text for heading in SECTION_HEADINGS.get(doc_name, []))


def doc_ready(doc_name: str, path: Path) -> bool:
    if not path.exists():
        return False
    text = read_text(path)
    if doc_has_placeholders(doc_name, text):
        return False
    if not doc_has_required_sections(doc_name, text):
        return False
    required_fields = FIELD_PREFIXES.get(doc_name)
    if required_fields and not doc_has_required_fields(text, required_fields):
        return False
    return True


def collect_waiver_ids(packet_dir: Path) -> set[str]:
    waiver_pattern = re.compile(r"Waiver ID:\s*(WF-[A-Z0-9-]+)")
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

    return "T1"


def detect_current_gate(packet_dir: Path) -> str:
    working_memory = read_optional(packet_dir / "working-memory.md")
    return normalize_field_value(parse_list_field(working_memory, "Current gate"))


def build_context(repo_root: Path, task_id: str | None, explicit_tier: str | None) -> PacketContext:
    branch = current_branch(repo_root)
    effective_task_id = task_id or branch_task_id(branch)
    if not effective_task_id:
        raise SystemExit("Missing --task-id and current branch is not `codex/<task-id>`.")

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


def resolve_changed_files(context: PacketContext, changed_files_override: list[str], staged: bool) -> list[str]:
    if changed_files_override:
        return sorted(set(changed_files_override))

    git_args = ["diff", "--name-only"]
    if staged:
        git_args.append("--cached")
    else:
        git_args.append("HEAD")

    try:
        output = run_git(context.repo_root, *git_args)
    except subprocess.CalledProcessError:
        output = run_git(context.repo_root, "diff", "--name-only")

    changed_files = {line for line in output.splitlines() if line.strip()}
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


def is_release_hygiene_change(path: str) -> bool:
    return path in RELEASE_HYGIENE_FILES or path.startswith(RELEASE_HYGIENE_PREFIXES)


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


def t2_clean_slate_ready(context: PacketContext) -> bool:
    plan_text = read_optional(context.file_path("plan.md"))
    required = normalize_field_value(parse_list_field(plan_text, "Clean-slate review required")).lower()
    lane = normalize_field_value(parse_list_field(plan_text, "Clean-slate reviewer lane"))
    status = normalize_field_value(parse_list_field(plan_text, "Clean-slate status")).lower()
    evidence = normalize_field_value(parse_list_field(plan_text, "Clean-slate evidence"))
    waiver_id = normalize_field_value(parse_list_field(plan_text, "Clean-slate waiver ID"))
    residual_risk = normalize_field_value(parse_list_field(plan_text, "Clean-slate residual risk"))

    if required != "yes":
        return False
    if status == "passed":
        if not lane or not evidence:
            return False
        if "single-thread fallback" in lane.lower():
            return False
        return True
    if status == "waived":
        if not waiver_id or not residual_risk:
            return False
        return True
    return False


def packet_files_changed(changed_files: list[str], context: PacketContext) -> bool:
    return any(path in packet_file_paths(context) for path in changed_files)


def behavior_changes(changed_files: list[str]) -> bool:
    return any(is_behavior_change(path) for path in changed_files)


def adr_required_changes(changed_files: list[str]) -> bool:
    return any(is_adr_required_change(path) for path in changed_files)


def release_hygiene_changes(changed_files: list[str]) -> bool:
    return any(is_release_hygiene_change(path) for path in changed_files)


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


def waiver_fix_text(context: PacketContext, rule_id: str) -> str:
    return (
        f"If you must bypass it, record `Waiver ID: {rule_id}` in "
        f"`{context.file_rel('working-memory.md')}`."
    )


def default_fix(context: PacketContext, rule_id: str) -> str:
    if rule_id == "WF-PLAN":
        return (
            f"Refresh `{context.file_rel('working-memory.md')}` and `{context.file_rel('plan.md')}`, "
            f"then rerun `./scripts/workflow/preflight.sh --task-id {context.task_id}`. "
            f"{waiver_fix_text(context, rule_id)}"
        )
    if rule_id == "WF-PACKET-FRESHNESS":
        return (
            f"Update the active packet in `{context.packet_rel}/` in the same slice as the substantive change. "
            f"{waiver_fix_text(context, rule_id)}"
        )
    if rule_id == "WF-TEST-EVIDENCE":
        return (
            f"Refresh `{context.file_rel('test-report.md')}` with commands, evidence, and remaining gaps. "
            f"{waiver_fix_text(context, rule_id)}"
        )
    if rule_id == "WF-ADR":
        return (
            f"Point `{context.file_rel('plan.md')}` at a real ADR and make sure that ADR exists. "
            f"{waiver_fix_text(context, rule_id)}"
        )
    if rule_id == "WF-CHALLENGE":
        return (
            f"Refresh the clean-slate section in `{context.file_rel('plan.md')}` so the T2 challenge outcome is explicit, "
            f"then rerun `./scripts/workflow/preflight.sh --task-id {context.task_id}`. "
            f"{waiver_fix_text(context, rule_id)}"
        )
    if rule_id == "WF-REVIEW":
        return (
            f"Refresh `{context.file_rel('review-report.md')}` with the final review evidence and recommendation. "
            f"{waiver_fix_text(context, rule_id)}"
        )
    if rule_id == "WF-RELEASE-HYGIENE":
        return (
            f"Refresh `{context.file_rel('release-rollout-note.md')}` with rollout, rollback, and open-risk notes. "
            f"{waiver_fix_text(context, rule_id)}"
        )
    if rule_id.startswith("WF-SYNC"):
        return (
            "Run the sync audit, reconcile the local checkout with the configured remote trunk, "
            f"then rerun the workflow gate. Use `./scripts/workflow/sync-check.sh start` before broad work "
            f"and `./scripts/workflow/sync-check.sh end` before PR or closeout. {waiver_fix_text(context, rule_id)}"
        )
    raise ValueError(f"Unknown rule id: {rule_id}")


def add_finding(
    findings: list[Finding],
    context: PacketContext,
    rule_id: str,
    severity: str,
    summary: str,
    fix: str | None = None,
) -> None:
    if rule_id in context.waivers:
        return
    findings.append(
        Finding(
            rule_id=rule_id,
            severity=severity,
            summary=summary,
            fix=fix or default_fix(context, rule_id),
        )
    )


def apply_preflight_checks(context: PacketContext, findings: list[Finding]) -> None:
    if TIER_ORDER[context.tier] < TIER_ORDER["T1"]:
        return

    if not context.packet_dir.exists():
        add_finding(
            findings,
            context,
            "WF-PLAN",
            "error",
            f"The task packet directory does not exist yet: `{context.packet_rel}`.",
        )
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

    if context.tier == "T2":
        plan_text = read_optional(context.file_path("plan.md"))
        missing_rollback_fields = missing_required_fields(
            plan_text,
            [
                "Rollback owner",
                "Rollback action",
                "Reversibility limits",
                "Stop condition",
                "Observability signals to watch",
                "Expected failure modes",
            ],
        )
        if missing_rollback_fields:
            add_finding(
                findings,
                context,
                "WF-PLAN",
                "error",
                "The T2 plan is missing rollback, reversibility, or observability details required before broad implementation starts.",
            )

        if not has_adr_ready(context):
            add_finding(
                findings,
                context,
                "WF-ADR",
                "error",
                "This T2 task needs a real ADR path and decision record before broad implementation starts.",
            )

        if not t2_clean_slate_ready(context):
            add_finding(
                findings,
                context,
                "WF-CHALLENGE",
                "error",
                "The T2 plan must say whether the clean-slate challenge passed or was explicitly waived before broad implementation starts.",
            )

    settings = load_workflow_settings(context.repo_root)
    if settings.collaboration_mode == "co-op":
        audit = run_sync_audit(context.repo_root, "start")
        for audit_finding in audit.findings:
            add_finding(
                findings,
                context,
                audit_finding.rule_id,
                audit_finding.severity,
                audit_finding.summary,
                audit_finding.fix,
            )


def apply_ship_checks(context: PacketContext, changed_files: list[str], findings: list[Finding]) -> None:
    if TIER_ORDER[context.tier] < TIER_ORDER["T1"]:
        return

    substantive_changes = [path for path in changed_files if path not in packet_file_paths(context)]
    if substantive_changes and not packet_files_changed(changed_files, context):
        add_finding(
            findings,
            context,
            "WF-PACKET-FRESHNESS",
            "error",
            f"The current slice changes `{summarize_changed_paths(substantive_changes)}` but no execution-packet files are updated in the same slice.",
        )

    if behavior_changes(changed_files) and not test_report_ready(context):
        add_finding(
            findings,
            context,
            "WF-TEST-EVIDENCE",
            "error",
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

    if not review_report_ready(context):
        add_finding(
            findings,
            context,
            "WF-REVIEW",
            "error",
            "Final ship checks need a ready `review-report.md` for non-trivial work.",
        )

    if not test_report_ready(context):
        add_finding(
            findings,
            context,
            "WF-TEST-EVIDENCE",
            "error",
            "Final ship checks need a ready `test-report.md` for non-trivial work.",
        )

    if not release_note_ready(context):
        if context.tier == "T2":
            add_finding(
                findings,
                context,
                "WF-RELEASE-HYGIENE",
                "error",
                "T2 ship checks need a ready `release-rollout-note.md` unless you record a waiver.",
            )
        elif release_hygiene_changes(changed_files):
            add_finding(
                findings,
                context,
                "WF-RELEASE-HYGIENE",
                "warning",
                "This T1 ship check changed maintainer-facing workflow or rollout surfaces, so a ready `release-rollout-note.md` is still expected before closeout.",
            )

    settings = load_workflow_settings(context.repo_root)
    if settings.collaboration_mode == "co-op":
        audit = run_sync_audit(context.repo_root, "end")
        for audit_finding in audit.findings:
            add_finding(
                findings,
                context,
                audit_finding.rule_id,
                audit_finding.severity,
                audit_finding.summary,
                audit_finding.fix,
            )


def print_findings(stage: str, context: PacketContext, findings: list[Finding]) -> int:
    header = f"Workflow {stage} check for `{context.packet_rel}` on `{context.branch}`"
    print(header)
    print(f"Tier: {context.tier}")

    if not findings:
        print("Result: passed")
        return 0

    errors = [finding for finding in findings if finding.severity == "error"]

    for finding in findings:
        print()
        print(f"[{finding.severity.upper()}] {finding.rule_id}")
        print(f"- Problem: {finding.summary}")
        print(f"- Fix: {finding.fix}")

    print()
    if errors:
        print("Result: failed")
        return 1

    print("Result: warnings")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Workflow packet enforcement checks.")
    parser.add_argument("stage", choices=["preflight", "ship"])
    parser.add_argument("--repo-root")
    parser.add_argument("--task-id")
    parser.add_argument("--tier", choices=["T0", "T1", "T2"])
    parser.add_argument("--staged", action="store_true")
    parser.add_argument("--changed-file", action="append", default=[])
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = detect_repo_root(args.repo_root)
    context = build_context(repo_root, args.task_id, args.tier)
    findings: list[Finding] = []
    apply_preflight_checks(context, findings)
    if args.stage == "ship":
        changed_files = resolve_changed_files(context, args.changed_file, args.staged)
        apply_ship_checks(context, changed_files, findings)
    return print_findings(args.stage, context, findings)


if __name__ == "__main__":
    sys.exit(main())
