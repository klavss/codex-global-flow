# Codex Global Flow

This repo is a local control plane for a Codex-first BotBrigade workflow.

It does not replace the upstream BotBrigade skill in `/Users/klavss/.agents/skills/botbrigade`.
Instead, it adds a repo-local overlay for:

- repo guidance
- review policy
- ready and high-risk checklists
- draft structured handoff packets
- GitHub instruction generation
- local validation

## Goals

- Keep `Codex app` as the main coding lane.
- Keep upstream `botbrigade` as the main orchestration skill.
- Make local workflow rules easier to reuse across repos.
- Add stronger readiness, review, observability, and rollout discipline.
- Prepare for GitHub review surfaces without pretending external services are already wired.
- Keep draft packet envelopes as companion summaries, not replacements for upstream BotBrigade artifacts.

## Non-Goals For V1

- Full cross-repo orchestration
- Real Sentry, OpenTelemetry, or flag-provider setup
- Real Codex app automation setup
- Real Codex GitHub Action automation setup
- A final frozen packet schema standard
- A full replacement for upstream BotBrigade

## Repo Layout

- `AGENTS.md`: repo-local overlay instructions
- `code_review.md`: stable review checklist for this control repo
- `docs/`: architecture decisions, support matrix, roadmap
- `workflow/`: overlay docs, checklists, draft contracts, instruction fragments
- `.agents/skills/`: repo-local companion skills
- `scripts/`: generator and validation commands
- `tests/`: fixture-based tests for contracts and generation

## Quick Start

1. Read `AGENTS.md`.
2. Read `workflow/overview.md`.
3. Run `make validate`.
4. Regenerate GitHub instruction files with `make generate`.

## Current Status

This repo is intentionally local-first.

- The guidance and generator are live.
- External services are not wired yet.
- Draft packet contracts are meant for dogfooding and may change.
