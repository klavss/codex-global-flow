# Release And Rollout Note

## Change Summary

Verified:
- The repo was reset to one repo-first workflow path.
- Human-facing docs now collapse to `README.md`, `AGENTS.md`, `docs/workflow.md`, and `docs/task-packets.md`.
- The only non-trivial execution-memory model is `docs/execution/tasks/<task-id>/`.
- The repo bootstrap surface is now `python3 scripts/workflow/repo_kit.py init|doctor`.
- The surviving helper set is `planner`, `clean_slate_reviewer`, `architecture_reviewer`, `code_reviewer`, `qa_reviewer`, `docs_researcher`, and `context_keeper`.
- The surviving quality gates are centered on `setup-worktree.sh`, `validate-worktree.sh`, `preflight.sh`, `ship-check.sh`, `run-repo-tests.sh`, and `workflow_guard.py`.

## Migration Notes

Verified:
- Trust the repo and use `.codex/config.toml` as the trusted-clone surface.
- Start non-trivial work with `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate`.
- Bootstrap another repo with `python3 scripts/workflow/repo_kit.py init --repo /path/to/repo --source "$(pwd)"`.
- Refresh an already-bootstrapped repo with `python3 scripts/workflow/repo_kit.py init --overwrite --repo /path/to/repo --source "$(pwd)"`.
- There is no managed user-global install path in this version.

## Rollback And Stop Conditions

Verified:
- Rollback owner: workflow owner
- Rollback path: revert the cleanup branch or commit if the simplified workflow loses critical planning, bootstrap, or proof behavior
- Stop condition: stop if the final ship gate fails, the temp-repo bootstrap path breaks, or the canonical docs stop matching the scripts

## Fallback And Compatibility

Verified:
- No fallback packet path remains.
- No global compatibility bridge remains.
- Older repos that still contain removed surfaces should be refreshed intentionally rather than relying on shims.

## Open Risks

Pending:
- `WF-SINGLE-THREAD` remains as a known review-confidence waiver for this cleanup run.
