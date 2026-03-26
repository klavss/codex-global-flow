# BotBrigade Modes

Modes help `Lead` scale the same protocol to different task surfaces. Modes do not lower rigor, skip roles, or bypass gates.

Use modes to decide:

- how much detail the artifacts need
- how many implementation slices are appropriate
- how strict the isolation requirement should be
- how much rollback, observability, and release planning is needed

## Quick

Use when the task is real but the changed surface is genuinely small.

Keep:

- all gates
- all core roles
- real test evidence
- review before close
- final review before close

Scale by:

- using fewer slices
- keeping artifacts compact
- allowing the visible task list to be shorter

Isolation:

- isolated `Plan Reviewer` and `Finaliser` are still preferred
- single-thread fallback is acceptable only if the surface is very small and `Lead` says so explicitly

## Standard

Use for most BotBrigade work.

Keep:

- all gates
- all roles
- isolated `Plan Reviewer` preferred
- isolated `Finaliser` preferred
- isolated `Reviewer` preferred for major slices

Scale by:

- using artifact detail proportional to the repo surface
- breaking the work into enough slices that review remains meaningful

## High-Risk

Use for migrations, risky refactors, auth or payments, infra changes, cross-cutting architecture work, or anything expensive to get wrong.

Add:

- rollback thinking
- explicit non-goals
- stronger negative coverage expectations
- tighter docs, changelog, and migration requirements
- stronger observability and rollout thinking
- more explicit residual-risk reporting

Isolation:

- require isolated `Plan Reviewer`, isolated `Reviewer`, and isolated `Finaliser` whenever the product surface allows it
- if the client cannot provide that, `Lead` must say confidence is reduced
