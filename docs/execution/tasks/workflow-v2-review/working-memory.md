# Working Memory

## Task Snapshot

- Task ID: `workflow-v2-review`
- Task: Implement Phase 1 of Workflow V2 by making tracked execution artifacts the canonical, durable shared memory for worktrees, handoff, interruption recovery, and multi-agent collaboration.
- Tier: `T2`
- Owner: main Codex write lane
- Current gate: `Gate 4 - Execute Slice`
- Current milestone: land the contract-hardening patch across templates, shims, scripts, docs, and tests without leaving any conflicting guidance behind
- Isolation mode: `single-thread fallback`; the current client only allows spawned agents when the user explicitly asks for delegation, so planning and review discipline stay in one thread for this slice
- Execution packet: `docs/execution/tasks/workflow-v2-review`
- Worktree or branch: `codex/workflow-v2-review`
- Last updated: `2026-04-03`

## Tier Entry Rationale

Verified:
- This slice changes the repo’s workflow contract, tracked artifact model, setup scripts, enforcement checks, templates, and maintainer guidance.
- The blast radius crosses architecture, control surfaces, migration shims, and review or resume behavior.
- A lower tier would underweight rollback, documentation, and integrity-check risk.

## Gate Status

| Gate | Status | Notes |
| --- | --- | --- |
| Classify | `passed` | The task is `T2` because it changes workflow rules, tracked memory rules, and compatibility shims. |
| Plan Acceptance | `passed` | The accepted plan keeps the slice on canonical artifact cleanup and contract hardening, not a new workflow redesign. |
| Challenge | `passed` | Repo-wide doc, script, and test inspection surfaced the main conflicts. `single-thread fallback` is recorded honestly. |
| Architecture | `passed` | ADR-0001 is the durable decision record for the canonical tracked-artifact model and Phase 1 rollout. |
| Execute Slice | `in_progress` | The repo still has conflicting live guidance, stale packet content, and a root `CURRENT_WORK.md` shim that behaves like an active board. |
| Prove And Review | `pending` | Proof will require workflow checks plus workflow integrity and enforcement tests after the contract changes land. |
| Merge And Completion | `pending` | Closeout still needs refreshed review, test, and rollout artifacts for this task. |

## Current Milestone

Verified:
- The canonical durable structure already exists under `docs/execution/` and `docs/adr/`.
- The remaining Phase 1 work is operational: align the docs, templates, scripts, tests, and shims so they all point at the same tracked artifact model.

## Decisions

| Decision | Why | Status | ADR or Note |
| --- | --- | --- | --- |
| Keep tracked execution docs under `docs/execution/` and ADRs under `docs/adr/` as the only canonical shared workflow memory. | Shared continuity must survive worktrees, handoff, interruption recovery, and review. | `accepted` | `docs/adr/ADR-0001-canonical-execution-artifacts.md` |
| Keep `.botbrigade/` only as optional local scratch. | Ignored notes are useful for private thinking, but they are not durable enough for shared continuity. | `accepted` | `docs/adr/ADR-0001-canonical-execution-artifacts.md` |
| Keep task packets as the default active packet on branch-backed non-trivial work. | The workflow guard already selects the branch task packet when it exists, so the canonical task memory should live there for this branch. | `accepted` | `docs/worktree-protocol.md` |
| Convert root `CURRENT_WORK.md` and `BACKLOG.md` into compatibility shims, not active execution boards. | The repo cannot claim one canonical tracked model while keeping a second live active-board surface at the root. | `accepted` | `docs/adr/ADR-0001-canonical-execution-artifacts.md` |

## Drift And Replan

- Current drift class: `minor`
- Trigger: the existing branch packet was broader than the user’s requested Phase 1 slice and needed to be narrowed to the artifact-model work that is actually in scope
- Reopened gate: `Gate 1 - Plan Acceptance`
- Replan action: replace the broader finalization plan with the narrower Phase 1 artifact-contract implementation plan before coding continues

## Blockers And Waivers

Pending:
- Blocker:
  Impact: none
  Next action: continue the contract-hardening patch, then run workflow checks and tests

- Waiver:
  Waiver ID: `WF-SINGLE-THREAD-2026-04-03`
  Gate: `Gate 2 - Challenge`
  Why: the current client policy only permits helper agents when the user explicitly asks for delegation, so this slice cannot use isolated read-only helper lanes automatically
  Risk accepted: review confidence is lower than a true clean-slate helper run, so the repo checks and closeout notes must be extra explicit
  Review by: `Gate 6 - Merge And Completion`

## Next Steps

1. Refresh the templates, docs, skill references, and shims so the tracked packet is the only durable shared memory path.
2. Tighten the workflow scripts and integrity checks around the new artifact contract.
3. Run the workflow guard scripts and repo tests, then close with refreshed proof and rollout notes.

## Resume Here

- Start with: `docs/execution/tasks/workflow-v2-review/plan.md`
- Then check: `docs/execution/README.md`, `docs/execution/templates/`, `scripts/workflow/`, `AGENTS.md`, and `README.md`
