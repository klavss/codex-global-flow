# Codex Global Flow

Codex Global Flow is a public, installable workflow kit for Codex users who want a stronger end-to-end engineering system without giving up Codex as the main coding surface.

Inside the package, **BotBrigade** is the main mission workflow:

- one owner in the write lane
- explicit planning and review gates
- fresh read-only helper agents for critique and review
- real validation before forward motion
- honest release and residual-risk calls

## Why This Exists

Codex is excellent at implementation and judgment-heavy work. What many teams still lack is a reusable operating system around it:

- stronger intake and readiness checks
- cleaner plan and review handoffs
- consistent review behavior
- safer install and rollback behavior
- better public documentation for how the workflow works

Codex Global Flow packages those pieces so they can be reused across many repositories.

## How It Works

The framework has four main layers:

1. `~/.codex/AGENTS.md`
   This is the always-on global guidance Codex reads before repo-local instructions.
2. `~/.codex/config.toml` plus `~/.codex/agents/*.toml`
   This enables the BotBrigade helper agents and the minimum feature flags they need.
3. `~/.agents/skills/*`
   This installs the main `botbrigade` skill and its companion skills.
4. Repo-local docs and checks
   This repo also ships review guidance, packet drafts, generated GitHub instructions, and validation tooling.

## Role Glossary

These are the public role names used in docs and examples:

- `Lead`: owns the run from intake to closeout
- `Planner`: turns the task into an executable plan
- `Plan Reviewer`: attacks the framing and the plan before implementation
- `Builder`: writes production code in meaningful slices
- `Validator`: proves the slice with tests or explicit validation
- `Reviewer`: audits correctness, regressions, and incompleteness
- `Documenter`: aligns docs, changelog, and release notes with reality
- `Finaliser`: makes the final ship-or-hold call

Legacy BotBrigade role words are still accepted as compatibility aliases. See [docs/migration-and-compatibility.md](docs/migration-and-compatibility.md).

## Skill Surface

- `$botbrigade`
  Main end-to-end workflow for non-trivial software work.
- `$botbrigade-plan`
  Planning-only BotBrigade run that stops before implementation.
- `$botbrigade-review`
  Review-only BotBrigade run for a diff, branch, plan, docs set, or finished change.

Compatibility aliases are also installed:

- `$bb-plan`
- `$bb-review`

## Install

From a local checkout:

```bash
./scripts/install.sh --source "$(pwd)"
```

For the public GitHub repo, the same install path works from a temporary clone:

```bash
tmpdir="$(mktemp -d)" && \
git clone --depth=1 "https://github.com/klavss/codex-global-flow.git" "$tmpdir/codex-global-flow" && \
"$tmpdir/codex-global-flow/scripts/install.sh" --source "$tmpdir/codex-global-flow"
```

If you prefer GitHub CLI, you can clone the same repo with:

```bash
tmpdir="$(mktemp -d)" && \
gh repo clone "klavss/codex-global-flow" "$tmpdir/codex-global-flow" && \
"$tmpdir/codex-global-flow/scripts/install.sh" --source "$tmpdir/codex-global-flow"
```

Uninstall:

```bash
"${XDG_DATA_HOME:-$HOME/.local/share}/codex-global-flow/repo/scripts/uninstall.sh"
```

If you changed `XDG_DATA_HOME` since install, use the original data dir or pass `--data-dir` to the uninstaller.

Full install details live in [INSTALL.md](INSTALL.md).

Before wider public rollout:

- add the license you want to publish under
- test install and uninstall once from a fresh temp environment

## What Install Changes

The installer does a managed takeover with backups and uninstall support.

It installs or updates:

- `~/.codex/AGENTS.md`
- `~/.codex/config.toml`
- `~/.codex/agents/*.toml`
- `~/.agents/skills/botbrigade/`
- `~/.agents/skills/botbrigade-plan/`
- `~/.agents/skills/botbrigade-review/`
- compatibility aliases for `bb-plan` and `bb-review`

It preserves existing personal defaults in `~/.codex/config.toml`, such as model choice, reasoning effort, approval policy, sandbox mode, and web search.

## What This Package Does Not Install

The package deliberately does not pretend external services are already configured.

These still need real setup in your own environment:

- Sentry
- OpenTelemetry exporters or collectors
- LaunchDarkly or Statsig
- CodeRabbit or GitHub Copilot review
- Codex automations

## Repo Layout

- [AGENTS.md](AGENTS.md): repo-specific contributor guidance for this repo
- [INSTALL.md](INSTALL.md): install and uninstall guide
- [code_review.md](code_review.md): stable review checklist for this package
- [docs/](docs): public architecture, roadmap, compatibility, and support docs
- [docs/publishing-checklist.md](docs/publishing-checklist.md): final steps before the first public push
- [package/](package): installed Codex home assets and install spec
- [workflow/](workflow): checklists, packet drafts, compatibility data, and instruction fragments
- [.agents/skills/](.agents/skills): canonical BotBrigade skill bundle and companion skills
- [scripts/](scripts): installer, generator, and validation tooling
- [tests/](tests): unit and fake-home integration tests

## Quick Start

1. Read [INSTALL.md](INSTALL.md) if you want to install the package.
2. Read [docs/migration-and-compatibility.md](docs/migration-and-compatibility.md) if you already know the older BotBrigade naming.
3. Run `make validate` before calling the repo healthy.
4. Regenerate GitHub instruction files with `make generate` after changing source fragments.
