# Research Note

## Trigger And Question

- Trigger: `Codex capability or tooling behavior`
- Question: Should this rollout use prompt changes only, or should it also add hook or config enforcement for minimal in-place edits?

## Sources Checked

| Source | Type | Date checked | Notes |
| --- | --- | --- | --- |
| `https://developers.openai.com/codex/config-reference/#configtoml` | official | `2026-04-05` | Confirms user-level config lives in `~/.codex/config.toml`, repo config lives in `.codex/config.toml`, and `AGENTS.md` remains a primary instruction surface. |
| `https://developers.openai.com/codex/learn/best-practices/#configure-codex-for-consistency` | official | `2026-04-05` | Confirms durable behavior should usually be expressed through configuration and persistent instruction layers. |
| `https://developers.openai.com/codex/hooks` | official | `2026-04-05` | Confirms hooks are experimental and `PreToolUse` / `PostToolUse` currently intercept only `Bash`. |
| `https://developers.openai.com/api/docs/guides/tools-apply-patch/#when-to-use` | official | `2026-04-05` | Confirms patch-style editing is the intended mechanism for precise code changes. |
| `package/install-spec.json` and `scripts/package_manager.py` | local | `2026-04-05` | Confirm the managed home install sources `~/.codex/AGENTS.md` from `package/codex-home/AGENTS.md`. |

## Findings

- Prompt-only is the right rollout for this slice.
- Official docs say hooks are still experimental.
- Official hook docs also say current `PreToolUse` and `PostToolUse` match only `Bash`, so they cannot reliably enforce patch-edit behavior directly.
- The portable global AGENTS surface is the correct durable instruction layer for managed `~/.codex` behavior.
- The live `~/.codex/AGENTS.md` should be refreshed through the installer-managed package source, not by hand-editing the symlink target ad hoc.

## Plan Impact

- Keep the rollout limited to:
  - `package/codex-home/AGENTS.md`
  - the two implementation-worker prompt files
  - focused test updates
  - reinstall through `scripts/package_manager.py install`
- Do not add hook or config changes in this slice.

## ADR Impact

- The findings support a small control-surface ADR that records:
  - why the minimal-edit policy belongs in the portable global prompt surface
  - why hooks and config stay out of scope for now
