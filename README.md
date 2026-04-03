# Codex Global Flow

Codex Global Flow is a small workflow package for Codex.

It now has three practical paths:

- the trusted repo path for this repo itself
- the full global install compatibility bridge
- the BotBrigade skill bundle on its own

BotBrigade is the core workflow. The full package adds the always-on global guidance, helper-agent wiring, and managed install or uninstall flow around it.

Workflow V2 uses one canonical tier model:

- `T0`: small, reversible, low-blast-radius work
- `T1`: the default for multi-file, behavior, or tooling changes
- `T2`: workflow, install, config, architecture, migration, security, or high-blast-radius work

Within this repo, the canonical task record now lives in tracked files under [`docs/execution/`](docs/execution/) and [`docs/adr/`](docs/adr/). Local `.botbrigade/` notes are scratch only.

## Preferred In This Repo

If you are working inside this repo itself, the preferred path is now the trusted repo path, not a global install.

Use this order:

1. Trust the repo so `.codex/config.toml` loads.
2. Start from [`docs/codex-app-workflow.md`](docs/codex-app-workflow.md) and [`docs/worktree-protocol.md`](docs/worktree-protocol.md).
3. Use repo-scoped `.codex/` agents plus the repo-local BotBrigade skills.
4. Keep shared task continuity in tracked docs under [`docs/execution/`](docs/execution/).
5. Use the repo-owned bootstrap scripts under [`scripts/workflow/`](scripts/workflow/) when you open a fresh worktree.
6. Use [`docs/workflow-enforcement.md`](docs/workflow-enforcement.md) plus the fallback scripts there when hooks are unavailable.
7. Use [`docs/workflow-research-and-retro.md`](docs/workflow-research-and-retro.md) and [`docs/automation-recipes.md`](docs/automation-recipes.md) when the work needs current research or recurring audits.

That gives you the most faithful Workflow V2 experience with the least global setup.

## Install

### Prerequisites

- `python3`
- `git`
- a working Codex install

### Full Global Install

If you already downloaded or cloned the repo:

```bash
./scripts/install.sh --source "$(pwd)"
```

Skip the confirmation prompt:

```bash
./scripts/install.sh --source "$(pwd)" --yes
```

Dry run:

```bash
./scripts/install.sh --source "$(pwd)" --dry-run
```

Install from GitHub:

```bash
tmpdir="$(mktemp -d)" && \
git clone --depth=1 "https://github.com/klavss/codex-global-flow.git" "$tmpdir/codex-global-flow" && \
"$tmpdir/codex-global-flow/scripts/install.sh" --source "$tmpdir/codex-global-flow"
```

### Full Global Uninstall

After install, the managed repo copy contains the uninstaller:

```bash
"${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow/repo/scripts/uninstall.sh"
```

With auto-confirm:

```bash
"${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow/repo/scripts/uninstall.sh" --yes
```

### BotBrigade-Only Install

This profile installs only the BotBrigade skill bundle and aliases. It does not touch `~/.codex/AGENTS.md`, helper-agent files, or managed `~/.codex/config.toml` sections.

If you already downloaded or cloned the repo:

```bash
./scripts/install-botbrigade.sh --source "$(pwd)"
```

Skip the confirmation prompt:

```bash
./scripts/install-botbrigade.sh --source "$(pwd)" --yes
```

Dry run:

```bash
./scripts/install-botbrigade.sh --source "$(pwd)" --dry-run
```

Install from GitHub:

```bash
tmpdir="$(mktemp -d)" && \
git clone --depth=1 "https://github.com/klavss/codex-global-flow.git" "$tmpdir/codex-global-flow" && \
"$tmpdir/codex-global-flow/scripts/install-botbrigade.sh" --source "$tmpdir/codex-global-flow"
```

### BotBrigade-Only Uninstall

```bash
"${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow-botbrigade/repo/scripts/uninstall-botbrigade.sh"
```

With auto-confirm:

```bash
"${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow-botbrigade/repo/scripts/uninstall-botbrigade.sh" --yes
```

### Reinstall Or Update

Re-run the installer from a newer checkout:

```bash
./scripts/install.sh --source "$(pwd)"
```

That upgrade path now migrates older full installs from the legacy helper-name bridge to the canonical Workflow V2 helper names while keeping the existing backup and uninstall model.

For BotBrigade-only:

```bash
./scripts/install-botbrigade.sh --source "$(pwd)"
```

## Choose A Profile

Use the full global install when you want the whole system:

- a compatibility bridge for global `AGENTS.md` and helper config
- BotBrigade and companion skills
- managed backups and uninstall support

Use BotBrigade-only when you want the core workflow first:

- `botbrigade`
- `botbrigade-plan`
- `botbrigade-review`

That path is good for trying the workflow without taking over global Codex surfaces. It is lighter than the full install, so some clean-slate helper lanes may not be available unless your local Codex setup already provides them.

For this repo itself, prefer the trusted repo path before either install profile.

## Philosophy

The workflow is built around a few simple ideas:

- one owner in the write lane
- task tiers that scale the process up only when risk justifies it
- planning before coding on `T1` and `T2`
- read-only critique and review pressure at the right moments
- proof before forward motion
- explicit drift and re-plan rules
- honest closeout on docs, ADRs, rollout risk, and commit story

The goal is not ceremony. The goal is clearer decisions, cleaner slices, and fewer loose ends.

## Research, Retro, And Recurring Audits

Workflow V2 now has a small learning loop too:

- [`docs/workflow-research-and-retro.md`](docs/workflow-research-and-retro.md)
  - explicit research triggers and the retro rules for repeated misses
- [`docs/execution/templates/research-note.md`](docs/execution/templates/research-note.md)
  - short tracked note when current-source findings actually change the plan
- [`docs/automation-recipes.md`](docs/automation-recipes.md)
  - manual Codex app setup guidance plus prompt specs for recurring audits
- [`docs/workflow-dogfooding.md`](docs/workflow-dogfooding.md)
  - the simulation plan and current validation results

The rule is simple:

- research when the answer may have changed or carries real risk
- keep the note short
- only schedule recurring audits after the manual workflow is stable

## Workflow Summary

### Tiers

- `T0`
  - lightweight path for small, reversible work
- `T1`
  - accepted plan, challenge helpers, proof, and clean-slate review when helpers are available
- `T2`
  - everything from `T1`, plus architecture review, ADR discipline, rollback or reversibility planning, and stronger observability and rollout notes

### Gates

1. `Classify`
2. `Plan Acceptance`
3. `Challenge`
4. `Architecture` when triggered
5. `Execute Slice`
6. `Prove And Review`
7. `Merge And Completion`

### Roles

- one owner in the write lane
- read-only helper lanes for planning support, clean-slate challenge, docs research, QA review, architecture review, code review, and continuity checks
- `workflow steward` as a continuous-improvement role after the task, not a second owner during it

## Canonical Execution Docs

For `T1` and `T2` work, use tracked execution docs as the shared source of truth:

- top-level packet in [`docs/execution/`](docs/execution/)
  - acceptable for one active local non-trivial slice
- task packets in [`docs/execution/tasks/`](docs/execution/tasks/)
  - preferred for worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work
- ADRs under [`docs/adr/`](docs/adr/)
- optional research note in [`docs/execution/research-note.md`](docs/execution/research-note.md)
  - use when current-source findings change the plan, proof, ADR, or rollout

Use `.botbrigade/` only for local scratch. If a note matters to handoff, interruption recovery, or multi-agent continuity, copy it into the tracked execution docs.

`T0` tasks stay lightweight. Only create the execution docs that materially help proof, handoff, or recovery.

## Operational Modes

Use this quick rule:

- `Local`
  - best for `T0`, or one narrow `T1` slice in a clean checkout
- `Worktree`
  - best for `T1` or `T2` that needs isolation, a safer review story, or handoff
- `Automation-on-Worktree`
  - best for repeated or background writing work

The detailed protocol lives in [`docs/worktree-protocol.md`](docs/worktree-protocol.md).

## Progressive Enforcement

Workflow V2 now has a progressive enforcement layer.

- hook path
  - repo-scoped [`.codex/hooks.json`](.codex/hooks.json) when the current Codex build supports hooks
- fallback path
  - repo-owned scripts under [`scripts/workflow/`](scripts/workflow/)
- waiver path
  - explicit `Waiver ID: WF-*` entries in the active `working-memory.md`

Use these fallback commands directly when hooks are disabled, unavailable, or not trusted yet:

```bash
./scripts/workflow/preflight.sh
./scripts/workflow/audit-workflow.sh
./scripts/workflow/commit-check.sh
./scripts/workflow/ship-check.sh
```

The rule table and waiver format live in [`docs/workflow-enforcement.md`](docs/workflow-enforcement.md).

## Recurring Audits In The Codex App

When the manual workflow is stable, you can schedule recurring audits in the Codex app.

Recommended starting point:

- keep the first versions read-only
- use `Local` for simple audits
- use `Automation-on-Worktree` only when a recurring task may write files
- keep the prompts in [`docs/automation-recipes.md`](docs/automation-recipes.md) and dogfood them manually first

## How It Works

The workflow now has six main surfaces:

1. `AGENTS.md`
   The repo policy and gate rules.
2. `.codex/config.toml` and `.codex/agents/*.toml`
   The preferred repo-scoped Codex app wiring in a trusted clone.
3. `.agents/skills/*`
   The canonical BotBrigade skill bundle and companion aliases.
4. `scripts/workflow/*`
   Repo-owned bootstrap, task-packet, validation, enforcement, and repo-test helpers for worktrees and handoff-safe execution.
5. `.codex/hooks.json`
   The first-class hook path when the current Codex build supports hooks.
6. `package/codex-home/*`
   The temporary compatibility bridge used by the full global install path.

On a real non-trivial task, the expected flow is:

1. Classify the work as `T0`, `T1`, or `T2`.
2. Plan before implementation when the tier requires it.
3. Use challenge helpers and research triggers before coding on `T1` and `T2`.
4. Trigger architecture review when the task changes boundaries, workflow rules, install behavior, migrations, or shared control surfaces.
5. Implement in meaningful slices and record drift as `none`, `minor`, or `major`.
6. Prove changed behavior and review each meaningful slice before piling more on top.
7. Close with docs, ADRs, rollout notes, and remaining risk stated plainly.

## Codex App Workflow

Use the repo-scoped app path when you can:

- trust the repo so `.codex/config.toml` loads
- use `/status` or `/debug-config` when you want to confirm the active config layers
- use a worktree for `T2`, for parallel non-trivial work, or for background writing automation
- point Codex app local-environment setup at `./scripts/workflow/setup-worktree.sh`
- create a worktree task packet with `./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree`
- validate the checkout with `./scripts/workflow/validate-worktree.sh --task-id <task-id>`
- run `./scripts/workflow/preflight.sh --task-id <task-id>` before broad implementation in a worktree-backed non-trivial task
- rely on hooks when they are supported, but keep the fallback scripts handy for the same checks
- use `/plan` for Gate 1
- use `/review` and `/diff` at prove-and-review and merge gates
- use `/agent`, `/resume`, `/fork`, and `/compact` to manage helper lanes and long-running work

The detailed stage-to-agent mapping lives in [`docs/codex-app-workflow.md`](docs/codex-app-workflow.md).
The operational worktree rules live in [`docs/worktree-protocol.md`](docs/worktree-protocol.md).
The enforcement rules live in [`docs/workflow-enforcement.md`](docs/workflow-enforcement.md).

BotBrigade is the clearest demonstration of that workflow during development.

The full global package is now best understood as a compatibility bridge. It gives BotBrigade the same baseline rules and helper-agent support every session, even before you explicitly invoke a skill, but the repo-scoped `.codex/` path is the preferred model for this repo.

## Skill Surface

- `$botbrigade`
  End-to-end workflow for non-trivial software work.
- `$botbrigade-plan`
  Planning-only mode.
- `$botbrigade-review`
  Review-only mode.

## Where The Skills Live

The canonical install-source skills live under the hidden [`.agents/skills/`](.agents/skills/) directory because that matches the Codex install target shape.

Use [skills/README.md](skills/README.md) as the non-hidden entry point, then jump to the canonical files:

- [`.agents/skills/botbrigade/SKILL.md`](.agents/skills/botbrigade/SKILL.md)
- [`.agents/skills/botbrigade-plan/SKILL.md`](.agents/skills/botbrigade-plan/SKILL.md)
- [`.agents/skills/botbrigade-review/SKILL.md`](.agents/skills/botbrigade-review/SKILL.md)

## Install Footprint

Full global install compatibility bridge updates:

- `~/.codex/AGENTS.md`
- `~/.codex/config.toml`
- `~/.codex/agents/*.toml`
- `~/.agents/skills/botbrigade/`
- `~/.agents/skills/botbrigade-plan/`
- `~/.agents/skills/botbrigade-review/`

The full install bridge now wires in the same canonical Workflow V2 helper names used by the repo-scoped `.codex/agents/*.toml` set:

- `planner`
- `clean_slate_reviewer`
- `architecture_reviewer`
- `implementation_worker`
- `code_reviewer`
- `qa_reviewer`
- `docs_researcher`
- `context_keeper`
- `workflow_steward`

If you reinstall over an older full install, the installer migrates the managed helper tables and files to that canonical set. Any user-owned backups at the retired legacy helper paths are restored instead of being silently deleted.

Its managed state lives under:

```text
${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow/
```

BotBrigade-only updates:

- `~/.agents/skills/botbrigade/`
- `~/.agents/skills/botbrigade-plan/`
- `~/.agents/skills/botbrigade-review/`

Its managed state lives under:

```text
${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow-botbrigade/
```

## On Install Commands

The current commands are explicit by design: clone the repo, then run the local installer.

That is the honest shape of the project today.

A true one-line remote install would require either:

- a small hosted bootstrap script at a stable URL
- a published package with a maintained CLI entrypoint

## Development

Run the tests:

```bash
make test
```
