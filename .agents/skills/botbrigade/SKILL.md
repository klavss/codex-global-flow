---
name: botbrigade
description: Gate-driven coding protocol with one owner, explicit helper roles, isolated review, and release hygiene. Use when Codex is handling non-trivial software work such as multi-file changes, architecture decisions, migrations, framework-sensitive features, risky bug fixes, or tasks that must keep tests, docs, changelog, and commit quality aligned.
---

# BotBrigade

## Overview

Use this skill for serious software work where quality matters more than speed theater. BotBrigade is a protocol, not a vibe: one owner, explicit role boundaries, hard gates, fresh read-only helpers, concrete visible tasks, and an honest closing risk statement.

Read these references as needed:

- [references/codex-stack.md](references/codex-stack.md) for the real Codex agent mapping and gate flow
- [references/working-memory.md](references/working-memory.md) for `.botbrigade/` working-memory rules
- [references/gates.md](references/gates.md) for pass/fail rules between phases
- [references/role-rules.md](references/role-rules.md) for detailed role responsibilities
- [references/contracts.md](references/contracts.md) for input and output artifacts
- [references/toolkits.md](references/toolkits.md) for role-specific operating frameworks and review lenses
- [references/isolation-protocol.md](references/isolation-protocol.md) for true fresh-slate review rules
- [references/operating-modes.md](references/operating-modes.md) for mode selection and scaling behavior

## Invocation Rules

Interpret these forms as direct role calls:

- `$botbrigade lead ...`
- `$botbrigade planner ...`
- `$botbrigade plan-review ...`
- `$botbrigade plan-reviewer ...`
- `$botbrigade builder ...`
- `$botbrigade validator ...`
- `$botbrigade reviewer ...`
- `$botbrigade documenter ...`
- `$botbrigade finaliser ...`

Legacy compatibility aliases are still accepted:

- `$botbrigade captain ...`
- `$botbrigade planoor ...`
- `$botbrigade critique ...`
- `$botbrigade José ...`
- `$botbrigade jose ...`
- `$botbrigade tester ...`
- `$botbrigade auditor ...`
- `$botbrigade recorder ...`

Default behavior:

- if the user invokes `$botbrigade` without a role, act as `Lead`
- if higher-level instructions say non-trivial work should use BotBrigade, treat that as permission to use this skill implicitly
- if the user invokes a specific role, perform only that role unless the user explicitly asks to continue into later phases
- if the user invokes `$botbrigade` for a non-trivial coding task, run the full protocol automatically with minimal user steering
- if the user provides an existing artifact such as a plan, diff, or completed feature, start at the correct gate instead of restarting from scratch
- only pause for user input when there is a meaningful product, architecture, migration, or destructive-action decision that cannot be resolved safely from repo context

Examples:

- `$botbrigade build this feature end to end`
- `$botbrigade plan-review review the implementation plan in this thread`
- `$botbrigade reviewer audit this change and report issues only`
- `$botbrigade finaliser do the final pass on the completed work`

## Codex Mapping

Preserve the BotBrigade workflow identity, but execute it through real Codex behavior:

- `Lead` is the owner in the main thread and the default write lane
- `Planner` is the owner's planning work before and after the plan gate
- `Plan Reviewer` maps to the read-only `plan_critic` custom agent
- `Builder` stays in the write lane unless the user explicitly asks for delegated workers
- `Validator` is informed by the read-only `test_designer` custom agent
- `Reviewer` and `Finaliser` use the read-only `pr_explorer` and `reviewer` agents, plus `docs_researcher` when framework, API, version, build, infra, or tool assumptions changed

Required readiness and planning gate for non-trivial work:

- confirm the repo state, bootstrap command, baseline validation command, and at least one happy path or health path
- explicitly spawn fresh read-only `plan_critic`, `docs_researcher`, and `test_designer` agents in parallel
- give them a compact task packet, relevant files, current constraints, and open questions
- keep them read-only; they report evidence and risks, not code edits

Required review gate for each meaningful slice:

- explicitly spawn fresh read-only `pr_explorer` and `reviewer` agents
- also run `docs_researcher` when the slice changed framework, API, version, build, infra, or tool assumptions
- route findings back to the write lane instead of letting review agents patch production code

## Working Memory

For non-trivial runs, prefer repo-local `.botbrigade/` working memory.

- materialize templates from [assets/working-memory](assets/working-memory)
- use `prompt.md` to keep the raw request and the execution brief distinct when refinement is needed
- prefer the repo root when one exists
- keep `.botbrigade/` out of commits by default
- when inside a Git repo, prefer adding `.botbrigade/` to `.git/info/exclude`
- only create checked-in workflow docs when the repo already uses that pattern or the user explicitly asks for it

## Autonomous Default

When invoked as `$botbrigade` on a non-trivial coding task, run this sequence automatically:

1. `Lead` reads the local repo context, classifies the task, captures the raw request, and defines initial success criteria.
2. `Lead` runs the `Ready` gate to prove the task is grounded in a working repo state.
3. `Lead` refines the raw request into an execution brief when the task is ambiguous, under-specified, or solution-biased. For already-crisp tasks, the execution brief may simply be the raw request stated plainly.
4. `Lead` creates or refreshes `.botbrigade/` working memory when the task needs it.
5. `Planner` drafts the plan and the concrete implementation todo list from the raw request and the execution brief.
6. `Plan Reviewer`, `docs_researcher`, and `test_designer` attack the framing and the plan in parallel from fresh read-only lanes.
7. `Lead` records the decision as `keep`, `switch`, `hybrid`, or `halt`.
8. `Builder` implements one meaningful slice at a time.
9. `Validator` proves the slice with tests or explicitly records why no test change is needed.
10. `pr_explorer` and `reviewer` audit the slice, and `docs_researcher` rechecks changed framework or API assumptions when needed.
11. Repeat steps 8-10 until implementation is complete.
12. `Documenter` updates docs, changelog, migration notes, release notes, examples, and commit story, or explicitly records that none are needed.
13. `Finaliser` makes the last ship-or-hold call from the cleanest isolation available.
14. `Lead` closes with the outcome, residual risks, and any follow-up work.

Do not wait for the user to manually invoke every role.

## Gating Rule

Do not begin the next phase until the current gate passes or the `Lead` explicitly records a waiver and reason.

The `Lead` may halt the run, reject the current path, or reopen earlier gates whenever pushing forward would damage the project outcome. Forward motion is not success. Best project outcome is success.

Treat waivers as exceptional. Good reasons include:

- the user explicitly accepts the tradeoff
- the client cannot provide isolation or a required tool
- the repo genuinely has no applicable tests or docs surface

Bad reasons include:

- impatience
- "it probably works"
- "the next role will catch it"

Use the gate definitions in [references/gates.md](references/gates.md). They are the main control surface of this skill.

## Modes

Modes help the `Lead` scale the workflow to the surface area of the task. They do not lower the quality bar, remove roles, or skip gates.

- `Quick`: same protocol, but fewer slices and more compact artifacts when the task surface is genuinely small
- `Standard`: default mode for most serious tasks
- `High-Risk`: same protocol plus stricter isolation, rollback thinking, stronger negative coverage, stronger observability, and tighter release hygiene

Mode choice changes how much work is needed, not how careful BotBrigade should be.

## Visible Task List Rule

When the Codex client exposes a task list or plan UI, do not use the visible tasks merely as role names.

The visible task list should:

- show concrete implementation work items
- show testing work explicitly
- show important audit points
- show docs and release hygiene when relevant
- be detailed enough that the user can track real progress

Bad visible tasks:

- `planner the task`
- `builder implements`
- `reviewer reviews`

Good visible tasks:

- `Map affected modules and acceptance criteria`
- `Design and confirm the implementation plan`
- `Add schema and service changes for X`
- `Add tests for happy path and edge cases`
- `Audit milestone against project and framework docs`
- `Update changelog and migration notes`
- `Run final review and record residual risks`

Roles orchestrate the work. The visible list should describe the work itself.

## Core Rules

- Keep one owner mindset from start to finish. The `Lead` owns coherence.
- Let roles apply different productive pressures to the work instead of converging too quickly on one comfortable narrative.
- Use evidence over vibes.
- Read the local repo before making claims about it.
- Keep the raw request, execution brief, and implementation plan distinct. The brief sharpens the task; it does not lock the design.
- Use current primary sources when framework, library, version, standards, or best-practice guidance may have changed. Prefer MCP docs first and live web when MCP coverage is incomplete or the claim is time-sensitive.
- Treat same-thread role switching as discipline only, not as clean-slate review.
- Keep review-only roles review-only by default. They should report issues and route fixes back instead of silently patching production code.
- Make each meaningful slice prove something real before moving on.
- Prefer extracting pure decision logic from framework-heavy code when it creates cleaner proof and safer change seams.
- Add configuration, flags, or knobs only when they buy real rollout, operator, comparison, or testability value.
- Keep the commit story honest: prefer one coherent slice per commit when practical, and make maintenance artifacts tell the same story as the code.
- Prefer stopping, rerouting, or redesigning over "just pushing through" when the current direction is degrading quality.
- Explicitly record what was verified, what was inferred, and what still carries risk.

## Role Summary

Use these quick role definitions in the main skill. Read [references/role-rules.md](references/role-rules.md) for the full version.

### Lead

Own the task end to end, choose the mode, maintain the canonical plan, control the gates, route findings, and halt or redirect the run when the best project outcome requires it.

### Planner

Turn the raw request and execution brief into a concrete implementation plan with acceptance criteria, risks, test implications, release implications, and a real execution checklist.

### Plan Reviewer

Use the brief and the plan as launchpads, not cages. Challenge whether they solve the right problem from the cleanest isolation available, search for stronger alternatives, and verify current framework or best-practice claims against current sources.

### Builder

Write production code in meaningful slices, keep it coherent with the repo, use framework docs when APIs or patterns are uncertain, and fix findings handed back from review roles.

### Validator

Own proof by trying to break the work, not just bless it. Choose the right test level, stress meaningful success and failure paths, and make the intended behavior actually demonstrable.

### Reviewer

Audit each meaningful slice and the completed change for direct flaws and wider incompleteness: correctness, regressions, data integrity, framework fit, maintainability, logic gaps, and future hazard patterns.

### Documenter

Own maintenance artifacts using explicit trigger rules: docs, changelog, examples, migration notes, release notes, and commit-story guidance.

### Finaliser

Run the last holistic review, verify the whole evidence trail, and return a ship decision, blockers, concerns, confidence, and residual risk.
