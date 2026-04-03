# Release And Rollout Note

Use this file when workflow, install, migration, rollout, or maintainer-facing behavior changes.

## Change Summary

Verified:
- Phase 4 makes Workflow V2 more practical inside the Codex app by tightening the worktree protocol, adding a combined task bootstrap path, documenting detached-head branch discipline, and clarifying how handoff-safe packet memory differs from ignored scratch.

## Migration Notes

Verified:
- For new non-trivial worktree tasks, prefer `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate` once you know the task ID.
- If the task will stay on the worktree, use **Create branch here** and move onto `codex/<task-id>` before broad implementation.
- Keep canonical continuity in `docs/execution/tasks/<task-id>/`; `.botbrigade/` scratch still does not count as handoff-safe memory.
- Prefer `Automation-on-Worktree` when a background task may write files. Local-mode automation can touch files under active local edit.

## Rollout Steps

1. Trust the repo so `.codex/config.toml` loads.
2. Point Codex app local-environment setup at `./scripts/workflow/setup-worktree.sh`.
3. Add the recommended worktree bootstrap and validation actions in Codex app settings if they help your team.

## Rollback And Stop Conditions

Verified:
- Roll back by reverting the Phase 4 doc, script, ADR, and test changes together.
- Stop if `validate-worktree`, `preflight`, or the integrity suite start disagreeing with the written workflow story.

## Fallback And Compatibility

Verified:
- The repo still does not check in a generated local-environment config file because the current published Codex docs do not name a stable generated filename or schema.
- The top-level `docs/execution/*.md` packet remains valid for one narrow local non-trivial slice when no task packet is active.
- The global install bridge remains bridge-only and is unchanged by this slice.

## Open Risks

Pending:
- A future Codex release may publish a stable local-environment config filename or schema, which would make the current script-only guidance incomplete and worth revisiting.
