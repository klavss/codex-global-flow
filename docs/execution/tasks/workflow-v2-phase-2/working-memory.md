# Working Memory

## Task Snapshot

- Task ID: `workflow-v2-phase-2`
- Task: Implement Phase 2 of Workflow V2 by making tiering, gates, architecture ownership, drift handling, ADR discipline, and T2 rollback or observability rules explicit and coherent across docs, templates, and workflow checks.
- Tier: `T2`
- Owner: main Codex write lane
- Current gate: `Gate 6 - Merge And Completion`
- Current milestone: final closeout with passing workflow checks, refreshed review and test evidence, and breaking-change notes ready for handoff
- Isolation mode: main write lane plus read-only helper lanes for clean-slate review, architecture critique, QA proof shaping, and current-doc research
- Execution packet: `docs/execution/tasks/workflow-v2-phase-2/`
- Worktree or branch: `codex/workflow-v2-review`
- Last updated: `2026-04-04`

## Tier Entry Rationale

Verified:
- This slice changes the workflow contract itself across gate definitions, role rules, contracts, execution templates, enforcement wording, and top-level maintainer guidance.
- The blast radius crosses architecture-sensitive workflow boundaries, helper-lane ownership, proof expectations, and rollback assumptions for future non-trivial tasks.
- A lower tier would underweight the risk of making the process stricter in one surface while leaving another surface ambiguous.

## Gate Status

| Gate | Status | Notes |
| --- | --- | --- |
| Classify | `passed` | The task is `T2` because it changes workflow contracts, control surfaces, templates, and enforcement logic. |
| Plan Acceptance | `passed` | The Phase 2 plan, research note, ADR path, and rollback or observability story were refreshed before broad edits continued. |
| Challenge | `passed` | Required read-only clean-slate, architecture, QA, and docs-research helper passes completed before editing the final design. |
| Architecture | `passed` | Architecture-trigger rules, decision ownership, ADR discipline, and T2 rollback or observability notes are now explicit in the workflow references and ADR-0002. |
| Execute Slice | `passed` | Core workflow docs, templates, repo-facing summaries, enforcement wording, and guard or test surfaces are updated coherently. |
| Prove And Review | `passed` | Targeted workflow tests passed and the refreshed review or test packet now traces acceptance criteria to evidence. |
| Merge And Completion | `passed` | `preflight`, `commit-check`, and `ship-check` all passed against the refreshed Phase 2 packet. |

## Current Milestone

Verified:
- The workflow contract now uses one explicit `T0 / T1 / T2` model across repo-facing docs, BotBrigade references, templates, and ADR-0002.
- `architecture_reviewer` and `workflow_steward` are now described with explicit boundaries: read-only triggered critic versus post-task continuous-improvement lane.
- The packet templates and workflow guard now require milestone continuation, architecture-trigger, acceptance-trace, and changed-surface or test-level sections instead of implying them.
- Targeted workflow tests passed after the stricter packet and guard contract landed.
- `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-2`, `./scripts/workflow/commit-check.sh --task-id workflow-v2-phase-2`, and `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-2` all passed.

## Milestone Continuation

- Continue building on this milestone: yes
- Why: the patch is coherent, targeted tests and workflow checks passed, and the remaining work is only user-facing closeout
- Required reopen before continuing: reopen `Gate 4 - Execute Slice` only if a final coherence sweep surfaces a fresh contradiction between docs, templates, and guard behavior

## Decisions

| Decision | Why | Status | ADR or Note |
| --- | --- | --- | --- |
| Use a dedicated Phase 2 task packet instead of reusing the finished Phase 1 packet. | Phase 2 needs its own resumable proof trail and should not blur with the already-closed artifact-contract slice. | `accepted` | this packet |
| Update `ADR-0002` as the durable decision record for Phase 2 instead of creating a brand-new ADR unless scope expands again. | ADR-0002 already owns tiering, gates, and governance roles; Phase 2 is tightening that same decision family. | `accepted` | `docs/adr/ADR-0002-tiered-workflow-gates-and-governance.md` |
| Treat `Lead` as the in-flight decider, `Architecture Reviewer` as a read-only triggered critic, and `Workflow Steward` as post-task continuous improvement only. | That keeps one-owner write-lane control while still making architecture and workflow-health review explicit. | `accepted` | helper findings plus ADR-0002 update |
| Use current official Codex docs to refresh wording around hooks, subagents, local environments, and AGENTS discovery. | Those external claims are time-sensitive enough that stale wording would weaken the workflow contract itself. | `accepted` | `research-note.md` |
| Tighten `workflow_guard.py` field parsing so blank packet fields cannot accidentally inherit the next line and pass as valid evidence. | The stricter Phase 2 packet contract is not real if empty rollback or review fields can still pass the guard. | `accepted` | `scripts/workflow/workflow_guard.py` plus `tests/test_workflow_enforcement.py` |

## Drift And Replan

- Current drift class: `minor`
- Why this drift class fits: the scope stayed inside the requested Phase 2 workflow-contract slice, but validation exposed one guard-parsing bug and one repo-facing wording gap that needed a focused follow-up inside the same slice
- Trigger: empty rollback fields in a test packet could still pass the guard because list-field parsing consumed the next line
- Reopened gate: `Gate 4 - Execute Slice`
- Replan action: tighten `workflow_guard.py` field parsing, add explicit enforcement tests for the new architecture and acceptance-trace sections, and refresh the repo-facing docs that still lagged behind the stricter contract

## Blockers And Waivers

Pending:
- Blocker:
  Impact: none
  Next action: none

- Waiver:
  Waiver ID: none
  Gate: none
  Why: none
  Risk accepted: none
  Review by: none

## Next Steps

1. Summarize the new tiers, roles, gates, and breaking changes for the user.
2. Call out the final proof commands and the explicit packet locations that now define the stricter contract.
3. Keep watching for future `T0` heaviness during dogfooding and route repeated friction to `workflow_steward`.

## Resume Here

- Start with: `docs/execution/tasks/workflow-v2-phase-2/plan.md`
- Then check: `docs/execution/tasks/workflow-v2-phase-2/test-report.md`, `docs/execution/tasks/workflow-v2-phase-2/review-report.md`, `docs/execution/tasks/workflow-v2-phase-2/release-rollout-note.md`, and `docs/adr/ADR-0002-tiered-workflow-gates-and-governance.md`
