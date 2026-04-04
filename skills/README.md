# Skills

This visible folder is only a non-hidden entry point.

The canonical skill files still live under [`.agents/skills/`](../.agents/skills/) because that matches the Codex install target shape.

In a trusted clone of this repo, [`.codex/config.toml`](../.codex/config.toml) now registers those same repo-local skills for the Codex app. That means you can use the skills here without doing a global install first.

Use this folder when you want a pointer without enabling hidden dot-directories in your file browser.

## Start Here

- [`.agents/skills/botbrigade/SKILL.md`](../.agents/skills/botbrigade/SKILL.md)
- [`.agents/skills/botbrigade-plan/SKILL.md`](../.agents/skills/botbrigade-plan/SKILL.md)
- [`.agents/skills/botbrigade-review/SKILL.md`](../.agents/skills/botbrigade-review/SKILL.md)

## Trying BotBrigade First

If you want the clearest demonstration of the workflow during development, start with [`.agents/skills/botbrigade/SKILL.md`](../.agents/skills/botbrigade/SKILL.md).

That shows the core protocol: tier selection, planning, critique, build slices, proof, review, and closeout.

If you want to install only the skill bundle from a local clone:

```bash
./scripts/install-botbrigade.sh --source "$(pwd)"
```

## Important Caveat

BotBrigade on its own is the core workflow, but the repo now adds the support it expects around it through repo-scoped Codex surfaces first:

- helper-agent definitions under [`.codex/agents/`](../.codex/agents/)
- workflow config under [`.codex/config.toml`](../.codex/config.toml)
- the global baseline rules in [AGENTS.md](../AGENTS.md)

The older full install path still exists under [package/codex-home/](../package/codex-home/) as a compatibility bridge. It matters most for users who want global defaults or who are not relying on trusted repo config yet, and it now installs the same canonical Workflow V2 helper names that the repo-local `.codex/agents/` surface uses.

So "BotBrigade only" is still a good first try, but for this repo itself the most faithful experience is the trusted clone plus repo-scoped `.codex/`.

If that trusted clone work will happen in a worktree, also use the repo’s operational docs:

- [docs/codex-app-workflow.md](../docs/codex-app-workflow.md)
- [docs/worktree-protocol.md](../docs/worktree-protocol.md)
- [docs/workflow-enforcement.md](../docs/workflow-enforcement.md)
- [docs/workflow-research-and-retro.md](../docs/workflow-research-and-retro.md)
- [docs/automation-recipes.md](../docs/automation-recipes.md)
