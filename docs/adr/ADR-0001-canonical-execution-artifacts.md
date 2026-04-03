# ADR-0001: Canonical Execution Artifacts

## Status

- Accepted

## Decision Type

- workflow-contract / control-surface / migration

## Owners

- workflow owner

## Date

- 2026-04-03

## Context

- The repo had a split task-memory model.
- Root guidance pointed people toward `CURRENT_WORK.md` and `BACKLOG.md`.
- BotBrigade guidance pointed people toward ignored `.botbrigade/` files.
- That made handoff, interruption recovery, worktree use, and multi-agent continuity too fragile because the shared story could live in ignored local files or in a second active-board surface.

## Decision

- Use tracked files under `docs/execution/` as the canonical shared task memory.
- Require `working-memory.md` and `plan.md` in the active packet for `T1` and `T2` work.
- Use `docs/execution/tasks/<task-id>/` as the default active packet for branch-backed, worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work.
- Keep top-level `docs/execution/*.md` only as the compatibility local mode for one narrow non-trivial slice when no active task packet exists.
- Use `test-report.md`, `review-report.md`, and `release-rollout-note.md` as tracked proof and closeout artifacts when they are needed.
- Use `backlog.md` strictly for deferred items.
- Treat `.botbrigade/` as optional local scratch only.
- Treat root `CURRENT_WORK.md` and root `BACKLOG.md` as compatibility pointers only, not active execution boards.
- Require ADRs under `docs/adr/` for architecture, dependency, control-surface, and migration decisions.

## Affected Surfaces

- `AGENTS.md`
- `README.md`
- `docs/execution/**`
- `docs/adr/**`
- `CURRENT_WORK.md`
- `BACKLOG.md`
- `.agents/skills/botbrigade/**`
- `scripts/workflow/**`
- `tests/test_workflow_integrity.py`
- `tests/test_workflow_enforcement.py`

## Tradeoffs

- Better:
  - fresh agents can resume from tracked files
  - worktree and handoff continuity improves
  - the shared task record is visible in code review
  - contradictory guidance becomes easier to detect and test
- Worse:
  - `T1` and `T2` work now has a little more tracked-document churn
  - the repo needs discipline to keep execution docs current
- Rejected alternatives:
  - keep `.botbrigade/` as the primary source of truth
  - keep `CURRENT_WORK.md` as the active board
  - maintain both tracked and ignored artifact lanes as equal first-class systems

## Rollout And Rollback

- Phase 1 establishes the tracked execution docs, templates, task-packet rules, workflow guidance, and integrity checks as the durable shared-memory model.
- Root `CURRENT_WORK.md` and root `BACKLOG.md` remain temporary compatibility pointers during migration.
- Roll back by reverting the workflow docs, templates, scripts, tests, and this ADR together if the contract proves confusing or unworkable.

## Compatibility And Migration

- The top-level `docs/execution/*.md` packet remains available as the lightweight local compatibility mode.
- Existing ignored `.botbrigade/` notes can still exist, but they no longer carry shared continuity promises.
- Installer behavior does not depend on `.botbrigade/` and does not need a Phase 1 migration path for scratch notes.

## Revisit Trigger

- Revisit this ADR if the repo needs multiple concurrent tracked execution packets per branch, if the top-level local packet should collapse into an index, or if later phases require generated rather than hand-maintained execution artifacts.
