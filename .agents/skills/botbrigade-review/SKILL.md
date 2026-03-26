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
- use `code_review.md` when the repo has one
- use fresh review helpers when the environment permits
- check install safety, config preservation, alias compatibility, and documentation honesty when they matter
