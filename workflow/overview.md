# Workflow System Overview

Codex Global Flow is the package.
BotBrigade is the main workflow inside it.

## Core Pieces

- `botbrigade`: the main end-to-end workflow
- `botbrigade-plan`: planning-only companion skill
- `botbrigade-review`: review-only companion skill
- packaged global Codex guidance and helper agents
- managed install and uninstall
- draft packet envelopes for sharper handoffs
- generated GitHub instruction files for review surfaces

## Workflow Rules

- `Ready` is the intake gate before serious planning or coding
- high-risk work must cover safety, observability, rollout, and compatibility
- `code_review.md` is the stable review lens for this repo
- packet contracts under `workflow/contracts/` are draft companion summaries, not frozen standards
- generated GitHub instruction files are derived outputs, not the primary policy source

## Practical Use

For a serious task:

1. Use `$botbrigade`.
2. Pass the `Ready` gate before accepting the plan.
3. Use the high-risk checklist when the task touches risky behavior.
4. Use draft packets as concise companion summaries when they help.
5. Run `make validate` before calling the package healthy.
