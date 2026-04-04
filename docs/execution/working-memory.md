# Working Memory

## Task Snapshot

- Task ID: `workflow-v2-phase-1-artifacts`
- Task: Implement Phase 1 of Workflow V2 by making tracked execution artifacts the canonical, durable shared memory for worktrees, handoff, interruption recovery, and multi-agent collaboration.
- Tier: `T2`
- Owner: main Codex write lane
- Current gate: `Gate 6 - Merge And Completion`
- Current milestone: close the Phase 1 artifact-contract slice with passing workflow checks, passing tests, and refreshed rollout notes
- Isolation mode: `single-thread fallback`; the current client only allows spawned agents when the user explicitly asks for delegation, so planning and review discipline stayed in one thread for this slice
- Execution packet: top-level `docs/execution/*.md` compatibility local-mode mirror of the current Phase 1 slice
- Worktree or branch: `codex/workflow-v2-review`
- Last updated: `2026-04-03`

## Tier Entry Rationale

Verified:
- This slice changed the repo’s workflow contract, tracked artifact model, setup scripts, enforcement checks, templates, and maintainer guidance.
- The blast radius crossed architecture, control surfaces, migration shims, and review or resume behavior.

## Gate Status

| Gate | Status | Notes |
| --- | --- | --- |
| Classify | `passed` | The task is `T2` because it changes workflow rules, tracked memory rules, and compatibility shims. |
| Plan Acceptance | `passed` | The accepted plan stayed focused on Phase 1 artifact cleanup and contract hardening. |
| Challenge | `passed` | Repo-wide doc, script, and test inspection surfaced the key conflicts. `single-thread fallback` was recorded honestly. |
| Architecture | `passed` | ADR-0001 is the durable decision record for the canonical tracked-artifact model and Phase 1 rollout. |
| Execute Slice | `passed` | The docs, templates, shims, scripts, and tests now agree on the tracked artifact model. |
| Prove And Review | `passed` | Workflow checks, targeted suites, and the full repo suite passed after the patch. |
| Merge And Completion | `passed` | Review, test, backlog, and rollout artifacts are refreshed for the completed slice. |

## Current Milestone

Verified:
- Tracked execution docs under `docs/execution/` and ADRs under `docs/adr/` now read as the only canonical shared workflow memory.
- Root `CURRENT_WORK.md` and root `BACKLOG.md` now act as compatibility pointers instead of live execution boards.
- `.botbrigade/` remains optional scratch only, and the setup path no longer bootstraps it automatically.

## Decisions

| Decision | Why | Status | ADR or Note |
| --- | --- | --- | --- |
| Keep tracked execution docs under `docs/execution/` and ADRs under `docs/adr/` as the only canonical shared workflow memory. | Shared continuity must survive worktrees, handoff, interruption recovery, and review. | `accepted` | `docs/adr/ADR-0001-canonical-execution-artifacts.md` |
| Keep `.botbrigade/` only as optional local scratch. | Ignored notes are useful for private thinking, but they are not durable enough for shared continuity. | `accepted` | `docs/adr/ADR-0001-canonical-execution-artifacts.md` |
| Keep task packets as the canonical active packet for new `T1` and `T2` work. | Deterministic packet selection is clearer than keeping the top-level packet as a second normal mode. | `accepted` | `docs/adr/ADR-0010-task-packets-are-the-canonical-non-trivial-packet.md` |
| Convert root `CURRENT_WORK.md` and `BACKLOG.md` into compatibility shims, not active execution boards. | The repo cannot claim one canonical tracked model while keeping a second live active-board surface at the root. | `accepted` | `docs/adr/ADR-0001-canonical-execution-artifacts.md` |

## Drift And Replan

- Current drift class: `minor`
- Trigger: the broader branch packet was narrowed to the actual Phase 1 slice before implementation continued
- Reopened gate: `Gate 1 - Plan Acceptance`
- Replan action: resolved by replacing the broader finalization plan with the narrower Phase 1 artifact-contract implementation plan

## Blockers And Waivers

Pending:
- Blocker:
  Impact: none
  Next action: none

- Waiver:
  Waiver ID: `WF-SINGLE-THREAD-2026-04-03`
  Gate: `Gate 2 - Challenge`
  Why: the current client policy only permits helper agents when the user explicitly asks for delegation, so this slice could not use isolated read-only helper lanes automatically
  Risk accepted: review confidence is lower than a true clean-slate helper run, so the repo checks and closeout notes needed to be extra explicit
  Review by: complete

## Next Steps

1. Keep using task packets as the canonical active packet for new `T1` and `T2` work.
2. Treat the top-level packet only as a compatibility fallback on non-task branches.
3. Use `workflow steward` if compatibility-path drift starts recurring again.

## Resume Here

- Start with: `docs/execution/plan.md`
- Then check: `docs/execution/test-report.md`, `docs/execution/review-report.md`, and `docs/execution/release-rollout-note.md`
