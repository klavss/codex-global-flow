# BotBrigade Contracts

Use this file for the minimum artifact format each role should produce or consume.

The point is not ceremony. The point is to keep handoffs sharp and avoid leaking entire chat histories into every step.

## Lead

Lead should maintain:

- the active `working-memory.md` in the current execution packet for `T1` and `T2`
- selected tier and entry rationale
- current gate
- accepted execution brief
- accepted plan version
- drift class
- waiver log
- waiver IDs that match any recorded bypasses
- isolation status for challenge, review, and final closeout
- open findings by owner
- residual risks

Lead closing note should include:

- outcome
- what was verified
- what remains risky
- which gate last passed
- any deferred follow-up work

## Planner

Planner input:

- user goal
- raw request
- execution brief
- relevant repo findings
- constraints

Planner output:

- stored in the active `plan.md`
- tier check
- success criteria
- acceptance-to-evidence trace
- constraints and assumptions
- non-goals
- affected surfaces
- milestones and review loops
- validation strategy
- research triggers
- ADR requirement
- rollback and observability expectations when relevant
- link to `research-note.md` when a trigger fired and the findings changed the task

## Docs Researcher

Docs Researcher input:

- accepted plan
- active research triggers
- external behaviors that may have changed
- existing ADRs or rollout notes when those decisions might move

Docs Researcher output:

- stored in `research-note.md` when the finding changes plan, proof, ADRs, or rollout
- or folded back into `plan.md` when the research only confirms the current approach
- verified source list
- short finding summary
- explicit plan impact
- explicit ADR impact

## Plan Reviewer

Plan Reviewer input:

- execution brief
- current plan
- relevant local code and tests
- external technologies that may need current-doc verification

Plan Reviewer output:

- findings
- alternative plan only when justified
- recommendation: `keep`, `switch`, `hybrid`, or `halt`
- framing note
- source notes for changing external guidance

## Architecture Reviewer

Architecture Reviewer input:

- accepted plan
- changed boundaries or control surfaces
- current rollback or migration assumptions
- existing ADRs or architecture notes

Architecture Reviewer output:

- boundary findings
- stability constraints
- rejected options worth recording
- ADR or architecture-note recommendation
- rollback, reversibility, or compatibility concerns

## Builder

Builder input:

- accepted plan
- current slice objective
- open findings assigned to `Builder`

Builder output per slice:

- slice summary
- changed files summary
- verification commands run
- drift class
- reopened gate if needed
- self-review notes on duplication, coupling, config, rollback, and observability

## Validator

Validator input:

- accepted plan
- changed behavior to prove
- changed files or diff
- existing relevant tests
- open findings assigned to `Validator`

Validator output:

- stored in the active `test-report.md`
- commands run
- behavior matrix
- acceptance-to-evidence trace update
- meaningful break attempts
- rollback or observability checks when relevant
- known coverage gaps
- enough detail that `./scripts/workflow/commit-check.sh` and `ship-check.sh` have clear tracked evidence to point at

## Reviewer

Reviewer input:

- accepted plan
- slice summary
- diff or changed files
- test evidence
- relevant project docs and external references

Reviewer output:

- stored in the active `review-report.md`
- clean-slate review mode or `single-thread fallback`
- findings with severity and routing
- milestone decision
- reopened gate when needed
- residual risk and waiver notes
- explicit waiver IDs when a gate was bypassed

## Documenter

Documenter input:

- accepted plan
- final behavior summary
- public or maintainer-facing changes
- relevant docs, rollout, changelog, or migration files

Documenter output:

- stored in the active `release-rollout-note.md` when that file is needed
- docs and rollout decisions
- deferred items moved to the active `backlog.md`
- ADR links or status updates
- explicit "none required" statement if nothing needs updating

## Finaliser

Finaliser input:

- original goal
- accepted plan
- final diff or changed files summary
- verification evidence
- review trail
- documenter output
- unresolved findings and waivers

Finaliser output:

- verdict: `ship`, `ship-with-known-risk`, or `hold`
- merge or completion blockers
- acceptance criteria still missing evidence
- residual risks
- confidence note, especially if isolation was unavailable
- confirmation that `./scripts/workflow/ship-check.sh` passed or that a tracked waiver explains the bypass

## Workflow Steward

Workflow Steward input:

- closed task packet
- waiver log
- residual risks
- repeated drift or review patterns

Workflow Steward output:

- backlog follow-up or workflow ADR recommendation
- repeated failure pattern summary
- workflow guardrail suggestions
- recommended smallest reusable fix: `AGENTS.md`, template, hook or rule, backlog, or ADR
