#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import workflow_guard


def repo_root_from_payload(payload: dict) -> Path:
    cwd = payload.get("cwd")
    if not cwd:
        return Path.cwd()
    try:
        return Path(
            subprocess.run(
                ["git", "-C", cwd, "rev-parse", "--show-toplevel"],
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
        )
    except subprocess.CalledProcessError:
        return Path(cwd)


def build_context(payload: dict) -> workflow_guard.PacketContext:
    repo_root = repo_root_from_payload(payload)
    return workflow_guard.build_context(repo_root, None, None)


def is_non_trivial_prompt(prompt: str) -> bool:
    return bool(
        re.search(
            r"\b(implement|refactor|migrate|redesign|overhaul|workflow|phase|ship|merge|install|uninstall|architecture)\b",
            prompt,
            re.IGNORECASE,
        )
    )


def user_prompt_submit(payload: dict) -> int:
    prompt = payload.get("prompt", "")
    if not is_non_trivial_prompt(prompt):
        return 0

    context = build_context(payload)
    findings: list[workflow_guard.Finding] = []
    workflow_guard.apply_preflight_checks(context, findings)
    if not findings:
        return 0

    command = workflow_guard.recommended_stage_command(context, "preflight")
    message = (
        "Workflow reminder: non-trivial work should pass the repo preflight first. "
        f"Run `{command}` or refresh `{context.file_rel('working-memory.md')}` and "
        f"`{context.file_rel('plan.md')}` before broad implementation."
    )
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "UserPromptSubmit",
                    "additionalContext": message,
                }
            }
        )
    )
    return 0


def deny_command(reason: str) -> int:
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                }
            }
        )
    )
    return 0


def concise_fix_text(fix: str) -> str:
    return fix.split(" If you must bypass it,")[0].strip()


def denial_reason(context: workflow_guard.PacketContext, stage: str, finding: workflow_guard.Finding) -> str:
    command = workflow_guard.recommended_stage_command(context, stage)
    fix = concise_fix_text(finding.fix)
    return (
        f"Workflow {stage} check failed. Run `{command}`. "
        f"First blocker: {finding.summary} {fix}"
    )


def pre_tool_use(payload: dict) -> int:
    command = payload.get("tool_input", {}).get("command", "")
    context = build_context(payload)

    if re.search(r"^\s*git\s+commit\b", command):
        changed_files = workflow_guard.resolve_changed_files(context, [], True, "commit")
        findings: list[workflow_guard.Finding] = []
        workflow_guard.apply_preflight_checks(context, findings)
        workflow_guard.apply_change_checks(context, changed_files, findings, "commit")
        errors = [finding for finding in findings if finding.severity == "error"]
        if errors:
            return deny_command(denial_reason(context, "commit", errors[0]))

    if re.search(r"^\s*(git\s+push\b|gh\s+pr\s+create\b|git\s+merge\b)", command):
        changed_files = workflow_guard.resolve_changed_files(context, [], False, "ship")
        findings: list[workflow_guard.Finding] = []
        workflow_guard.apply_preflight_checks(context, findings)
        workflow_guard.apply_change_checks(context, changed_files, findings, "ship")
        workflow_guard.apply_ship_checks(context, changed_files, findings)
        errors = [finding for finding in findings if finding.severity == "error"]
        if errors:
            return deny_command(denial_reason(context, "ship", errors[0]))

    return 0


def stop_hook(payload: dict) -> int:
    if payload.get("stop_hook_active"):
        return 0

    context = build_context(payload)
    if "Gate 6" not in context.current_gate and "Merge And Completion" not in context.current_gate:
        return 0

    changed_files = workflow_guard.resolve_changed_files(context, [], False, "ship")
    findings: list[workflow_guard.Finding] = []
    workflow_guard.apply_preflight_checks(context, findings)
    workflow_guard.apply_change_checks(context, changed_files, findings, "ship")
    workflow_guard.apply_ship_checks(context, changed_files, findings)
    errors = [finding for finding in findings if finding.severity == "error"]
    if not errors:
        return 0

    reason = (
        "Finish the workflow ship checks before stopping. "
        + denial_reason(context, "ship", errors[0])
    )
    print(json.dumps({"decision": "block", "reason": reason}))
    return 0


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: codex_hook.py <user-prompt-submit|pre-tool-use|stop>")

    payload = json.load(sys.stdin)
    mode = sys.argv[1]

    if mode == "user-prompt-submit":
        return user_prompt_submit(payload)
    if mode == "pre-tool-use":
        return pre_tool_use(payload)
    if mode == "stop":
        return stop_hook(payload)

    raise SystemExit(f"Unknown hook mode: {mode}")


if __name__ == "__main__":
    sys.exit(main())
