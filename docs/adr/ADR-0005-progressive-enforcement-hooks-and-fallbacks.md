# ADR-0005: Progressive enforcement with hooks and fallback scripts

## Status

Accepted

## Context

Workflow V2 already had stronger tracked artifacts, task tiers, repo-scoped Codex agents, and worktree protocol rules.

What it still lacked was an operational enforcement layer.

Without that layer:

- the workflow stayed mostly prompt-driven
- stale packets were easy to miss
- ADR and proof discipline depended too much on memory
- hook support uncertainty made it risky to rely on one Codex-only mechanism

The current official Codex docs describe hooks as experimental, note that Windows support is currently disabled, describe Bash-only command matching for tool-use hooks today, and say that both home and repo hook files can run when they match.

## Decision

Adopt a progressive enforcement model with three parts:

1. repo-scoped hook path in `.codex/hooks.json`
2. deterministic fallback scripts under `scripts/workflow/`
3. tracked waiver IDs in the active `working-memory.md`

The enforcement scripts will share one core implementation in `scripts/workflow/workflow_guard.py`.

The repo will ship these public entry points:

- `preflight.sh`
- `audit-workflow.sh`
- `commit-check.sh`
- `ship-check.sh`

The hook path will help when the environment supports it, but the fallback scripts remain the authoritative contract.

The fallback layer also carries the stricter Workflow V2 contract:

- `T1` and `T2` plans must be structurally ready before broad implementation starts
- stale packets become blocking at the higher-risk commit and ship gates
- merge or completion gates must have explicit review and test evidence, not implied confidence
- `T1` can warn on missing release hygiene for maintainer-facing workflow changes while `T2` blocks on the same class of gap
- hook denials should route the owner back to the exact fallback command and first blocking artifact, not just say "no"

## Consequences

### Positive

- the workflow becomes enforceable without pretending every environment has the same hook support
- the same rule IDs work across hooks, scripts, reviews, and closeout docs
- `T0` stays light while `T1` and `T2` get clearer guardrails
- error messages can point to exact tracked artifacts and exact next commands

### Negative

- there is now another workflow surface to maintain
- hook behavior will still vary across Codex builds and operating systems
- matching home hooks may add extra output or extra actions in some environments
- some transitional slices may need explicit `--task-id` until task-packet use is fully normalized

## Alternatives Considered

### Hook-only enforcement

Rejected because the official docs still describe hooks as experimental and currently limited.

### CI-only enforcement

Rejected because the feedback loop is too late for planning and commit hygiene.

### Checklist-only enforcement

Rejected because the repo already showed that prose without cheap checks drifts over time.

## Rollout And Rollback

Rollout:

1. add the repo hook config
2. add the shared workflow guard and wrapper scripts
3. document the rules, rule IDs, and waiver format
4. add tests for rule presence and core behavior

Rollback:

- disable `codex_hooks` in `.codex/config.toml`
- remove `.codex/hooks.json`
- keep the fallback scripts if they still provide value, or remove the whole enforcement layer together if it proves too noisy

## Compatibility And Migration

- task packets and the top-level packet both remain supported
- the global install bridge remains unchanged in this phase
- hook support is optional; fallback scripts are the migration-safe path

## Owners

- Workflow V2 maintainers
