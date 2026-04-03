# Skills

This visible folder exists for easier browsing.

The canonical skill files still live under [`.agents/skills/`](../.agents/skills/) because that matches the Codex install target shape.

Use this folder when you want to quickly inspect BotBrigade without enabling hidden dot-directories in your file browser.

## Start Here

- [botbrigade/](botbrigade/)
- [botbrigade-plan/](botbrigade-plan/)
- [botbrigade-review/](botbrigade-review/)

## Trying BotBrigade First

If you want the clearest demonstration of the workflow during development, start with [botbrigade/SKILL.md](botbrigade/SKILL.md).

That shows the core protocol: planning, critique, build slices, proof, review, and closeout.

If you want to install only the skill bundle from a local clone:

```bash
./scripts/install-botbrigade.sh --source "$(pwd)"
```

## Important Caveat

BotBrigade on its own is the core workflow, but the full package adds the support it expects around it:

- helper-agent definitions under [package/codex-home/agents/](../package/codex-home/agents/)
- workflow config under [package/codex-home/config.workflow.toml](../package/codex-home/config.workflow.toml)
- the global baseline rules in [AGENTS.md](../AGENTS.md)

So "BotBrigade only" is a good first try, but the full install gives the most faithful experience.
