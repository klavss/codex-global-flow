---
name: botbrigade-review
description: Review-only BotBrigade workflow. Use when you want a focused audit of a diff, branch, plan, docs set, scripts, or completed change without entering implementation mode.
---

# botbrigade-review

Use this for review-only BotBrigade work.

## Scope

- implementation diffs
- plans
- docs and workflow material
- generated GitHub instructions
- bootstrap and validation tooling

## Rules

- stay read-only unless the user explicitly asks for fixes after findings
- use the active `review-report.md` in `docs/execution/tasks/<task-id>/` when the repo has one
- use fresh review helpers when the environment permits
- prefer `code_reviewer`, `qa_reviewer`, and `docs_researcher` lanes when the repo's `.codex` helpers are available
- record whether the review was isolated or in `single-thread fallback`
- check whether the clean-slate gate was honestly recorded as `passed` or `waived` when that matters
- check acceptance-to-evidence traceability, drift classification, waivers, ADR state, and merge or completion readiness when they matter
- capture workflow-retro signals when the review shows an escaped defect, repeated finding, or repeated waiver pattern
- check whether `./scripts/workflow/preflight.sh` or `./scripts/workflow/ship-check.sh` would block the current state when that matters
- check bootstrap safety, config honesty, and documentation honesty when they matter
