# ADR-0006: Research, Retro, And Automation Audit Loop

## Status

Accepted

## Date

`2026-04-03`

## Owners

- workflow owner

## Context

Workflow V2 already has tracked execution docs, tiered gates, repo-scoped Codex helpers, worktree support, and progressive enforcement.

What was still missing was the learning loop:

- clear research triggers
- a short tracked place to record current-source findings when they matter
- a repeatable workflow-retro path for escaped defects and repeated findings
- a documented Codex app automation path for recurring audits

Without that loop, the workflow risks going stale or relying on memory again.

## Decision

Workflow V2 will add a small, explicit learning loop:

- define research triggers in the workflow contract
- use a short optional `research-note.md` only when findings change plan, proof, ADRs, or rollout
- keep workflow-retro capture inside `review-report.md` and the steward lane instead of creating a new mandatory board
- ship documented automation prompt specs for recurring read-only audits
- keep recurring audits opt-in and manual-first

## Tradeoffs

### Benefits

- repeated misses can turn into reusable guardrails
- research can be handed off without bloating every plan
- recurring audits have a documented path in the Codex app

### Costs

- the repo gains a few more docs and one optional packet artifact
- maintainers need to keep the automation prompt pack honest as the workflow evolves

## Rollout And Rollback

Roll out by:

1. updating `AGENTS.md`, BotBrigade references, templates, and repo docs
2. adding the research-note template and automation pack
3. adding integrity tests and dogfooding simulations

Roll back by reverting the Phase 6 docs, template, ADR, and tests together if the loop proves too noisy.

## Compatibility And Migration

- `research-note.md` is optional and does not replace `plan.md` or `working-memory.md`
- existing top-level packets still work
- task-packet bootstrap now includes the optional research-note template so fresh worktrees do not drift
- no checked-in live automation state is introduced in this phase

## Revisit Trigger

Revisit this ADR when:

- recurring audits start creating more noise than value
- official Codex app automation or local-environment docs change the recommended setup shape
- dogfooding shows that the research note should collapse back into the plan or become more structured
