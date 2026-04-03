# ADR-0001: Canonical Execution Artifacts

## Status

- Accepted

## Context

- The repo had a split task-memory model.
- Root guidance pointed people toward `CURRENT_WORK.md` and `BACKLOG.md`.
- BotBrigade guidance pointed people toward ignored `.botbrigade/` files.
- That made handoff, interruption recovery, worktree use, and multi-agent continuity too fragile because the shared story could live in ignored local files.

## Decision

- Use tracked files under `docs/execution/` as the canonical shared task memory.
- Require `docs/execution/working-memory.md` and `docs/execution/plan.md` for `T1` and `T2` work.
- Use `docs/execution/test-report.md`, `docs/execution/review-report.md`, and `docs/execution/release-rollout-note.md` as tracked proof and closeout artifacts when they are needed.
- Use `docs/execution/backlog.md` as the canonical deferred backlog.
- Treat `.botbrigade/` as local scratch only.
- Require ADRs under `docs/adr/` for architecture, dependency, control-surface, and migration decisions.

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

## Rollout

- Phase 1 introduces the tracked execution docs, templates, and guidance updates.
- Root `BACKLOG.md` remains as a temporary compatibility pointer.
- Installer behavior stays unchanged in Phase 1.

## Revisit Trigger

- Revisit this ADR if the repo needs multiple concurrent tracked execution packets per branch, or if later phases require generated rather than hand-maintained execution artifacts.
