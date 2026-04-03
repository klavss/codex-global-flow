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
- installer, uninstaller, and validation tooling

## Rules

- stay read-only unless the user explicitly asks for fixes after findings
- use the active `review-report.md` in the current execution packet when the repo has one; default to the branch task packet when `docs/execution/tasks/<task-id>/` is active
- use fresh review helpers when the environment permits
- prefer `code_reviewer`, `qa_reviewer`, and `docs_researcher` lanes when the repo's `.codex` helpers are available
- record whether the review was isolated or in `single-thread fallback`
- check acceptance-to-evidence traceability, drift classification, waivers, ADR state, and merge or completion readiness when they matter
- capture workflow-retro signals when the review shows an escaped defect, repeated finding, or repeated waiver pattern
- check whether `./scripts/workflow/commit-check.sh` or `./scripts/workflow/ship-check.sh` would block the current state when that matters
- check install safety, config preservation, alias compatibility, and documentation honesty when they matter
