# Working Memory

Use this file as the live shared task snapshot.

Refresh it whenever the gate, milestone, decision, drift, blocker, waiver, or next steps change.

For non-trivial work, keep the active copy in `docs/execution/tasks/<task-id>/`.

## Task Snapshot

- Task ID: `co-op-truth-mode`
- Task: add an optional co-op trunk-truth mode to the repo kit so shared repos can enforce sync checks without making solo repos heavier
- Tier: `T2`
- Owner: main Codex write lane
- Collaboration profile: `solo`
- Designated trunk: `main`
- Current gate: `Prove And Review`
- Current milestone: implementation, docs, ADR, and tests are aligned
- Isolation mode: `single-thread fallback`
- Execution packet: `docs/execution/tasks/co-op-truth-mode/`
- Worktree or branch: `codex/clean-slate-gate`
- Last updated: `2026-04-08`

## Tier Entry Rationale

Verified:
- This is a workflow-contract change that affects bootstrap, docs, packet templates, guards, and tests.

## Gate Status

| Gate | Status | Notes |
| --- | --- | --- |
| Classify | `passed` | `T2` fits because the workflow contract itself changed. |
| Plan Acceptance | `passed` | The accepted brief, ADR need, and proof plan are explicit. |
| Challenge | `waived` | Helper lanes were not used in this run. |
| Architecture | `passed` | The contract change is recorded in `docs/adr/ADR-0003-co-op-trunk-truth-mode.md`. |
| Execute Slice | `passed` | Repo config, sync helper, guards, docs, and tests landed together. |
| Prove And Review | `in_progress` | Repo tests passed; closeout notes are being refreshed. |
| Merge And Completion | `pending` | Final closeout is still on this branch. |

For `T1` and `T2`, do not leave `Challenge` implied. Record whether it `passed` or was `waived`.

## Current Milestone

Verified:
- The repo kit now has `.codex/workflow.toml`, `sync-check.sh`, `sync_check.py`, opt-in `co-op` bootstrap flags, guard enforcement, docs, and coverage for dirty-start and stale-branch cases.

## Milestone Continuation

- Continue building on this milestone: yes
- Why: the accepted proof path still fits and the workflow contract stayed lean
- Required reopen before continuing: reopen if the config model grows beyond `solo` and `co-op`, or if deploy truth needs a provider-specific contract

## Decisions

| Decision | Why | Status | ADR or Note |
| --- | --- | --- | --- |
| keep trunk-truth enforcement opt-in | solo repos should stay light | `accepted` | `docs/adr/ADR-0003-co-op-trunk-truth-mode.md` |
| store repo mode in `.codex/workflow.toml` | the mode must survive repo-kit refreshes and stay repo-local | `accepted` | `docs/adr/ADR-0003-co-op-trunk-truth-mode.md` |
| enforce Git drift in guards but keep deploy checks explicit | local and remote truth are portable to automate, deploy truth is only partly portable | `accepted` | `docs/workflow.md` |

## Drift And Replan

- Current drift class: `none`
- Why this drift class fits: the shipped change still matches the accepted scope of optional co-op enforcement plus lean docs and tests
- Trigger: none
- Reopened gate: none
- Replan action: none

## Blockers And Waivers

Pending:
- Blocker:
  Impact: none
  Next action: none

- Waiver:
  Waiver ID: `WF-SINGLE-THREAD`
  Gate: `Challenge`
  Why: isolated helper lanes were not used for this workflow-contract change
  Risk accepted: lower review independence on the design choice
  Review by: owner

## Next Steps

1. Keep the packet and rollout note aligned with the final diff.
2. Decide whether to stage and ship the branch or split the change further.
3. If the contract changes again, reopen the ADR and proof story first.

## Resume Here

- Start with: `docs/workflow.md`, `scripts/workflow/sync_check.py`, `scripts/workflow/workflow_guard.py`, and the repo tests
- Then check: `docs/adr/ADR-0003-co-op-trunk-truth-mode.md` and `docs/execution/tasks/co-op-truth-mode/test-report.md`
