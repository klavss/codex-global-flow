# Research Note

Use this note only when a research trigger fires and the findings could change the plan, proof, ADR, rollout, or operator guidance.

## Trigger And Question

- Task ID: `workflow-v2-phase-5`
- Trigger category: Codex capability or tooling behavior
- Question: what current Codex hook and repo-config facts should the Phase 5 enforcement design rely on, and what should stay in the fallback-script path because hook behavior is still limited or environment-dependent?
- Why this matters: the user explicitly asked for progressive enforcement that is practical without becoming fragile or platform-hostile

## Sources Checked

| Source | Type | Checked on | Notes |
| --- | --- | --- | --- |
| `https://developers.openai.com/codex/config-reference/#configtoml` | official | `2026-04-04` | confirmed trusted project-scoped `.codex/config.toml` support and canonical `[features]` keys |
| `https://developers.openai.com/codex/hooks` | official | `2026-04-04` | confirmed hooks remain experimental and still have environment-specific limits summarized in repo docs |
| local repo `.codex/config.toml` and `.codex/hooks.json` | local | `2026-04-04` | confirmed the repo already uses a repo-first hook path plus fallback scripts |

## Findings

Verified:
- Trusted repos can use project-scoped `.codex/config.toml`.
- The repo's `[features]` table is the right place for enabling hook-related behavior.
- Current Codex docs still support the repo's progressive-enforcement assumption that hooks are helpful but should not be the only workflow contract.

Inferred:
- The existing design direction is still sound, so this slice should harden rule behavior, docs, and tests rather than replace the hook-plus-fallback split.

## Plan Impact

- Plan change required: yes
- Sections to refresh in `plan.md`: research triggers, accepted execution brief, affected surfaces, and resume guide
- Validation or proof impact: include hook-aware behavior checks in docs review and keep fallback-command proof as the authoritative evidence path

## ADR Impact

- ADR required or updated: yes
- Path: `docs/adr/ADR-0005-progressive-enforcement-hooks-and-fallbacks.md`
- Decision changed: no design reversal; ADR-0005 was tightened to record the stronger hook fix-forward rule and the `T1` versus `T2` release-hygiene split

## Open Questions

Pending:
- none
