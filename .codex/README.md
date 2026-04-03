# Codex Repo Setup

This repo uses trusted repo-scoped Codex surfaces.

## Trust First

Trust the repo so [config.toml](config.toml) and the custom agents under [agents/](agents/) can load.

## Recommended Worktree Setup

The official Codex docs say local environments can run setup scripts automatically for new worktrees and store their generated config somewhere inside `.codex/`.

The current published docs do not name that generated filename, so this repo ships the exact scripts and commands instead of guessing the hidden config shape.

Recommended setup script in the Codex app:

```bash
./scripts/workflow/setup-worktree.sh
```

Recommended actions in the Codex app:

```bash
./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree
./scripts/workflow/validate-worktree.sh --task-id <task-id>
./scripts/workflow/run-repo-tests.sh
```

## Progressive Enforcement

When the repo is trusted and the Codex build supports hooks, this repo also uses [`hooks.json`](hooks.json).

That hook path can:

- remind the owner to run preflight when a non-trivial task starts without a ready packet
- deny Bash `git commit` when the non-trivial commit check fails
- deny Bash `git push`, `git merge`, or `gh pr create` when the final ship check fails
- block the stop hook when the task looks ready to close but the ship gate still has blocking gaps

Hooks are helpful, but they are not the only control path.

Use these repo scripts as the deterministic fallback:

```bash
./scripts/workflow/preflight.sh
./scripts/workflow/audit-workflow.sh
./scripts/workflow/commit-check.sh
./scripts/workflow/ship-check.sh
```

For the full operating rules, use:

- [`../docs/codex-app-workflow.md`](../docs/codex-app-workflow.md)
- [`../docs/worktree-protocol.md`](../docs/worktree-protocol.md)
- [`../docs/workflow-enforcement.md`](../docs/workflow-enforcement.md)
- [`../docs/workflow-research-and-retro.md`](../docs/workflow-research-and-retro.md)
- [`../docs/automation-recipes.md`](../docs/automation-recipes.md)
