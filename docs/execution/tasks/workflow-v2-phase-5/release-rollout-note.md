# Release And Rollout Note

Use this file when workflow, install, migration, rollout, or maintainer-facing behavior changes.

## Change Summary

Verified:
- Phase 5 now hardens Workflow V2 enforcement instead of leaving it as draft behavior.
- Hook denials now point maintainers at the matching fallback command and the first blocking artifact to refresh.
- `T1` ship checks now warn on missing release hygiene for maintainer-facing workflow changes, while `T2` still blocks on the same class of gap.

## Migration Notes

Verified:
- Maintainers should keep treating the fallback scripts as the authoritative control path even when hooks are enabled.
- If a hook denies `git commit`, `git push`, `git merge`, or `gh pr create`, run the fallback command it names, fix the blocking artifact, and rerun the command.
- `T1` maintainer-facing workflow changes may now surface a release-hygiene warning at ship if `release-rollout-note.md` is still missing.

## Rollout Steps

1. Refresh the active packet and pass `./scripts/workflow/preflight.sh`.
2. Use `./scripts/workflow/audit-workflow.sh`, `./scripts/workflow/commit-check.sh`, and `./scripts/workflow/ship-check.sh` as the deterministic fallback path.
3. Watch for confusion around hook denials versus fallback commands and update docs if maintainers still miss the intended next step.

## Rollback And Stop Conditions

Verified:
- Rollback owner: workflow owner
- Rollback path: revert the Phase 5 guard, hook, doc, ADR, and test updates together
- Stop condition: hold rollout if hook messages, fallback scripts, and workflow docs stop agreeing about what is advisory versus blocking

## Fallback And Compatibility

Verified:
- Hooks remain optional and environment-dependent.
- The fallback scripts remain authoritative when hooks are missing, disabled, or only partially supported.
- Matching home hooks may still run alongside repo hooks, so local output can vary even though the repo-owned fallback commands stay stable.

## Open Risks

Pending:
- The repo still lacks a live Codex-app harness for full end-to-end hook execution, so the hook path is proven through direct script invocation rather than an in-app smoke test.
