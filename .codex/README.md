# Codex Repo Setup

This folder owns the repo-scoped Codex app wiring for Workflow V2.

## What This Folder Owns

- [`config.toml`](config.toml)
  - repo-scoped Codex config that loads only in trusted clones
- [`agents/`](agents/)
  - the canonical helper-role definitions for this repo
- [`hooks.json`](hooks.json)
  - the repo hook path when the current Codex build supports hooks

This folder does not own the whole workflow contract.

- [`../AGENTS.md`](../AGENTS.md)
  - repo policy, tiers, proof expectations, and bridge posture
- [`../docs/codex-app-workflow.md`](../docs/codex-app-workflow.md)
  - detailed stage mapping, slash-command guidance, and migration notes
- [`../.agents/skills/`](../.agents/skills/)
  - canonical skill source
- [`../package/codex-home/`](../package/codex-home/)
  - installer-owned portable global base for the full-install path, not repo governance

## Trust First

Trust the repo so [config.toml](config.toml) and the custom agents under [agents/](agents/) can load.

Use `/status` if you want to confirm that the repo config is active. In surfaces that expose it, `/debug-config` can help troubleshoot config precedence.

This is the trusted repo path for Workflow V2 in this repository.

## Repo Kit Lifecycle

Use the repo workflow-kit lifecycle when you need to bootstrap, validate, or refresh the repo-level workflow surfaces themselves:

```bash
python3 scripts/package_manager.py init --repo /path/to/repo --source /path/to/codex-global-flow
python3 scripts/package_manager.py doctor
python3 scripts/package_manager.py upgrade --repo /path/to/repo --source /path/to/codex-global-flow
```

Important:

- `init` here bootstraps the repo workflow kit
- it does not create a task packet
- task packets still use `./scripts/workflow/init-task-packet.sh --task-id <task-id> ...`
- `doctor` checks the repo workflow contract and does not replace `preflight.sh` for a live task

## Quick Start In The Codex App

Local environments and actions are configured in the Codex app settings. The official docs say the generated local-environment config lives under `.codex/`, but they do not currently publish a stable generated filename.

Because of that, this repo treats the commands below as the canonical shared setup surface.

For non-trivial work:

```bash
./scripts/workflow/setup-worktree.sh
./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate
./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree
./scripts/workflow/validate-worktree.sh --task-id <task-id>
./scripts/workflow/preflight.sh --task-id <task-id>
```

That path bootstraps tracked task packets. Use those packets for new `T1` and `T2` slices even if you stay in `Local` mode. It does not create `.botbrigade/`, because scratch space is optional and non-canonical.

If the work stays on the worktree, create the branch there and use `codex/<task-id>`. Fresh Codex worktree threads start in detached HEAD by default.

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

## Helper-Lane Rule

Helper agents in `.codex/agents/` are explicit tools for the owner to invoke.

- They are not automatic background lanes.
- They do not replace the one-owner write lane.
- The detailed gate-to-agent mapping lives in [`../docs/codex-app-workflow.md`](../docs/codex-app-workflow.md).

## Read Next

- [`../docs/codex-app-workflow.md`](../docs/codex-app-workflow.md)
- [`../docs/worktree-protocol.md`](../docs/worktree-protocol.md)
- [`../docs/workflow-enforcement.md`](../docs/workflow-enforcement.md)
- [`../docs/workflow-research-and-retro.md`](../docs/workflow-research-and-retro.md)
- [`../docs/automation-recipes.md`](../docs/automation-recipes.md)
