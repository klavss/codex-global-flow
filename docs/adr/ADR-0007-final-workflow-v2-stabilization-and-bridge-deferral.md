# ADR-0007: Final Workflow V2 Stabilization And Bridge Deferral

## Status

Accepted

## Date

`2026-04-03`

## Owners

- workflow owner

## Context

The repo already carries the core Workflow V2 design:

- tracked execution memory under `docs/execution/`
- repo-scoped `.codex` config and custom agents
- worktree protocol and setup scripts
- progressive enforcement
- research triggers, recurring-audit docs, and dogfooding guidance

The remaining high-risk architecture surface is not the repo-local workflow model. It is the global install and compatibility bridge under `package/codex-home/*` and the installer surfaces that still carry older helper names and migration constraints.

This stabilization slice still changes workflow control surfaces, but only to close proof and coherence gaps:

- make the guard recognize the current packet artifact set
- strengthen workflow tests around bootstrap, rollback checks, and automation-doc integrity
- keep docs honest about optional research-note usage

## Decision

Treat this slice as final repo-local Workflow V2 stabilization, not another broad redesign.

- Keep repo-scoped `.codex` and tracked execution docs as the canonical control plane.
- Keep the install bridge documented as a compatibility bridge.
- Defer install-bridge redesign, manifest migration, and helper-name convergence to the later install phase.
- Use this slice to tighten workflow proof and reduce drift risk around the newest artifacts.

## Tradeoffs

### Benefits

- avoids reopening a mostly-complete workflow contract
- improves testability and guardrail honesty without widening scope
- keeps the next high-risk phase focused on the real remaining architecture risk

### Costs

- intentional duplication across repo-scoped and packaged compatibility surfaces still remains for now
- mixed users may still experience bridge-related cognitive overhead until the install phase lands

## Rollout And Rollback

Roll out by:

1. updating the workflow guard and tests
2. clarifying the optional research-note bootstrap behavior
3. refreshing the execution closeout docs with the remaining bridge risk

Roll back by reverting the stabilization patches and this ADR together if they expose a deeper mismatch that needs a broader workflow phase.

## Compatibility And Migration

- no install behavior changes land in this ADR; the later follow-up is recorded in ADR-0008
- no live automation schedules are introduced
- the packaged bridge remains stable and intentionally separate
- the backlog remains the place for install-phase follow-up

## Revisit Trigger

This revisit happened in ADR-0008 for the install and compatibility redesign. Revisit again only if repo-local and packaged workflow surfaces start drifting faster than the integrity tests can contain.
