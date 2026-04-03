# Codex Global Flow

Codex Global Flow is a small workflow package for Codex.

It has two entry points:

- the full global flow
- the BotBrigade skill bundle on its own

BotBrigade is the core workflow. The full package adds the always-on global guidance, helper-agent wiring, and managed install or uninstall flow around it.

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

For BotBrigade-only:

```bash
./scripts/install-botbrigade.sh --source "$(pwd)"
```

## Choose A Profile

Use the full global install when you want the whole system:

- global `AGENTS.md` baseline
- helper-agent definitions and workflow config
- BotBrigade and companion skills
- managed backups and uninstall support

Use BotBrigade-only when you want the core workflow first:

- `botbrigade`
- `botbrigade-plan`
- `botbrigade-review`

That path is good for trying the workflow without taking over global Codex surfaces.

## Philosophy

The workflow is built around a few simple ideas:

- one owner in the write lane
- planning before coding on non-trivial work
- read-only critique and review pressure at the right moments
- proof before forward motion
- honest closeout on docs, risk, release notes, and commit story

The goal is not ceremony. The goal is clearer decisions, cleaner slices, and fewer loose ends.

## How It Works

The full package has three layers:

1. `~/.codex/AGENTS.md`
   The always-on baseline rules.
2. `~/.codex/config.toml` and `~/.codex/agents/*.toml`
   The helper-agent wiring and managed workflow-owned config.
3. `~/.agents/skills/*`
   The BotBrigade skill bundle and companion aliases.

On a real non-trivial task, the expected flow is:

1. Ground the work in the actual repo state.
2. Plan before implementation.
3. Use critique and review lanes when the task is large enough to need them.
4. Implement in meaningful slices.
5. Prove changed behavior with the smallest useful tests.
6. Close with docs, release-history notes, and remaining risk stated plainly.

BotBrigade is the clearest demonstration of that workflow during development.

The full global package is broader, not fundamentally different. It gives BotBrigade the same baseline rules and helper-agent support every session, even before you explicitly invoke a skill.

## Skill Surface

- `$botbrigade`
  End-to-end workflow for non-trivial software work.
- `$botbrigade-plan`
  Planning-only mode.
- `$botbrigade-review`
  Review-only mode.

## Where The Skills Live

The canonical install-source skills live under the hidden [`.agents/skills/`](.agents/skills/) directory because that matches the Codex install target shape.

For easier browsing, the repo also exposes visible shortcuts under [skills/](skills/).

Start here if you just want to inspect the skills:

- [skills/botbrigade/](skills/botbrigade/)
- [skills/botbrigade-plan/](skills/botbrigade-plan/)
- [skills/botbrigade-review/](skills/botbrigade-review/)

## Install Footprint

Full global install updates:

- `~/.codex/AGENTS.md`
- `~/.codex/config.toml`
- `~/.codex/agents/*.toml`
- `~/.agents/skills/botbrigade/`
- `~/.agents/skills/botbrigade-plan/`
- `~/.agents/skills/botbrigade-review/`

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
