# Workflow Overlay Overview

This repo extends upstream BotBrigade with a few local overlays.

## Overlay Rules

- `Ready` is a required intake exit checklist for serious work.
- safety, observability, and rollout are required checklist sections for high-risk work.
- `code_review.md` is the stable review lens for this repo.
- packet contracts under `workflow/contracts/` are `draft v0` companion summaries for dogfooding, not replacements for upstream-required artifacts.
- generated GitHub instruction files are derived outputs, not the primary policy source.

## What This Repo Does Not Change

- upstream role names
- upstream gate ownership
- one owner in the write lane
- fresh read-only review expectations

## Practical Use

For a serious task in this repo:

1. Use upstream `$botbrigade`.
2. Apply the `Ready` checklist before the plan is accepted.
3. Use the high-risk checklist when the task touches risky behavior.
4. Use draft packets as concise companion summaries alongside the full upstream-required artifacts.
5. Run `make validate` before calling the local setup healthy.
