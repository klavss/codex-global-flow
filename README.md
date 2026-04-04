# Codex Global Flow

Codex Global Flow is a small workflow package for Codex.

It now has three practical paths:

- the trusted repo path for this repo itself
- the full install with a portable global base
- the BotBrigade skill bundle on its own

BotBrigade is the core workflow. The full package adds a portable global base for `~/.codex`, optional helper-agent fallback wiring, and managed install or uninstall flow around it.

Workflow V2 uses one canonical tier model:

- `T0`: small, reversible, low-blast-radius work
- `T1`: the default for multi-file, behavior, or tooling changes
- `T2`: workflow, install, config, architecture, migration, security, or high-blast-radius work

Within this repo, the canonical task record for non-trivial work lives in task packets under [`docs/execution/tasks/`](docs/execution/tasks/) plus ADRs under [`docs/adr/`](docs/adr/). Top-level [`docs/execution/`](docs/execution/) remains only as a compatibility fallback. Local `.botbrigade/` notes are scratch only.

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

## Surface Status

Use this quick rule when you are deciding where a Workflow V2 change belongs:

| Surface | Status | Use it for |
| --- | --- | --- |
| `.codex/config.toml` | keep and author here | repo-scoped Codex app wiring in trusted clones |
| `.codex/agents/*.toml` | keep and author here | canonical helper-role definitions |
| `.agents/skills/*` | keep and author here | canonical skill bundle |
| `docs/codex-app-workflow.md` | keep and author here | detailed stage mapping, slash-command guidance, and migration notes |
| `package/codex-home/AGENTS.md` | keep and author here | portable global `AGENTS.md` content for the full install |
| `package/codex-home/agents/*.toml` | keep and author here | installer-owned portable helper files for the full install |
| `package/install-spec.json` | keep | installer manifest for the full global bridge |
| `package/codex-home/config.workflow.toml` | keep | installer-owned config fragment for the portable global base |
| older helper names like `plan_critic`, `reviewer`, `pr_explorer`, and `test_designer` | deprecated | reinstall migrates managed bridge state to canonical Workflow V2 names |

If you are unsure, default to the repo-scoped `.codex/` path and read [`package/codex-home/README.md`](package/codex-home/README.md) before changing the bridge.

## Two-Layer Model

Use this boundary when you decide whether a change belongs in the full install or in the repo workflow kit:

| Layer | Lives in | Use it for |
| --- | --- | --- |
| portable global base | `package/codex-home/` and installed `~/.codex/*` | reusable global defaults and helper fallback wiring that should make sense across repos |
| repo workflow kit | root `AGENTS.md`, repo `.codex/`, `docs/execution/`, `scripts/workflow/`, `docs/adr/` | repo-specific workflow governance, trusted-clone behavior, tracked execution memory, and workflow rules |

The full install should never export this repo's workflow packet paths or repo-only scripts into `~/.codex`.

## Repo Kit Lifecycle

Use these commands when you want to bootstrap or maintain the reusable Workflow V2 repo kit itself.

This lifecycle is intentionally separate from task-packet setup.

| Goal | Command | What it does not do |
| --- | --- | --- |
| bootstrap the repo workflow kit into a repo | `python3 scripts/package_manager.py init --repo /path/to/repo --source /path/to/codex-global-flow` | does not create a task packet |
| validate that repo workflow setup | `python3 scripts/package_manager.py doctor --repo /path/to/repo` | does not replace `preflight.sh` for a live task |
| refresh that repo workflow setup from a newer checkout | `python3 scripts/package_manager.py upgrade --repo /path/to/repo --source /path/to/codex-global-flow` | does not act like a user-global reinstall |

For this repo itself, the usual command is:

```bash
python3 scripts/package_manager.py doctor
```

When you want to bootstrap another repo from this checkout:

```bash
python3 scripts/package_manager.py init --repo /path/to/target-repo --source "$(pwd)"
```

When that repo already has the workflow kit and you want to refresh it from a newer checkout:

```bash
python3 scripts/package_manager.py upgrade --repo /path/to/target-repo --source "$(pwd)"
```

Important:

- `init` here means repo workflow bootstrap, not task-packet creation
- task packets are still the canonical non-trivial path
- per-task packet setup still uses `./scripts/workflow/init-task-packet.sh --task-id <task-id> ...`
- live task enforcement still uses `./scripts/workflow/preflight.sh` and `./scripts/workflow/ship-check.sh`

## Global Install Profiles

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

That upgrade path now migrates older full installs from both the legacy helper-name bridge and the newer repo-backed global bridge to the portable global base while keeping the existing backup and uninstall model.

For BotBrigade-only:

```bash
./scripts/install-botbrigade.sh --source "$(pwd)"
```

## Choose A Profile

Use the full global install when you want the whole system:

- a portable global `AGENTS.md` baseline and helper fallback wiring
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

| Tier | Use when | Before implementation starts | Before another slice continues | Before merge or completion |
| --- | --- | --- | --- | --- |
| `T0` | Small, reversible, low-blast-radius work | Keep the workflow lightweight. Only add the docs or proof that materially help. | Sanity-check the result before stacking more changes. | Make sure the closeout is honest. |
| `T1` | The default for multi-file, behavior, or tooling changes | Accepted plan, success criteria, evidence path, challenge helpers, and research or architecture triggers are explicit. | Drift is classified, the packet is current, and proof plus review say it is safe to keep building. | Final review and test evidence are current, with waivers written down if anything is bypassed. |
| `T2` | Workflow, install, config, architecture, migration, security, or high-blast-radius work | Everything from `T1`, plus ADR status, decision ownership, rollback or reversibility notes, observability signals, and stop conditions. | Everything from `T1`, plus reopen architecture when shared boundaries, contracts, rollout, or rollback assumptions move. | Review, test, ADR, and rollout notes are all current before ship or merge. |

### Gates

| Gate | What it decides | What must be true to pass |
| --- | --- | --- |
| `Gate 0 - Classify` | Which tier and operating mode fit the real risk | Tier, owner, packet location, and worktree choice are explicit. |
| `Gate 1 - Plan Acceptance` | Whether the task is ready for broad implementation | The plan is resumable, success criteria are concrete, evidence is named, and research, architecture, ADR, and rollback triggers are explicit. |
| `Gate 2 - Challenge` | Whether the framing survives clean-slate pressure | Clean-slate review runs when isolated helpers are available, or an explicit waiver records the fallback and reduced confidence. |
| `Gate 3 - Architecture` | Whether shared boundaries and control surfaces are understood | Triggered architecture review, ADR state, rejected options, compatibility limits, and rollback or observability concerns are recorded. |
| `Gate 4 - Execute Slice` | Whether the current slice can keep moving forward | The slice stays focused, drift is classified as `none`, `minor`, or `major`, and the packet says whether work can continue or must reopen a gate. |
| `Gate 5 - Prove And Review` | Whether the slice is safe to build on | Validation covers the happy path plus a meaningful edge, failure, or regression case, and review checks acceptance-to-evidence traceability. |
| `Gate 6 - Merge And Completion` | Whether the work is honestly ready to ship, merge, or stop | Final review, test evidence, ADR and rollout hygiene, waivers, and steward follow-up decisions are current. |

### Roles

| Role | Job |
| --- | --- |
| Owner | The one write lane. Owns the slice, the packet, drift calls, and the final in-flight decision. |
| `planner` | Helps shape a resumable plan without opening a second write lane. |
| `clean_slate_reviewer` | Challenges the framing before implementation locks in. |
| `docs_researcher` | Verifies current workflow, Codex, or tooling facts when they may have changed. |
| `qa_reviewer` | Checks proof quality, test levels, and failure coverage. |
| `architecture_reviewer` | Read-only boundary and control-surface reviewer for triggered architecture work. |
| `code_reviewer` | Clean-slate review at prove-and-review and merge gates. |
| `context_keeper` | Helps with handoff, resume, and stale-packet recovery. |
| `workflow_steward` | Post-task continuous-improvement lane. Not a second owner and not part of the normal in-flight write loop. |

## Breaking Changes

- The old `Quick / Standard / High-Risk` language is now a migration note only. The live workflow contract uses `T0 / T1 / T2`.
- `T1` and `T2` now require explicit milestone continuation decisions. You do not keep stacking slices until drift, proof, review, and reopen status are current.
- `T2` now treats ADRs, rollback ownership, reversibility limits, observability signals, and stop conditions as first-class planning inputs, not optional closeout notes.
- `architecture_reviewer` is now an explicit triggered role for boundary, workflow, install, migration, compatibility, and control-surface changes.
- `workflow_steward` is now an explicit post-task governance role for repeated misses, waivers, drift, or escaped defects.
- Gate bypasses now require tracked waivers. Silent gate-skipping is no longer part of the intended workflow.

## Canonical Execution Docs

For `T1` and `T2` work, use tracked execution docs as the shared source of truth:

- task packets in [`docs/execution/tasks/`](docs/execution/tasks/)
  - canonical active packet for non-trivial work
  - if the branch is `codex/<task-id>`, this packet is the active packet even before it is bootstrapped
- top-level packet in [`docs/execution/`](docs/execution/)
  - compatibility fallback only on non-task branches when no task packet is active
  - not a peer mode for new branch-backed `T1` or `T2` work
- `working-memory.md`
  - refresh whenever the gate, milestone, decisions, drift, blockers, waivers, or next steps change
- `plan.md`
  - refresh before broad implementation starts and whenever scope, proof, ADR path, rollback story, or affected surfaces change
- `test-report.md`
  - refresh after each meaningful validation run with commands, behavior matrix, evidence, and gaps
- `review-report.md`
  - refresh after each meaningful review gate or at closeout
- `backlog.md`
  - deferred items only; never use it as an active board
- `release-rollout-note.md`
  - refresh when workflow, install, migration, rollout, or maintainer-facing behavior changes
- ADRs under [`docs/adr/`](docs/adr/)
- optional research note in [`docs/execution/research-note.md`](docs/execution/research-note.md)
  - use when current-source findings change the plan, proof, ADR, or rollout

Use `.botbrigade/` only for local scratch. If a note matters to handoff, interruption recovery, or multi-agent continuity, copy it into the tracked execution docs.

Root [`CURRENT_WORK.md`](CURRENT_WORK.md) and [`BACKLOG.md`](BACKLOG.md) are compatibility pointers only. Do not put active task state there.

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

The workflow now has seven main surfaces:

1. `AGENTS.md`
   The repo policy and gate rules.
2. `.codex/config.toml` and `.codex/agents/*.toml`
   The preferred repo-scoped Codex app wiring in a trusted clone.
3. `.agents/skills/*`
   The canonical BotBrigade skill bundle and companion aliases.
4. `scripts/workflow/*`
   Repo-owned bootstrap, task-packet, validation, enforcement, and repo-test helpers for worktrees and handoff-safe execution.
5. `scripts/package_manager.py`
   Repo workflow-kit lifecycle commands for `init`, `doctor`, and `upgrade`, plus the separate global install profiles.
6. `.codex/hooks.json`
   The first-class hook path when the current Codex build supports hooks.
7. `package/codex-home/*`
   The installer-owned portable global base and compatibility bridge used by the full install path.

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
- use `/status` when you want to confirm the active config layers; in surfaces that expose it, `/debug-config` can help troubleshoot precedence
- use a worktree for `T2`, for parallel non-trivial work, or for background writing automation
- point Codex app local-environment setup at `./scripts/workflow/setup-worktree.sh`
- remember that fresh Codex worktrees start detached HEAD; if the task will stay there, use **Create branch here** and name it `codex/<task-id>`
- use `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate` when you want one combined packet-bootstrap and structural-validation command
- create a worktree task packet with `./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree`
- validate the checkout with `./scripts/workflow/validate-worktree.sh --task-id <task-id>`
- run `./scripts/workflow/preflight.sh --task-id <task-id>` before broad implementation in a worktree-backed non-trivial task
- add common actions in the Codex app settings when helpful; they show up in the top bar and run in the integrated terminal
- keep canonical task state in tracked docs because ignored files do not move with handoff
- rely on hooks when they are supported, but keep the fallback scripts handy for the same checks
- use `/plan` for Gate 1
- use `/review` and `/diff` at prove-and-review and merge gates
- use `/agent`, `/resume`, `/fork`, and `/compact` when your current Codex surface exposes them for helper lanes and long-running work

The detailed stage-to-agent mapping lives in [`docs/codex-app-workflow.md`](docs/codex-app-workflow.md).
The operational worktree rules live in [`docs/worktree-protocol.md`](docs/worktree-protocol.md).
The enforcement rules live in [`docs/workflow-enforcement.md`](docs/workflow-enforcement.md).

BotBrigade is the clearest demonstration of that workflow during development.

The full global package is now best understood as a portable global base plus a compatibility bridge. It gives BotBrigade the same reusable defaults and helper-agent support every session, even before you explicitly invoke a skill, but the repo-scoped `.codex/` path is the preferred model for this repo.

If you are updating the bridge, use [`package/codex-home/README.md`](package/codex-home/README.md) first so the bridge stays narrow and does not become a second authoring surface.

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

The full install now sources those `~/.codex` files from `package/codex-home/`. It does not install the repo root `AGENTS.md` or repo `.codex/agents/*.toml` into the user-global layer.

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
