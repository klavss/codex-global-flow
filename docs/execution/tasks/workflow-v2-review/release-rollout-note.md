# Release And Rollout Note

## Change Summary

Verified:
- Fresh repos bootstrapped with `python3 scripts/package_manager.py init` can now run `./scripts/workflow/setup-worktree.sh` without needing this source repo's `tests/test_workflow_integrity.py`.
- `./scripts/workflow/run-repo-tests.sh` remains available, but now reports a clean skip when the repo has no `tests/` unittest surface yet.
- `docs/worktree-protocol.md`, `docs/codex-app-workflow.md`, and `setup-worktree.sh` next-step text now teach that repo-test helper honestly as optional for fresh repos.

## Migration Notes

Verified:
- No repo-kit packaging migration is required for this fix.
- Do not copy workflow-test files into target repos just to satisfy `setup-worktree.sh`; that requirement is gone.
- Fresh repos can keep using the same next-step flow:
  - `./scripts/workflow/setup-worktree.sh`
  - `./scripts/workflow/init-task-packet.sh --task-id <task-id> ...`
  - `./scripts/workflow/validate-worktree.sh --task-id <task-id>`
  - `python3 scripts/package_manager.py doctor`
- If the repo has a `tests/` unittest suite, `./scripts/workflow/run-repo-tests.sh` runs it.
- If the repo does not have that surface yet, `./scripts/workflow/run-repo-tests.sh` now skips cleanly instead of failing.

## Rollout Steps

1. Use `python3 scripts/package_manager.py init --repo /path/to/repo --source /path/to/codex-global-flow` to bootstrap the repo workflow kit.
2. Run `./scripts/workflow/setup-worktree.sh`.
3. Create the task packet with `./scripts/workflow/init-task-packet.sh --task-id <task-id> ...`.
4. Run `./scripts/workflow/validate-worktree.sh --task-id <task-id>`.
5. Run `python3 scripts/package_manager.py doctor`.
6. Use `./scripts/workflow/run-repo-tests.sh` only as the repo-test helper for repos that use the documented `tests/test_*.py` unittest surface.

## Rollback And Stop Conditions

Verified:
- Roll back by reverting the bootstrap helper, repo-test helper, matching docs, tests, and packet updates together.
- Hold or roll back if a fresh repo created by `package_manager.py init` can no longer complete the documented setup path, or if the docs drift back to treating repo tests as mandatory bootstrap content.
- Watch the fresh temp-repo bootstrap repro, the five workflow gate scripts, and full unittest discovery as the main signals.

## Fallback And Compatibility

Verified:
- Task packets remain canonical for new `T1` and `T2` work.
- The repo-kit lifecycle remains separate from task-packet init.
- The full install bridge and BotBrigade-only install are unchanged by this fix.
- This slice does not broaden repo-kit packaging or reopen the workflow design.

## Open Risks

Pending:
- No new open risk was introduced by this blocker fix.
- The unrelated deferred `upgrade` pruning question remains in backlog and is unchanged.
