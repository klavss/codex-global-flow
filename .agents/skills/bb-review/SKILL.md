---
name: bb-review
description: Review-only BotBrigade overlay for this control repo. Use when you want a focused audit of workflow docs, generated instructions, scripts, or tests without entering full implementation mode.
---

# bb-review

Use this for review-only work in this repo.

## Scope

- repo-local guidance
- generated GitHub instructions
- packet contracts
- validation scripts and tests

## Rules

- treat upstream BotBrigade as the source of truth for role language
- stay read-only unless the user explicitly asks for fixes after findings
- use `code_review.md`
- check that generated outputs still match the source fragments
- call out any drift between upstream BotBrigade and this local overlay
