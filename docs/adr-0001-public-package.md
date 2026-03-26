# ADR 0001: Codex Global Flow Becomes The Canonical Public Package

## Status

Accepted

## Decision

This repo is the canonical public source for the Codex Global Flow package.

Inside the package:

- `Codex Global Flow` is the package identity
- `BotBrigade` is the main workflow identity

The repo now ships:

- the canonical `botbrigade` skill bundle
- public companion skills
- installable global Codex assets
- managed install and uninstall tooling

## Why

- the workflow is useful beyond one local machine
- public packaging needs a real source of truth, not a hidden private upstream
- install and uninstall behavior must be testable and reviewable in the same repo as the docs and skills

## Consequences

- public docs must avoid personal machine paths and local-only assumptions
- package assets for `~/.codex` and `~/.agents/skills` live in this repo
- BotBrigade remains the main skill name and command
- public role names are simplified, while legacy aliases stay supported for compatibility
