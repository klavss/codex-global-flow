# ADR-0001: Workflow V1 Reset

## Status

Accepted

## Context

The repo had grown into multiple overlapping stories:

- repo-first trusted-clone use
- a full global install bridge
- a BotBrigade-only install
- top-level execution packet files plus task packets
- multiple workflow docs that explained similar things from slightly different angles
- helper roles and hook surfaces that added control points without enough unique value

That shape made the repo harder to trust, harder to maintain, and harder to resume from cleanly.

## Decision

Reset the repo to one repo-first Workflow V1 model.

Keep:

- `README.md` as a short quickstart
- `AGENTS.md` as strict repo policy
- `docs/workflow.md` as the only operator guide
- `docs/task-packets.md` as the only packet-memory guide
- task packets only under `docs/execution/tasks/<task-id>/`
- `docs/execution/templates/`
- `.codex/config.toml`
- only these helper roles:
  - `planner`
  - `clean_slate_reviewer`
  - `architecture_reviewer`
  - `code_reviewer`
  - `qa_reviewer`
  - `docs_researcher`
  - `context_keeper`
- only these workflow skills:
  - `botbrigade`
  - `botbrigade-plan`
  - `botbrigade-review`
- explicit script gates, centered on:
  - `setup-worktree.sh`
  - `init-task-packet.sh`
  - `validate-worktree.sh`
  - `preflight.sh`
  - `ship-check.sh`
  - `run-repo-tests.sh`
  - `workflow_guard.py`
- repo bootstrap only through `python3 scripts/workflow/repo_kit.py init|doctor`

Remove:

- the entire user-global install bridge
- duplicate and transitional workflow docs
- top-level fallback packet files
- old root shim files
- hook-first behavior and hook-specific files
- lower-value helper roles
- stale task packets and ADR history that no longer governs the live repo

## Consequences

Positive:

- one clear path for non-trivial work
- one canonical execution-memory model
- lower maintenance burden
- fewer stale references and fewer overlapping docs
- a smaller bootstrap contract that is easier to test

Negative:

- no graceful compatibility bridge for older global installs
- rollback depends on Git history instead of preserved shims
- historical rationale outside this ADR and the template ADRs is intentionally deleted

## Invariants

- keep one write lane
- keep task planning before broad implementation for non-trivial work
- keep clean-slate challenge pressure, code review, QA review, tests, and research triggers
- keep task packets strong enough to prevent drift across long work
- prefer explicit scripts over hook-only enforcement
