# Release And Rollout Note

Use this file when workflow, install, migration, rollout, or maintainer-facing behavior changes.

## Change Summary

Verified:
- Phase 6 now closes the Workflow V2 learning loop more cleanly: recurring-audit recipes include manual setup guidance, research-note docs say the note is optional and should stay short, dogfooding includes a manual audit result plus rerun commands, and ship-ready review reports must state whether steward follow-up is required.

## Migration Notes

Verified:
- No user migration is required.
- Maintainers scheduling recurring audits should now copy the suggested automation name, cadence, and mode from `docs/automation-recipes.md` instead of inferring those fields.
- Maintainers checking repo-scoped config should default to `/status`; `/debug-config` is still useful when available, but it is now described more carefully as surface-dependent.

## Rollout Steps

1. Use `docs/automation-recipes.md` for the first manual recurring-audit setup in the Codex app.
2. Keep recurring audits read-only until the workflow has been proven manually in this repo.
3. Run the workflow enforcement and integrity suites whenever the research, retro, or automation contract changes again.

## Rollback And Stop Conditions

Verified:
- Rollback path: revert the Phase 6 doc, guard, and test changes together.
- Rollback owner: workflow owner
- Stop condition: hold rollout if the docs, guard, and tests disagree about research-note usage, retro capture, or recurring-audit setup.
- Required signals: `preflight.sh`, `audit-workflow.sh`, `ship-check.sh`, `tests.test_workflow_enforcement`, and `tests.test_workflow_integrity`

## Fallback And Compatibility

Verified:
- The workflow still works without any live scheduled automations; the recurring-audit pack remains manual-first and opt-in.
- The top-level `docs/execution/*.md` packet remains the compatibility local mode while task packets stay the stronger shape for branch-backed non-trivial work.
- Repo scripts remain the authoritative fallback even when hooks or future automations are enabled.

## Open Risks

Pending:
- The repo still lacks a tracked live scheduled automation run, so the current rollout proof is one manual audit plus the workflow suites.
- Research-trigger explicitness is still more thoroughly documented than guard-enforced.
