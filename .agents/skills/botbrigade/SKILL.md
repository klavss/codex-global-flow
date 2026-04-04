---
name: botbrigade
description: Gate-driven coding protocol with one owner, tiered workflow control, explicit helper roles, isolated review, and evidence-based ship calls. Use when Codex is handling non-trivial software work such as multi-file changes, architecture decisions, migrations, framework-sensitive features, risky bug fixes, or tasks that must keep tests, docs, and release hygiene aligned.
---

# BotBrigade

## Overview

Use this skill for serious software work where quality matters more than speed theater. BotBrigade is a protocol, not a vibe: one owner, explicit role boundaries, task tiers, hard gates, fresh read-only helpers, concrete proof, and an honest closing risk statement.

Read these references as needed:

- [references/codex-stack.md](references/codex-stack.md) for the real Codex mapping and helper-agent flow
- [references/working-memory.md](references/working-memory.md) for tracked execution-artifact rules
- [references/gates.md](references/gates.md) for pass or fail rules between phases
- [references/role-rules.md](references/role-rules.md) for detailed role responsibilities
- [references/contracts.md](references/contracts.md) for role inputs and outputs
- [references/toolkits.md](references/toolkits.md) for concrete planning, review, and closeout lenses
- [references/isolation-protocol.md](references/isolation-protocol.md) for clean-slate review rules and fallback
- [references/operating-modes.md](references/operating-modes.md) for `T0 / T1 / T2` task tiers
- `docs/worktree-protocol.md` for Local versus Worktree versus Automation-on-Worktree rules

## Invocation Rules

Interpret these forms as direct role calls:

- `$botbrigade lead ...`
- `$botbrigade planner ...`
- `$botbrigade plan-review ...`
- `$botbrigade plan-reviewer ...`
- `$botbrigade architecture-reviewer ...`
- `$botbrigade builder ...`
- `$botbrigade validator ...`
- `$botbrigade reviewer ...`
- `$botbrigade documenter ...`
- `$botbrigade finaliser ...`
- `$botbrigade workflow-steward ...`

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
- if the user provides an existing artifact such as a plan, diff, ADR, or completed feature, start at the correct gate instead of restarting from scratch

## Codex Mapping

Preserve the BotBrigade workflow identity, but execute it through real Codex behavior:

- `Lead` is the owner in the main thread and the default write lane
- `Planner` is the owner's planning work before and after the plan gate; the read-only `planner` helper is the optional second planning lane when the owner wants a resumable plan packet or handoff draft
- `Plan Reviewer` maps to the read-only `clean_slate_reviewer` helper
- `Architecture Reviewer` maps to the read-only `architecture_reviewer` helper when boundary, migration, install, workflow, or control-surface changes are in play
- `Builder` stays in the write lane unless the owner explicitly hands a bounded slice to `implementation_worker`
- `Validator` is informed by the read-only `qa_reviewer` helper
- `Reviewer` and `Finaliser` use the read-only `code_reviewer` helper, plus `docs_researcher` when framework, API, version, build, infra, or tool assumptions changed
- `context_keeper` is the read-only continuity lane for handoff, interruption recovery, stale-artifact checks, and `/compact` prep
- the `workflow steward` role reviews recurring waivers, drift, and workflow misses after the task; it is not a second write lane

## Task Tiers

Use one canonical tier vocabulary:

- `T0`: small, reversible, low-blast-radius work
- `T1`: the default for multi-file, behavior, or tooling changes
- `T2`: workflow, install, config, migration, boundary, security, or high-blast-radius work

Legacy names map to the new tiers:

- `Quick` -> `T0`
- `Standard` -> `T1`
- `High-Risk` -> `T2`

Tier choice changes how much process is required, not whether the work deserves proof.

## Execution Artifacts

For `T1` and `T2`, keep the shared source of truth in tracked docs under `docs/execution/`.

- use `docs/execution/tasks/<task-id>/` as the default active packet on `codex/<task-id>` branches and for worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work
- use `docs/execution/*.md` only for one narrow local non-trivial slice when no active task packet exists
- `working-memory.md` keeps the current gate, milestone, decisions, drift, blockers, waivers, and next steps
- `plan.md` holds the accepted execution brief, implementation plan, acceptance criteria, evidence mapping, and validation strategy
- `test-report.md` captures commands, behavior matrix, acceptance-to-evidence traceability, and gaps
- `research-note.md` captures short current-source findings when research changes the plan, proof, ADR path, or rollout story
- `review-report.md` captures clean-slate review mode, findings, milestone decisions, waivers, and residual risk
- `backlog.md` holds deferred items only
- `release-rollout-note.md` is used when workflow, install, migration, rollout, or maintainer-facing behavior changes
- `docs/adr/` holds ADRs for architecture, dependency, control-surface, migration, workflow-contract, or helper-topology decisions
- start from `docs/execution/templates/` when a tracked artifact needs to be created
- use `./scripts/workflow/preflight.sh` before broad implementation on `T1` and `T2`
- use `./scripts/workflow/audit-workflow.sh`, `commit-check.sh`, and `ship-check.sh` as the deterministic fallback checks when hooks are unavailable

`.botbrigade/` is optional scratch only. It is never the shared source of truth.

Root `CURRENT_WORK.md` and root `BACKLOG.md` are compatibility pointers only. They are not active execution boards.

## Codex App Surfaces

In trusted clones, use these repo-scoped surfaces together:

- `.codex/config.toml` for the primary Codex app wiring
- `.codex/agents/*.toml` for the canonical helper-agent set
- `.codex/hooks.json` for the first-class hook path when the current Codex build supports hooks
- `.agents/skills/*` for BotBrigade skill entry points

`package/codex-home/*` remains only as a temporary compatibility bridge for the older full-install path.

## Autonomous Default

When invoked as `$botbrigade` on a non-trivial coding task, run this sequence automatically:

1. `Lead` reads the local repo context and classifies the work as `T0`, `T1`, or `T2`.
2. `Lead` refreshes tracked execution artifacts when the selected tier requires them, chooses the active packet path up front, defaults to `docs/execution/tasks/<task-id>/` for branch-backed or worktree-backed non-trivial work, and records the proof target before coding.
3. `Lead` runs `./scripts/workflow/preflight.sh` for `T1` and `T2` before broad implementation starts.
4. `Planner` writes or refreshes the accepted execution brief, plan, acceptance criteria, research triggers, and validation strategy.
5. If a research trigger fires and the finding could change the task, refresh `research-note.md` and the relevant plan or ADR sections.
6. `Plan Reviewer`, `qa_reviewer`, and `docs_researcher` attack the framing and the plan from fresh read-only lanes for `T1` and `T2`.
7. `Architecture Reviewer` joins when the task changes boundaries, workflows, install or uninstall behavior, shared config shape, migrations, or rollback assumptions.
8. `Lead` records the decision as `keep`, `switch`, `hybrid`, or `halt`.
9. `Builder` implements one meaningful slice at a time and records drift as `none`, `minor`, or `major`.
10. Use `./scripts/workflow/audit-workflow.sh` when the packet or proof trail may be stale.
11. `Validator`, `code_reviewer`, and `docs_researcher` prove and audit the slice before more work piles on top. `docs_researcher` re-checks unstable external claims when needed.
12. Repeat steps 9-11 until the accepted scope is complete. If drift is `major`, reopen the required gate instead of pushing through.
13. `Documenter` updates docs, rollout notes, ADR links, changelog surfaces, and closeout artifacts, or records that none are needed.
14. Use `context_keeper` before a long pause, handoff, or `/compact` when the continuity packet looks stale.
15. `Finaliser` runs `./scripts/workflow/ship-check.sh` or the equivalent hook-backed gate from the cleanest isolation available and returns `ship`, `ship-with-known-risk`, or `hold`.
16. The `workflow steward` role is used only when the task exposes escaped defects, recurring workflow gaps, repeated waivers, repeated findings, or contract drift worth carrying into backlog or ADR follow-up.

## Gating Rule

Do not begin the next phase until the current gate passes or `Lead` records a waiver with `Waiver ID`, why it was needed, and the risk created by bypassing it.

Use the gate definitions in [references/gates.md](references/gates.md). They are the main control surface of this skill.

## Clean-Slate Review Rule

For `T1` and `T2`, clean-slate review is required whenever isolated helper lanes are available.

If the environment cannot provide that:

- record `single-thread fallback`
- record the waiver and reason
- downgrade confidence honestly

Same-thread role switching helps discipline, but it does not count as fresh review.

## Core Rules

- Keep one owner mindset from start to finish. `Lead` owns coherence.
- Use evidence over vibes.
- Read the local repo before making claims about it.
- Keep the raw request, execution brief, and implementation plan distinct.
- Use current primary sources when framework, library, version, standards, or best-practice guidance may have changed.
- Keep review-only roles read-only by default. They should report issues and route fixes back instead of silently patching production code.
- Make each meaningful slice prove something real before moving on.
- Reopen gates when drift, research, or review changes the real problem.
- For `T2`, make rollback, reversibility, and observability first-class before broad implementation starts.
- Keep acceptance criteria traceable to concrete evidence.
- Prefer stopping, rerouting, or redesigning over pushing forward when the current direction is degrading quality.

## Role Summary

Use these quick role definitions in the main skill. Read [references/role-rules.md](references/role-rules.md) for the full version.

### Lead

Own the task end to end, classify the tier, maintain the canonical plan, control the gates, route findings, and halt or reopen work when the best project outcome requires it.

### Planner

Turn the raw request and execution brief into a concrete plan with acceptance criteria, research triggers, risks, proof strategy, and a real execution checklist.

### Plan Reviewer

Challenge whether the framing and plan solve the right problem from the cleanest isolation available.

### Docs Researcher

Verify current external guidance when a research trigger fires, keep the note short, and route any plan or ADR changes back to the owner.

### Architecture Reviewer

Own boundary and control-surface critique for triggered work, and produce the architecture note or ADR input needed to move safely.

### Builder

Write production code in meaningful slices and hand cleanly to proof and review.

### Validator

Own proof by trying to break the work, not just bless it.

### Reviewer

Audit each slice and the completed change for correctness, regressions, maintainability, and operational risk.

### Documenter

Keep docs, rollout notes, ADR links, and closeout artifacts aligned with the actual change.

### Finaliser

Run the final merge and completion gate and state plainly whether the work should ship.

### Workflow Steward

Review repeated waivers, drift patterns, and workflow misses after the task, then turn them into backlog or ADR follow-up without taking over the current task.
