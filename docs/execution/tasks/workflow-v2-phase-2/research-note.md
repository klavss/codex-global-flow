# Research Note

## Trigger And Question

- Task ID: `workflow-v2-phase-2`
- Trigger category: `major architecture decision`, `UX, DX, or operator-surface choice`, and `unknown or evolving domain`
- Question: which current official Codex behaviors around hooks, local environments, AGENTS discovery, and subagent use should the repo describe as part of the Phase 2 workflow contract
- Why this matters: the repo’s workflow docs make time-sensitive claims about how Codex helper lanes, repo-scoped config, and hooks behave, so stale wording would weaken the workflow contract itself

## Sources Checked

| Source | Type | Checked on | Notes |
| --- | --- | --- | --- |
| `https://developers.openai.com/codex/hooks/` | official | `2026-04-04` | Hooks are still marked experimental, Windows support is temporarily disabled, hooks load from both repo and home config layers, multiple matching hooks all run, and current command-hook matcher support is Bash-only. |
| `https://developers.openai.com/codex/app/local-environments/` | official | `2026-04-04` | Setup scripts run automatically when Codex creates a new worktree and local-environment config lives under `.codex/`. |
| `https://developers.openai.com/codex/concepts/customization/` | official | `2026-04-04` | AGENTS guidance is layered, repo-specific guidance should stay focused, and Codex customization is built from AGENTS, skills, MCP, and subagents together. |
| `https://developers.openai.com/codex/learn/best-practices/` | official | `2026-04-04` | Official guidance reinforces plan-first behavior for difficult tasks and explicit test or review loops for reliability. |
| helper outputs from clean-slate, architecture, QA, and docs reviewers | local | `2026-04-04` | The repo already has the right shape; the main needed changes are sharper wording and more operational template or gate rules. |

## Findings

Verified:
- Codex subagents are explicit workflow tools, not an automatic background behavior. The repo should describe helper lanes as deliberate read-only subagent use when available.
- Hooks are supported but still limited. The repo should keep them as a helpful guardrail and not imply that they are a complete enforcement boundary.
- The current hooks docs support repo-local and home-level `hooks.json` loading, and multiple matching hooks all run.
- The current local-environments docs support repo-scoped setup scripts and shared project actions inside `.codex/`.
- The best-practices docs support explicit planning, testing, and review loops, which matches the Phase 2 goal of stronger milestone proof.

Inferred:
- The repo does not need a new workflow architecture because the big Workflow V2 shape is already correct; the highest-value change is making the existing model more explicit, traceable, and harder to bypass accidentally.

## Plan Impact

- Plan change required: yes
- Sections to refresh in `plan.md`: accepted execution brief, success criteria, research trigger status, affected surfaces, and validation strategy
- Validation or proof impact: the workflow docs should be updated with current-source wording around hooks and subagents, and the test suite should check the strengthened template or gate contract where it materially affects enforcement

## ADR Impact

- ADR required or updated: yes
- Path: `docs/adr/ADR-0002-tiered-workflow-gates-and-governance.md`
- Decision changed: the core decision does not change, but the ADR should pick up the sharper Phase 2 discipline and current-source wording around explicit subagent use and hook maturity

## Open Questions

Pending:
- No blocking external-doc question remains. The remaining work is to decide how much of the stricter Phase 2 contract should be advisory prose versus workflow-guard enforcement.
