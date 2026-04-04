# Research Note

Use this note only when a research trigger fires and the findings could change the plan, proof, ADR, rollout, or operator guidance.

If the research only confirms the current plan, summarize that confirmation in `plan.md` instead of creating extra noise here.

## Trigger And Question

- Task ID: `workflow-v2-phase-6`
- Trigger category: Codex capability or tooling behavior plus workflow-contract drift audit
- Question: which current official Codex facts should shape the repo's manual automation setup guidance, research-note wording, and workflow-retro escalation rules
- Why this matters: Phase 6 is about keeping the workflow current. If the automation or customization guidance is stale, the repo will teach the wrong maintenance path.

## Sources Checked

| Source | Type | Checked on | Notes |
| --- | --- | --- | --- |
| `https://developers.openai.com/codex/learn/best-practices/#use-automations-for-repeated-work` | official | `2026-04-04` | Confirms that automations choose the project, prompt, cadence, and execution environment, and that stable methods should be turned into automations only after manual proof. |
| `https://developers.openai.com/codex/app/features/#worktree-support` | official | `2026-04-04` | Confirms that Git-repo automations run in dedicated background worktrees. |
| `https://developers.openai.com/codex/app/worktrees/#getting-started` | official | `2026-04-04` | Confirms current worktree behavior such as detached HEAD and explicit branch selection. |
| `https://developers.openai.com/codex/config-reference/#configtoml` | official | `2026-04-04` | Confirms that repo-scoped `.codex/config.toml` files load only in trusted projects. |
| `https://developers.openai.com/codex/concepts/customization/#when-to-update-agentsmd` | official | `2026-04-04` | Confirms that repeated mistakes and recurring feedback should be codified, and that automations can be used for recurring drift checks. |
| local repo docs under `AGENTS.md`, `docs/`, and `tests/` | local | `2026-04-04` | Show that most of the Phase 6 contract already exists, but the manual setup and anti-noise path can still be clearer. |

## Findings

Verified:
- The current official automation guidance matches the repo's manual-first rule: stabilize the method first, then schedule it.
- The Codex app automation model is still based on choosing the project, prompt, cadence, and execution environment, so Phase 6 docs should tell maintainers how to fill those fields instead of only giving prompt text.
- Current official docs still support the repo's worktree guidance for automation-backed Git tasks and trusted-repo `.codex/config.toml` guidance.
- Current AGENTS guidance explicitly supports codifying repeated mistakes and recurring review feedback, which strengthens the repo's workflow-retro rule to update AGENTS, templates, hooks, or rules only when a pattern repeats.

Inferred:
- The repo should avoid promising any checked-in live automation state or undocumented generated local-environment filenames.
- The most useful Phase 6 improvement is sharper operator guidance and proof, not a new workflow structure.

## Plan Impact

- Plan change required: yes
- Sections to refresh in `plan.md`: accepted execution brief, research trigger status, affected surfaces, validation strategy, and docs or rollout impact
- Validation or proof impact: add or tighten integrity assertions for manual automation setup guidance, retro escalation wording, and dogfooding coverage

## ADR Impact

- ADR required or updated: no
- Path: `docs/adr/ADR-0006-research-retro-and-automation-audits.md`
- Decision changed: no; the research confirms the current Phase 6 direction rather than changing it

## Open Questions

Pending:
- none
