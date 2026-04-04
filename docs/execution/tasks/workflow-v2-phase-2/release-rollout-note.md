# Release And Rollout Note

## Change Summary

Verified:
- Workflow V2 Phase 2 now scales expectations by `T0 / T1 / T2`, adds explicit architecture and workflow-steward roles, hardens the gate model, strengthens ADR discipline, and makes `T2` rollback or observability planning first-class.

## Migration Notes

Verified:
- Maintainers should treat `Quick / Standard / High-Risk` as migration-only language. The live contract is `T0 / T1 / T2`.
- Future `T1` and `T2` packets should fill the new milestone-continuation, architecture-trigger, acceptance-trace, and changed-surface or test-level sections instead of deleting or skipping them.
- `workflow_steward` is a post-task continuous-improvement lane, not a second in-flight owner.

## Rollout Steps

1. Land the Phase 2 docs, templates, guard, and test updates together.
2. Use the updated templates and workflow checks on the next non-trivial repo task.
3. Watch for any repeated friction around `T0` heaviness, architecture-trigger overuse, or packet-noise that would justify a follow-up ADR or steward review.

## Rollback And Stop Conditions

Verified:
- Rollback owner: the current workflow owner until merge.
- Rollback action: revert the Phase 2 workflow-contract patch across docs, templates, guard logic, tests, and ADR-0002 together.
- Stop condition: hold rollout if the stricter contract creates contradictory rules across docs and checks, or if routine `T0` work starts needing non-trivial packet ceremony.
- Required signals: `preflight`, `commit-check`, `ship-check`, `tests.test_workflow_enforcement`, and `tests.test_workflow_integrity`.

## Fallback And Compatibility

Verified:
- The repo still keeps the top-level local packet and the install bridge, but they are compatibility paths under the stricter Workflow V2 contract rather than separate workflow models.
- Hooks remain a helpful guardrail, not the only enforcement path. Repo scripts stay the deterministic fallback.

## Open Risks

Pending:
- The stricter Phase 2 contract adds more packet detail for `T1` and `T2`, so future dogfooding should watch for signal-to-noise drift and over-documentation in low-risk work.
