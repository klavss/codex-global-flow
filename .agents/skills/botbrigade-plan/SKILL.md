---
name: botbrigade-plan
description: Planning-only BotBrigade workflow. Use when you want the intake, readiness, planning, clean-slate challenge, QA shaping, and ADR decision phases without implementing code yet.
---

# botbrigade-plan

Use this for planning-only BotBrigade work.

## Focus

- classify the task as `T0`, `T1`, or `T2`
- run the plan-acceptance gate before implementation
- produce an execution brief when the raw request needs sharpening
- create a concrete implementation plan and visible task list
- capture acceptance criteria, proof strategy, research triggers, and ADR needs
- use read-only `planner`, `clean_slate_reviewer`, `qa_reviewer`, and `docs_researcher` lanes when they are available
- create or refresh `research-note.md` only when the findings materially change the plan, proof path, ADR path, or rollout story
- trigger architecture review when the plan changes boundaries, workflows, install behavior, migrations, or shared control surfaces
- stop after the planning decision instead of implementing code

## Default Outcome

Return:

- the accepted execution brief
- the accepted plan
- key risks and open questions
- the minimum validation set
- any required architecture note or ADR trigger
- the preflight blockers if `./scripts/workflow/preflight.sh` would fail right now
- when the repo uses Workflow V2, capture the accepted brief and plan in the active execution packet:
  - `docs/execution/tasks/<task-id>/` by default on `codex/<task-id>` branches and for worktree-backed or parallel non-trivial work
  - top-level `docs/execution/*.md` only for one narrow local slice when no task packet is active
