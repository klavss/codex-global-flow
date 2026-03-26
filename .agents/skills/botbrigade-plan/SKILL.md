---
name: botbrigade-plan
description: Planning-only BotBrigade workflow. Use when you want the intake, readiness, planning, critique, and test-design phases without implementing code yet.
---

# botbrigade-plan

Use this for planning-only BotBrigade work.

## Focus

- run the `Ready` gate before accepting the plan
- produce an execution brief when the raw request needs sharpening
- create a concrete implementation plan and visible task list
- spawn read-only planning helpers when they are available
- stop after the planning decision instead of implementing code

## Default Outcome

Return:

- the accepted execution brief
- the accepted plan
- key risks and open questions
- the minimum validation set
