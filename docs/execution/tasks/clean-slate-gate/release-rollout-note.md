# Release And Rollout Note

Use this file when workflow, install, migration, rollout, or maintainer-facing behavior changes.

## Change Summary

Verified:
- `T2` work now has to record whether the clean-slate challenge `passed` or was explicitly `waived`.
- The repo-first workflow docs, BotBrigade skills, packet templates, and `preflight` gate now tell the same clean-slate story.

## Migration Notes

Verified:
- Maintainers starting a new `T2` task should keep the clean-slate section in `plan.md` current before broad implementation starts.
- Existing `T2` packets created from the older template need the clean-slate section filled in before the new `preflight` check will pass.
- `T1` guidance is stronger too, but `preflight` enforcement stays focused on `T2` for now.

## Rollback And Stop Conditions

Verified:
- Rollback path: revert this slice.
- Rollback owner: repo maintainer.
- Stop condition: roll back if honest `T2` packets with clear clean-slate evidence start failing for the wrong reason.
- Signals: unexpected `WF-CHALLENGE` failures or test regressions.

## Fallback And Compatibility

Verified:
- No compatibility bridge is added back.
- Same-thread fallback still exists, but it must be recorded as a waiver instead of being treated like a clean-slate pass.

## Open Risks

Pending:
- Existing in-flight `T2` packets may need a small one-time update to their `plan.md` clean-slate section after pulling this change.
- This task itself still carries `WF-SINGLE-THREAD`, but that is a review-independence note for the implementation run, not a rollout blocker.
