# Working Memory

Use this file as the live shared task snapshot.

Refresh it whenever the gate, milestone, decision, drift, blocker, waiver, or next steps change.

For branch-backed, worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work, keep the active copy in `docs/execution/tasks/<task-id>/`.

## Task Snapshot

- Task ID: `workflow-v2-phase-6`
- Task: Finish Workflow V2 Phase 6 so research triggers, research-note discipline, workflow retro, recurring Codex app audits, and dogfooding are clearly wired through the repo contract and backed by practical proof.
- Tier: `T2`
- Owner: main Codex write lane
- Current gate: `Gate 6 - Merge And Completion`
- Current milestone: Phase 6 closeout with passing workflow suites, a manual read-only audit, and passing repo-owned audit and ship gates
- Isolation mode: `single-thread fallback`
- Execution packet: `docs/execution/tasks/workflow-v2-phase-6/`
- Worktree or branch: `codex/workflow-v2-review`
- Last updated: `2026-04-04`

## Tier Entry Rationale

Verified:
- This slice changes the repo's workflow contract for research, self-improvement, recurring audits, and closeout proof.
- The blast radius crosses maintainer guidance, Codex app workflow docs, execution templates, and integrity tests, so `T2` is the right tier.

## Gate Status

| Gate | Status | Notes |
| --- | --- | --- |
| Classify | `passed` | `T2` because the slice changes workflow-control surfaces and maintainer-facing guidance. |
| Plan Acceptance | `passed` | The Phase 6 packet, research note, success criteria, and proof path were refreshed before the shared docs moved. |
| Challenge | `waived` | `single-thread fallback` for the accepted proof path in this run. |
| Architecture | `passed` | ADR-0006 remained the right durable decision record; no new architecture decision was needed. |
| Execute Slice | `passed` | The docs, guard, and tests were tightened in one bounded Phase 6 finish slice. |
| Prove And Review | `passed` | `preflight`, both workflow suites, and a manual read-only workflow-health audit all passed or produced fixes that landed in the same slice. |
| Merge And Completion | `passed` | `audit-workflow.sh` and `ship-check.sh` both passed after the closeout artifacts were refreshed. |

## Current Milestone

Verified:
- The repo already contains most Phase 6 surfaces: `docs/workflow-research-and-retro.md`, `docs/automation-recipes.md`, `docs/workflow-dogfooding.md`, the research-note template, ADR-0006, and Phase 6 integrity assertions.
- The likely gap is not missing concepts. It is making the path more practical and better proven, especially around manual Codex app automation setup, anti-noise research-note guidance, and explicit integrity coverage for retro and dogfooding expectations.
- Current official Codex docs still support the repo's manual-first automation story, trusted-repo `.codex/config.toml` behavior, and worktree-backed automation guidance.
- The final Phase 6 proof now exists in tracked artifacts: `preflight`, both workflow suites, a manual read-only workflow-health audit, `audit-workflow`, and `ship-check` all passed for this packet.

## Milestone Continuation

- Continue building on this milestone: no
- Why: the current Phase 6 finish slice is complete and the closeout evidence is current
- Required reopen before continuing: reopen the plan if a future slice adds live scheduled automation evidence or if current Codex docs materially change the recurring-audit path

## Decisions

| Decision | Why | Status | ADR or Note |
| --- | --- | --- | --- |
| Treat Phase 6 as a gap-closing hardening pass, not a full redesign. | Most required surfaces already exist in the working tree. | `accepted` | this packet |
| Keep recurring audits manual-first and mostly read-only. | That matches both the repo contract and current official Codex guidance. | `accepted` | `docs/adr/ADR-0006-research-retro-and-automation-audits.md` |
| Keep `research-note.md` optional and short. | The workflow should learn without bloating every task packet. | `accepted` | `docs/workflow-research-and-retro.md` |

## Drift And Replan

- Current drift class: `none`
- Why this drift class fits: the slice is still a narrow Phase 6 completion pass on top of already-existing docs and tests
- Trigger: a long-lived review branch already carrying partial Workflow V2 work
- Reopened gate: none
- Replan action: none

## Blockers And Waivers

Pending:
- Blocker:
  Impact: none
  Next action: none

- Waiver:
  Waiver ID: WF-SINGLE-THREAD
  Gate: `Gate 2 - Challenge`
  Why: this run is using a single active write lane and does not depend on a helper-assisted review path for acceptance
  Risk accepted: clean-slate planning and review pressure are lower than a full helper-assisted run
  Review by: `Gate 6 - Merge And Completion`

## Next Steps

1. Treat this packet as the canonical closeout record for Phase 6.
2. Revisit live scheduled recurring-audit evidence only as a later workflow-maintenance slice.
3. Reopen Phase 6 only if official Codex behavior changes the recurring-audit or research-note contract.

## Resume Here

- Start with: `docs/execution/tasks/workflow-v2-phase-6/plan.md`
- Then check: `docs/workflow-research-and-retro.md`, `docs/automation-recipes.md`, `docs/workflow-dogfooding.md`, `docs/codex-app-workflow.md`, and `tests/test_workflow_integrity.py`
