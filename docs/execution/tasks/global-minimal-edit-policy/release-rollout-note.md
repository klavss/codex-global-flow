# Release And Rollout Note

Use this file when workflow, install, migration, rollout, or maintainer-facing behavior changes.

## Change Summary

Verified:
- The managed global Codex prompt base now includes an explicit `## Editing Policy` that pushes toward in-place patch edits for small and moderate changes.
- The repo and packaged `implementation_worker` prompts now repeat the same preference so delegated write-lane work stays aligned.

## Migration Notes

Verified:
- No repo migration is required.
- The live managed home state should be refreshed through `python3 scripts/package_manager.py install --source /Users/klavss/codex-global-flow --profile full --yes`.
- Start a new Codex thread or restart Codex after reinstall so new sessions load the updated global prompt base.

## Rollout Steps

1. Keep `package/codex-home/AGENTS.md` as the source of truth for the managed global prompt base.
2. Refresh managed home state with the package-manager install command whenever this portable global prompt changes.
3. Use the targeted tests to confirm the portable source, installer path, and worker prompts stay aligned.

## Rollback And Stop Conditions

Verified:
- Rollback path: revert the prompt-surface edits, test updates, ADR, and packet artifacts together, then rerun the managed install from the reverted repo source if the live home state also needs rollback.
- Rollback owner: workflow owner
- Stop condition: hold completion if the live managed `~/.codex/AGENTS.md` does not include `## Editing Policy`, or if the worker prompts and tests drift apart.
- Required signals: `preflight.sh`, targeted unittest output, install output, and the live AGENTS contents

## Fallback And Compatibility

Verified:
- Root `AGENTS.md` remains the repo-policy layer and was intentionally not changed.
- Hooks and config surfaces remain unchanged in this prompt-only rollout.
- The rollout keeps using the existing package-manager install path instead of introducing a new migration mechanism.

## Open Risks

Pending:
- The new policy is still a prompt-level nudge, not a hard enforcement boundary.
- Fresh sessions should pick up the updated global base, but long-lived already-running threads will still reflect the instructions they loaded earlier.
