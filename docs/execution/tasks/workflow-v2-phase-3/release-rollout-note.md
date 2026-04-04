# Release And Rollout Note

Use this file when workflow, install, migration, rollout, or maintainer-facing behavior changes.

## Change Summary

Verified:
- Repo `.codex/config.toml` is now documented as the canonical trusted-clone Codex surface for this repository and includes schema guidance plus a larger project-doc byte budget.
- Repo `.codex/agents/*.toml` now describe narrower helper roles with clearer non-overlap and read-only boundaries.
- `AGENTS.md`, `.codex/README.md`, `docs/codex-app-workflow.md`, and `README.md` now split policy, app wiring, stage mapping, and migration notes more clearly.
- `package/codex-home/README.md` now explains the global install bridge as a bridge-only surface, and `package/codex-home/config.workflow.toml` now says explicitly that it is installer-owned rather than the authoring source of truth.
- `scripts/workflow/workflow_guard.py` now treats the current bridge files as the relevant behavior-sensitive package surfaces.

## Migration Notes

Verified:
- For this repo itself, trust the repo and use `.codex/config.toml` plus `.codex/agents/*.toml` first.
- Use `docs/codex-app-workflow.md` for detailed stage mapping and migration notes instead of expecting `AGENTS.md` to duplicate that whole story.
- Keep authoring BotBrigade skills under `.agents/skills/*`.
- If you still use the full global install path, treat `package/codex-home/config.workflow.toml` as an installer fragment only.
- Reinstalling over an older full install still migrates managed bridge state from legacy helper names to the canonical Workflow V2 helper names.

## Rollout Steps

1. Trust the repo and confirm the repo-scoped Codex config with `/status` or `/debug-config`.
2. Use `docs/codex-app-workflow.md` for stage-to-agent mapping and helper-role boundaries.
3. If you maintain the full global install path, update bridge behavior only through the repo-first surfaces plus the bridge README and install metadata, not by inventing a second workflow source of truth.

## Rollback And Stop Conditions

Verified:
- Roll back by reverting the repo-scoped Codex config, helper-role prompts, docs, bridge notes, workflow guard, and integrity tests together.
- Hold completion if repo policy, repo `.codex`, bridge notes, and tests stop agreeing about which surfaces are canonical versus bridge-only.

## Fallback And Compatibility

Verified:
- The full global install path still works as a compatibility bridge.
- The bridge remains manifest-managed through `package/install-spec.json`.
- The bridge fragment remains `package/codex-home/config.workflow.toml`.
- Legacy helper names remain deprecated rather than supported as current authoring names.

## Open Risks

Pending:
- The bridge is still intentionally temporary, so future install-surface cleanup may still be worth a later slice once more dogfooding data exists.
