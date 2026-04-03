# Research Note

## Trigger And Question

- Task ID: `workflow-v2-self-improvement`
- Trigger category: Codex app automation, local-environment, and instruction-drift guidance
- Question: What should Workflow V2 do for recurring audits and self-improvement without over-promising unsupported Codex features?
- Why this matters: Phase 6 adds recurring audit guidance, so the repo needs to stay aligned with current Codex app behavior instead of inventing a workflow that only works on paper.

## Sources Checked

| Source | Type | Checked on | Notes |
| --- | --- | --- | --- |
| `https://developers.openai.com/codex/app/automations/` | official | `2026-04-03` | Automations can run in the local project or a dedicated worktree. |
| `https://developers.openai.com/codex/learn/best-practices/#use-automations-for-repeated-work` | official | `2026-04-03` | Stable workflows should be tested manually before scheduling; skills define method and automations define schedule. |
| `https://developers.openai.com/codex/concepts/customization/#when-to-update-agentsmd` | official | `2026-04-03` | Repeated mistakes and recurring PR feedback are good signals to update `AGENTS.md` and drift checks. |
| `https://developers.openai.com/codex/app/local-environments/` | official | `2026-04-03` | Local environments can run setup scripts and common actions, but the published docs still do not expose the generated config filename. |

## Findings

Verified:
- Workflow V2 should keep recurring audits opt-in and documented, not checked in as live scheduled automations.
- The repo should recommend manual-first dogfooding before an audit is scheduled.
- Recurring audits are a good fit for Codex automations because they are repeatable reflection and maintenance work.
- Local mode is the simplest default for read-only audits; worktree mode is the safer default for any recurring task that may write files.
- The repo should continue shipping setup scripts and action commands instead of inventing an undocumented local-environment config file.

Inferred:
- The cleanest Phase 6 deliverable is a prompt pack plus routing guidance, not checked-in automation state.

## Plan Impact

- Plan change required: yes
- Sections to refresh in `plan.md`: research triggers, recurring audits, dogfooding, and workflow-retro follow-up
- Validation or proof impact: add integrity checks for the new docs and add dogfooding-oriented workflow guard tests for `T0` and complete `T2` closeout behavior

## ADR Impact

- ADR required or updated: yes
- Path: `docs/adr/ADR-0006-research-retro-and-automation-audits.md`
- Decision changed: Workflow V2 now treats research triggers, recurring audits, and workflow-retro follow-up as explicit repo contract surfaces.

## Open Questions

Pending:
- Decide after dogfooding which recurring audits should stay optional guidance and which should become strongly recommended defaults.
