# Plan Template

## Objective

Verified:
- State the concrete goal.

## Tier And Entry Check

- Task ID:
- Selected tier:
- Why this tier:
- Why a lower tier is not enough:
- Owner:
- Isolation expectation:
- Execution packet:

## Accepted Execution Brief

Verified:
- Restate the accepted task in execution language.

## Plan Acceptance Criteria

- A fresh agent can resume from the working tree and this plan alone.
- The accepted brief, success criteria, and proof path do not conflict.
- Risks, non-goals, and affected surfaces are explicit enough to build responsibly.

## Success Criteria

| Acceptance criterion | Planned evidence | Evidence owner | Status |
| --- | --- | --- | --- |
|  |  |  |  |

## Constraints And Assumptions

Verified:
- Record known constraints.

Inferred:
- Record assumptions that still carry risk.

## Non-Goals

- Record what this slice intentionally does not do.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| framework or library selection |  |  |  |  |
| major architecture decision |  |  |  |  |
| performance-sensitive work |  |  |  |  |
| security-sensitive work |  |  |  |  |
| migration or data-model change |  |  |  |  |
| testing-strategy uncertainty |  |  |  |  |
| UX, DX, or operator-surface choice |  |  |  |  |
| unknown or evolving domain |  |  |  |  |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## ADR And Architecture Decision Record

- ADR required:
- Why:
- Path:

## Rollback, Reversibility, And Observability

Verified:
- Record rollback path, stop condition, and required signals when relevant.

## Affected Surfaces

- List files, modules, docs, tools, or workflows that will likely change.

## Milestones And Review Loops

1. [ ] First meaningful slice.
2. [ ] Prove and review the slice before continuing.
3. [ ] Next slice or architecture reopen if needed.
4. [ ] Merge and completion closeout.

## Codex App Routing

- Owner lane:
- Recommended repo `.codex` helpers:
- Useful slash commands:
- Suggested branch:
- Suggested worktree:
- Handoff or resume note:

## Validation Strategy

- List planned tests, checks, manual proof steps, and anti-cases.

## Docs, Rollout, And Deferred Impact

- Record which docs, rollout notes, release-history surfaces, or backlog items may need updates.

## Resume Guide

- Write enough detail that a fresh agent can resume from the working tree and this plan alone.
