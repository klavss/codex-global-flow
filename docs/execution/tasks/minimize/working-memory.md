# Working Memory

This is the only live shared memory for the Workflow V1 reset.

## Task Snapshot

- Task ID: `minimize`
- Task: reset this repo to one honest repo-first workflow path with no global bridge baggage
- Tier: `T2`
- Owner: Codex main thread
- Current gate: `Completed`
- Current milestone: final audit complete
- Isolation mode: `single-thread fallback`
- Execution packet: `docs/execution/tasks/minimize/`
- Worktree or branch: `codex/minimize`
- Last updated: `2026-04-05`

## Tier Entry Rationale

Verified:
- This work changes repo policy, docs, bootstrap behavior, agent topology, guards, tests, and install surfaces.
- A lower tier is not enough because the reset can break task continuity, bootstrap behavior, and validation contracts if it is done loosely.

## Gate Status

| Gate | Status | Notes |
| --- | --- | --- |
| Classify | `passed` | Accepted as `T2`. |
| Plan Acceptance | `passed` | The user approved the Workflow V1 reset plan. |
| Challenge | `passed` | Same-thread clean-slate challenge recorded because isolated helper lanes are unavailable in this session. |
| Architecture | `passed` | Same-thread sanity review supports a repo-first, task-packet-only model. |
| Execute Slice | `passed` | Duplicate surfaces were removed and the surviving docs, scripts, and skills were collapsed to the new model. |
| Prove And Review | `passed` | Repo-kit doctor, packet validation, preflight, repo tests, temp-repo bootstrap smoke, and stale-reference audit all passed. |
| Merge And Completion | `passed` | `./scripts/workflow/ship-check.sh --task-id minimize` passed. |

## Current Milestone

Verified:
- `docs/execution/tasks/minimize/` now exists and is the only live packet for this reset.
- The accepted end state is repo-first: one quickstart, one policy surface, one operator guide, one packet guide, one packet model, and no user-global install bridge.
- `python3 scripts/workflow/repo_kit.py doctor` passes on the repo after the reset.
- `./scripts/workflow/validate-worktree.sh --task-id minimize` and `./scripts/workflow/preflight.sh --task-id minimize` both pass on the live task packet.
- `./scripts/workflow/run-repo-tests.sh` passes with the new smaller contract suite.
- A fresh temp repo now bootstraps cleanly with `repo_kit.py init`, passes `doctor`, and can start a real task packet with `setup-worktree.sh`.
- The canonical docs, `.codex` surfaces, skills, and workflow scripts no longer reference the removed bridge or fallback surfaces.
- `./scripts/workflow/ship-check.sh --task-id minimize` passes.

## Milestone Continuation

- Continue building on this milestone: yes
- Why: only the user-facing summary remains.
- Required reopen before continuing: reopen only if a final read-through finds a missed contradiction.

## Decisions

| Decision | Why | Status | ADR or Note |
| --- | --- | --- | --- |
| Keep task packets only under `docs/execution/tasks/<task-id>/`. | One canonical memory model reduces drift and handoff confusion. | `accepted` | `docs/adr/ADR-0001-workflow-v1-reset.md` |
| Remove the global install story entirely. | This is a personal workflow repo and the bridge adds more maintenance than value. | `accepted` | `docs/adr/ADR-0001-workflow-v1-reset.md` |
| Keep only the highest-value read-only helper roles. | Planning, challenge, review, QA, research, and continuity still materially improve quality. | `accepted` | `docs/adr/ADR-0001-workflow-v1-reset.md` |
| Make explicit scripts authoritative and drop hook-first behavior. | Hooks are still under development and should not define the core contract here. | `accepted` | `docs/adr/ADR-0001-workflow-v1-reset.md` |

## Drift And Replan

- Current drift class: `none`
- Why this drift class fits: the implementation is still following the accepted reset plan without adding new goals.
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
  Gate: `Challenge and Review`
  Why: isolated helper lanes are not available in this session, so clean-slate and architecture review must run in the same thread.
  Risk accepted: lower independence and lower confidence than a true fresh-lane review
  Review by: owner during final audit

## Next Steps

1. Summarize what stayed, what was removed, and the merge recommendation.
2. Call out the remaining known risk.
3. Hand off the final audit.

## Resume Here

- Start with: the final audit summary.
- Then check: `docs/execution/tasks/minimize/test-report.md`, `docs/execution/tasks/minimize/review-report.md`, and `docs/adr/ADR-0001-workflow-v1-reset.md`.
