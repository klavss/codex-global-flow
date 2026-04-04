# Research Note

Use this note only when a research trigger fires and the findings could change the plan, proof, ADR, rollout, or operator guidance.

If the research only confirms the current plan, summarize that confirmation in `plan.md` instead of creating extra noise here.

## Trigger And Question

- Task ID: `workflow-v2-phase-3`
- Trigger category: Codex capability or tooling behavior
- Question: Which repo-scoped Codex surfaces are still current according to official OpenAI docs, and which repo claims need tightening so the Phase 3 guidance stays honest?
- Why this matters: the slice is about Codex app behavior itself, so stale assumptions about trusted repo config, custom agents, hooks, or slash commands would undermine the workflow contract.

## Sources Checked

| Source | Type | Checked on | Notes |
| --- | --- | --- | --- |
| `https://developers.openai.com/codex/config-reference/#configtoml` | official | `2026-04-04` | Confirms trusted repo `.codex/config.toml`, `agents.<name>.config_file`, descriptions, nickname candidates, `plan_mode_reasoning_effort`, `review_model`, `features.multi_agent`, and `features.codex_hooks`. |
| `https://developers.openai.com/codex/cli/slash-commands/#built-in-slash-commands` | official | `2026-04-04` | Confirms `/status`, `/debug-config`, `/plan`, `/agent`, `/review`, `/diff`, `/compact`, and `/resume` are current built-in commands. |
| `https://developers.openai.com/codex/guides/agents-md/#layer-project-instructions` | official | `2026-04-04` | Confirms repo `AGENTS.md` remains the right project-policy layer. |
| `https://developers.openai.com/codex/learn/best-practices/#configure-codex-for-consistency` | official | `2026-04-04` | Confirms the recommended split between `~/.codex/config.toml` personal defaults and repo `.codex/config.toml` behavior. |
| Local repo surfaces under `.codex/`, `docs/`, `package/`, and `tests/` | local | `2026-04-04` | Show that most Phase 3 artifacts already exist, but still need a coherence pass. |

## Findings

Verified:
- Repo `.codex/config.toml` is the right canonical app surface for trusted clones.
- Codex still supports role definitions via `agents.<name>.config_file`, `description`, and `nickname_candidates`.
- `features.codex_hooks` is still the config flag for `hooks.json`.
- The repo should keep `AGENTS.md` as the project-policy layer and use `.codex/config.toml` for durable app wiring.
- The repo's existing slash-command guidance is directionally correct.

Inferred:
- The highest-value Phase 3 work is not adding more surfaces. It is clarifying ownership between the ones that already exist.

## Plan Impact

- Plan change required: yes
- Sections to refresh in `plan.md`: success criteria, Codex app routing, validation strategy, and affected surfaces
- Validation or proof impact: targeted integrity and package-manager tests should check real repo-first and bridge surfaces, not stale package-only assumptions

## ADR Impact

- ADR required or updated: likely update
- Path: `docs/adr/ADR-0003-repo-scoped-codex-config-and-agent-topology.md`
- Decision changed: not yet, but the bridge boundary and ownership wording may need a small refinement

## Open Questions

Pending:
- Whether the package bridge needs only documentation and parity fixes, or whether it still hides a legacy-rollback edge that deserves separate follow-up later.
