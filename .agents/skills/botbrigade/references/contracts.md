# BotBrigade Contracts

Use this file for the minimum artifact format each role should produce or consume.

The point is not ceremony. The point is to keep handoffs sharp and avoid leaking entire chat histories into every step.

## Lead

Lead should maintain:

- current gate
- chosen mode
- accepted execution brief
- accepted plan version
- visible task list
- open findings by owner
- waiver log
- isolation status for Plan Reviewer, Reviewer, and Finaliser
- residual risks

Lead closing note should include:

- outcome
- what was verified
- what remains risky
- any follow-up work

Lead may also issue:

- halt notice
- restart notice
- reframe notice

## Planner

Planner input:

- user goal
- raw request
- execution brief
- relevant repo findings
- project docs
- constraints

Planner output:

- problem summary
- acceptance criteria
- constraints and assumptions
- non-goals
- risks
- interface or surface map when relevant
- implementation steps
- audit points
- expected tests
- docs, changelog, migration, or release-notes impact
- official-doc research points for later roles when relevant
- concrete visible todo list

## Plan Reviewer

Plan Reviewer input:

- user goal
- raw request
- execution brief
- constraints
- local codebase findings summary
- proposed plan
- project docs references
- external framework or library names that may need current-doc verification

Do not include:

- long internal debate
- discarded half-plans
- implementation chatter

Plan Reviewer output:

- findings
- alternative plan only when justified
- recommendation: `keep`, `switch`, or `hybrid`
- framing note: keep the brief, refine the brief, or reframe the task
- review lenses that materially affected the recommendation
- source notes for any external claims that depended on current guidance
- stronger alternative framing when the original plan solved the wrong-sized problem

## Builder

Builder input:

- accepted plan
- current slice objective
- open findings assigned to `Builder`

Builder output per slice:

- slice summary
- changed files summary
- verification commands run
- deviations from plan, if any
- self-review notes on duplication, coupling, config, and observability if any concerns were found
- handoff to `Validator`

## Validator

Validator input:

- accepted plan
- changed behavior to prove
- changed files or diff
- existing relevant tests
- open findings assigned to `Validator`

Validator output:

- chosen test level and why
- tests written or updated
- commands run
- results observed
- covered behavior matrix
- meaningful break attempts
- known coverage gaps
- handoff to `Reviewer`

## Reviewer

Reviewer input:

- accepted plan
- slice summary
- diff or changed files
- test evidence
- relevant project docs references
- relevant external framework or library docs to verify if needed

Do not include:

- the full plan debate
- unrelated project history

Reviewer output:

- lenses checked
- findings with severity
- file or area references
- rationale
- incompleteness or future-risk notes
- route for each fix: `Builder`, `Validator`, or `Documenter`
- explicit note if no meaningful issues were found

## Documenter

Documenter input:

- accepted plan
- final behavior summary
- public or maintainer-facing changes
- relevant docs, changelog, release-notes, or migration files

Documenter output:

- trigger matrix outcome: docs, changelog, release notes, examples, migration, or commit story
- docs, changelog, release-notes, migration, or example updates
- commit-story guidance
- explicit "none required" statement if nothing needs updating

## Finaliser

Finaliser input:

- original goal
- accepted plan or final design summary
- final diff or changed files summary
- verification evidence
- Documenter output
- unresolved findings, if any

Do not include:

- step-by-step implementation chatter unless directly relevant

Finaliser output:

- verdict: `ship`, `ship-with-known-risk`, or `continue`
- release blockers
- non-blocking concerns
- residual risks
- unresolved waivers, if any
- confidence note, especially if isolation was unavailable
