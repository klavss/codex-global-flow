# Workflow Research And Retro

Workflow V2 should learn without becoming noisy.

This document defines:

- when research is required
- when to create a short tracked research note
- how research updates the plan and ADRs
- how the workflow-retro loop turns repeated misses into reusable guardrails

## Research Trigger Definitions

Trigger research when the task touches one of these categories and the answer could change scope, proof, risk, or rollout:

| Trigger category | Typical examples | Minimum output | Usually updates |
| --- | --- | --- | --- |
| Framework or library selection | choosing a framework, package, adapter, or vendor integration | current-source check plus fit summary | `plan.md`, sometimes ADR |
| Major architecture decisions | boundaries, control surfaces, helper topology, service seams | alternatives, stable boundaries, rollback constraints | `plan.md` and ADR |
| Performance-sensitive work | hot paths, query shape, bundle size, latency, memory, scaling behavior | current guidance plus proof expectations | `plan.md`, `test-report.md` |
| Security-sensitive work | auth, secrets, permissions, hooks, external services, data exposure | current guidance plus explicit risk note | `plan.md`, ADR when durable |
| Migrations or data-model changes | schema, manifest, install ownership, compatibility migration | migration and rollback constraints | `plan.md`, ADR, rollout note |
| Testing-strategy uncertainty | unclear test level, weak observability, hard-to-prove behavior | chosen proof strategy and known limits | `plan.md`, `test-report.md` |
| UX, DX, or operator-surface choices | commands, config shape, maintainer flow, user-facing setup | operator impact and compatibility note | `plan.md`, ADR when durable |
| Unknown or evolving domains | new APIs, changing product behavior, vague or unstable docs | source-backed summary and explicit uncertainty | `plan.md`, optional ADR |

## Research-Note Discipline

Use [`docs/execution/templates/research-note.md`](./execution/templates/research-note.md) when a trigger fires and the findings are durable enough that another agent would need them later.

Create or refresh `research-note.md` when:

- the findings changed the accepted scope
- the findings changed the proof or test strategy
- the findings changed the tier, affected surfaces, or risk level
- the findings changed an ADR-worthy decision
- the findings will matter during handoff or interruption recovery

Do not create a note just because research happened.

The task-packet bootstrap may pre-seed `research-note.md` for convenience.
Treat it as optional until the trigger actually fires and the findings matter.

If the research only confirmed the current plan:

- update the `Research Triggers` table in `plan.md`
- note the confirmation in the relevant plan section
- skip the separate note

## Keep Research Notes Short

Treat `research-note.md` as a short change log for the accepted plan, not as a second plan.

- keep one main question per note when practical
- record only the changed facts, the sections to refresh, and any remaining uncertainty
- point back to `plan.md` or the ADR instead of copying large sections into the note
- if nothing changed, skip the note and record the confirmation in `plan.md`

## How Research Updates The Plan Without Noise

When research matters, update only the sections that actually changed:

- `plan.md`
  - refresh success criteria, proof strategy, research trigger status, risks, affected surfaces, or milestone routing
- `working-memory.md`
  - refresh the current milestone, decision table, or drift class when the finding changes the live task
- ADR
  - create or update one only when the finding changes architecture, dependency, control-surface, migration, rollback, or operator-surface decisions
- `release-rollout-note.md`
  - refresh it only when the finding changes rollout, migration, compatibility, or maintainer guidance

Good rule:

- if the finding changes how we build, prove, or operate the change, update tracked artifacts
- if the finding only confirms what we already planned, keep the note short or skip it

## Workflow-Retro Discipline

Use the `workflow steward` lane after closeout when the task exposed a reusable workflow miss.

Trigger a workflow retro when any of these happen:

- an escaped defect or near miss
- repeated reviewer findings across multiple tasks
- the same waiver pattern keeps recurring
- the same drift class or reopen cause keeps recurring
- docs, templates, hooks, or skills repeatedly disagree

## Retro Outputs

Start small. A retro should choose the smallest reusable fix:

| Pattern | Smallest likely fix |
| --- | --- |
| one-off miss with no clear pattern | note it in `review-report.md` and move on |
| repeated deferred work | add or refresh `backlog.md` entry |
| repeated wording or handoff confusion | update `AGENTS.md` or a template |
| repeated stale-packet or proof misses | update hooks, guard rules, or fallback scripts |
| repeated architecture or migration confusion | create or refresh an ADR |

Use a workflow-contract change only when the pattern repeats. Do not update `AGENTS.md`, templates, hooks, or rules for every isolated stumble.

## Review And Closeout Capture

Closeout should capture retro signals in `review-report.md`:

- escaped defect or near miss
- repeated finding or waiver pattern
- whether steward follow-up is required
- suggested reusable fix
- whether the fix belongs in backlog, `AGENTS.md`, a template, a hook or rule, or an ADR

That keeps the loop visible without adding another required per-task board.

## Escalation Threshold

Escalate from a note to a real workflow-maintenance slice when:

- one escaped defect would have been prevented by a small reusable guardrail
- or the same pattern appears in two or more recent tasks

At that point, open a focused workflow task and keep the fix narrow.
