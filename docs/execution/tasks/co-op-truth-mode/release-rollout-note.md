# Release And Rollout Note

Use this file when workflow, install, migration, rollout, or maintainer-facing behavior changes.

## Change Summary

Verified:
- The repo kit now supports an optional `co-op` collaboration profile that treats the configured remote trunk as code truth for shared repos while keeping `solo` as the default.

## Migration Notes

Verified:
- Fresh repos still bootstrap with `python3 scripts/workflow/repo_kit.py init`.
- Shared repos can opt in with `python3 scripts/workflow/repo_kit.py init --collaboration co-op`.
- Existing repos can switch by editing `.codex/workflow.toml` or rerunning `repo_kit.py init` with explicit co-op flags.

## Rollback And Stop Conditions

Verified:
- Rollback owner: repo maintainer.
- Rollback path: revert the workflow-contract change and restore the previous lean-only behavior.
- Stop condition: pause rollout if solo repos start failing normal bootstrap or if co-op repos lose their repo-local workflow settings during refresh.

## Fallback And Compatibility

Verified:
- `solo` remains the compatibility path for single-operator repos.
- Temporary non-trunk deploys are still allowed only as explicit exceptions recorded by the operator.

## Open Risks

Pending:
- Portable deploy truth still depends on explicit branch and SHA inputs until a stable provider-specific integration is added.
