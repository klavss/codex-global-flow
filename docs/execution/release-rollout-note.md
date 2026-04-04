# Release And Rollout Note

## Change Summary

Verified:
- Phase 1 now treats tracked execution docs under `docs/execution/` and ADRs under `docs/adr/` as the only canonical shared workflow memory.
- Root `CURRENT_WORK.md` and root `BACKLOG.md` now act as compatibility pointers instead of active execution boards.
- `.botbrigade/` remains available only as optional local scratch, and `setup-worktree.sh` no longer creates it automatically.
- Branch-backed and other new non-trivial work now treat `docs/execution/tasks/<task-id>/` as the canonical active packet, while top-level `docs/execution/*.md` remains only as a compatibility fallback.
- Templates, ADR shape, guard checks, and integrity tests were tightened so the contract is operational instead of only descriptive.

## Migration Notes

Verified:
- Move any active task checklists, drift notes, or handoff state out of root `CURRENT_WORK.md` and into the active tracked packet.
- Keep using root `BACKLOG.md` only as a pointer to `docs/execution/backlog.md`.
- If you want private scratch notes, create `.botbrigade/` yourself; the workflow no longer bootstraps it or treats it as part of shared continuity.
- On `codex/<task-id>` branches and other branch-backed non-trivial work, create or refresh `docs/execution/tasks/<task-id>/` before broad implementation starts.
- No install-data migration is required for `.botbrigade/` because it is scratch-only and non-canonical.

## Rollout Steps

1. Trust the repo so the repo-scoped `.codex` surfaces can load.
2. For non-trivial branch-backed work, initialize or refresh `docs/execution/tasks/<task-id>/`, then run `./scripts/workflow/validate-worktree.sh --task-id <task-id>` and `./scripts/workflow/preflight.sh --task-id <task-id>`.
3. Use root `CURRENT_WORK.md` and root `BACKLOG.md` only as migration pointers, not as live task boards.
4. Keep `.botbrigade/` optional and local; copy anything durable into the tracked packet immediately.

## Rollback And Stop Conditions

Verified:
- Roll back this slice by reverting the workflow docs, templates, scripts, tests, and ADR-0001 together if the new contract proves confusing or blocks normal non-trivial work without adding confidence.
- Hold completion if the docs, scripts, and tests stop agreeing on what the active packet is or which surfaces are canonical versus scratch.

## Fallback And Compatibility

Verified:
- The top-level `docs/execution/*.md` packet still exists only as a compatibility fallback on non-task branches.
- Root `CURRENT_WORK.md` and root `BACKLOG.md` remain as migration shims for readers who still look there first.
- `.botbrigade/` remains available for optional private notes, but it no longer carries any shared continuity promises.
- Package-manager install behavior stays intact; later install-boundary work can change managed global sources without changing this packet rule.

## Open Risks

Pending:
- The top-level compatibility fallback is intentionally preserved for safety, so it still needs ongoing doc and test discipline to avoid drifting relative to task packets.
