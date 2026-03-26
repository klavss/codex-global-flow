# Install Codex Global Flow

## Prerequisites

- `python3`
- `git`
- a working Codex install

## Local Install

If you already cloned this repo:

```bash
./scripts/install.sh --source "$(pwd)"
```

## Install From A Published Repo

Anyone can install it from a temporary clone of the public GitHub repo:

```bash
tmpdir="$(mktemp -d)" && \
git clone --depth=1 "https://github.com/klavss/codex-global-flow.git" "$tmpdir/codex-global-flow" && \
"$tmpdir/codex-global-flow/scripts/install.sh" --source "$tmpdir/codex-global-flow"
```

If you already use GitHub CLI, this works too:

```bash
tmpdir="$(mktemp -d)" && \
gh repo clone "klavss/codex-global-flow" "$tmpdir/codex-global-flow" && \
"$tmpdir/codex-global-flow/scripts/install.sh" --source "$tmpdir/codex-global-flow"
```

If you want to skip the confirmation prompt:

```bash
./scripts/install.sh --source "$(pwd)" --yes
```

## Dry Run

Use `--dry-run` to see the exact planned changes without mutating your environment:

```bash
./scripts/install.sh --source "$(pwd)" --dry-run
```

## What Gets Backed Up

If these targets already exist, the installer backs them up before replacing them:

- `~/.codex/AGENTS.md`
- `~/.codex/config.toml`
- `~/.codex/agents/*.toml`
- `~/.agents/skills/botbrigade/`
- `~/.agents/skills/botbrigade-plan/`
- `~/.agents/skills/botbrigade-review/`
- `~/.agents/skills/bb-plan/`
- `~/.agents/skills/bb-review/`

Backups and install state live under:

```text
${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow/
```

## What The Installer Preserves

The installer keeps personal runtime defaults already present in `~/.codex/config.toml`, including:

- `model`
- `model_reasoning_effort`
- `review_model`
- `personality`
- `approval_policy`
- `sandbox_mode`
- `web_search`
- existing sandbox-related blocks

It only takes ownership of:

- BotBrigade custom agent tables
- BotBrigade-managed MCP tables
- `features.multi_agent`

## Update Or Reinstall

Re-run the installer from a newer checkout:

```bash
./scripts/install.sh --source "$(pwd)"
```

If the current install was already managed by Codex Global Flow, the installer updates the managed repo copy and keeps the original backups for uninstall.

## Uninstall

After install, the managed repo copy contains the uninstaller:

```bash
"${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow/repo/scripts/uninstall.sh"
```

With auto-confirm:

```bash
"${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow/repo/scripts/uninstall.sh" --yes
```

The uninstaller:

- removes only Codex Global Flow-managed targets
- restores exact backups for replaced files when that is the safest outcome
- preserves post-install edits in `~/.codex/config.toml` outside the workflow-owned sections while restoring any original workflow-owned config that existed before install
- leaves unrelated files alone

## Troubleshooting

If install fails:

- run the installer again with `--dry-run`
- check whether an existing target is unexpectedly read-only
- check whether `python3` and `git` are available

If Codex does not pick up the new guidance:

- start a new Codex thread
- or restart Codex so it reloads the updated global files

If `XDG_DATA_HOME` changed since install:

- rerun uninstall with `--data-dir` pointing at the original install state directory
- or use the original `${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow/repo/scripts/uninstall.sh` path from the environment that was used during install

If you changed the managed repo directory manually:

- inspect `${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow/manifest.json`
- restore or remove the broken symlink target before rerunning install
