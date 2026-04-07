# Plan

Use this file as the accepted execution contract for the current slice.

A fresh agent should be able to resume from the working tree and this plan alone.

Refresh it before broad implementation starts and whenever scope, proof, ADR path, rollback story, or affected surfaces change.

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
- Triggered architecture review, ADR state, and `T2` rollback or observability notes are explicit before broad implementation starts.

## Success Criteria

Rule:
- Each row should describe a concrete user-visible or maintainer-visible outcome, name the exact evidence that should prove it, and name at least one meaningful failure, bypass, or regression case the proof should catch.

| Acceptance criterion | Planned evidence | Failure or regression case to cover | Evidence owner | Status |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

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
| Codex capability or tooling behavior |  |  |  |  |
| unknown or evolving domain |  |  |  |  |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## Architecture And Control-Surface Triggers

- Architecture gate required:
- Triggered by:
- Stable boundaries or invariants:
- Rejected options worth recording:
- Compatibility, migration, or control-surface constraints:

## ADR And Architecture Decision Record

- ADR required:
- Why:
- Path:
- Status:
- Decision owner:

## Clean-Slate Challenge Gate

- Clean-slate review required:
- Why:
- Clean-slate reviewer lane:
- Clean-slate status: `pending` -> `passed` / `waived` before broad implementation starts
- Clean-slate evidence:
- Clean-slate waiver ID:
- Clean-slate residual risk:

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner:
- Rollback action:
- Reversibility limits:
- Stop condition:
- Observability signals to watch:
- Expected failure modes:

## Affected Surfaces

- List files, modules, docs, tools, or workflows that will likely change.

## Milestones And Review Loops

1. [ ] First meaningful slice.
2. [ ] Prove and review the slice before continuing.
3. [ ] Next slice or architecture reopen if needed.
4. [ ] Merge and completion closeout.

Continuation rule:
- Do not continue to the next meaningful slice until the packet, proof notes, review notes, drift rationale, and reopen status are current.

## Codex App Routing

- Owner lane:
- Recommended repo `.codex` helpers:
- Useful slash commands:
- Suggested branch:
- Suggested worktree:
- Handoff or resume note:

## Validation Strategy

- List exact commands, manual proof steps, the happy path, and at least one meaningful edge, failure, or regression check.

## Docs, Rollout, And Deferred Impact

- Record which docs, rollout notes, release-history surfaces, or backlog items may need updates.

## Resume Guide

- Write enough detail that a fresh agent can resume from the working tree and this plan alone without scanning the whole thread.
