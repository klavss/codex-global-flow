# Release And Rollout Note

## Change Summary

Verified:
- This slice finishes the main Workflow V2 install-and-compatibility follow-up without reopening workflow-core design.
- Fresh full installs now wire the canonical Workflow V2 helper names instead of the legacy bridge-only helper set.
- Reinstall over an older full install now migrates obsolete managed helper files and config tables safely.
- ADR-0008 records the install-bridge helper-topology and manifest-migration decision.

## Migration Notes

Verified:
- The trusted repo path is still the preferred path for this repo.
- The full global install path remains optional, but it is now coherent again for GitHub clone-and-install usage.
- Re-running `./scripts/install.sh --source "$(pwd)"` from a newer checkout is the supported way to migrate older full installs to the canonical helper set.
- User-owned backups at retired legacy helper paths are restored instead of being silently deleted when they exist.

## Rollout Steps

1. Trust the repo so `.codex/config.toml` and the repo-scoped helper set can load when working inside this repo.
2. If you want the global compatibility bridge, clone or download the repo and run `./scripts/install.sh --source "$(pwd)"`.
3. If you already have an older full install, rerun that same installer command from the newer checkout to migrate it.
4. Use the workflow scripts and package tests to validate the bridge after future install-surface changes.

## Rollback And Stop Conditions

Verified:
- Roll back this slice by reverting the install spec, packaged workflow fragment, package-manager migration logic, ADR-0008, and the related docs and tests together if they expose unsafe reinstall or uninstall behavior.
- Hold merge or completion if package tests, workflow scripts, or the repo suite stop agreeing about install, reinstall, or uninstall safety.

## Fallback And Compatibility

Verified:
- Repo-scoped `.codex` and tracked execution docs remain the source of truth.
- `package/codex-home/*` remains the global compatibility bridge, but it now uses the canonical Workflow V2 helper topology.
- BotBrigade-only install behavior is unchanged in this slice.
- No live scheduled automation was added in this slice.

## Open Risks

Pending:
- The recurring-audit path is proven locally and documented well, but it still needs live dogfooding before it becomes a stronger default recommendation.
