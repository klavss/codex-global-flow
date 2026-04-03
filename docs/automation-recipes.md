# Codex Automation Recipes

Use this file when you want recurring Codex app audits for Workflow V2.

These are prompt specs and setup notes, not checked-in live automations.

## Manual First

Use the official Codex guidance here:

- stable workflows should be tested manually before scheduling them
- skills define the method
- automations define the schedule

So the repo rule is simple:

- run the workflow manually first
- only schedule it after the prompt is boringly reliable

## Manual Setup Checklist

Use this checklist when you create the automation in the Codex app:

1. Open the `Automations` tab.
2. Choose this repo as the project or workspace.
3. Copy the suggested automation name from the recipe.
4. Paste the prompt block exactly, then set the suggested cadence.
5. Choose the recommended mode:
   - default to `Local` for read-only audits
   - move to `Worktree` or `Automation-on-Worktree` only when the task may write
6. Expect findings-only output at first. If the same fix keeps repeating, turn it into a real workflow-maintenance slice instead of letting the automation keep nagging.

## Which Execution Mode To Use

| Mode | Best for | Default recommendation |
| --- | --- | --- |
| `Local` | read-only audits that only report findings | best default |
| `Worktree` | write-capable recurring tasks or any audit that may patch files | use when edits are allowed |
| `Automation-on-Worktree` | repeated writing work that must stay isolated from local work | use only after manual proof |

If the automation may write files, give it:

- its own task ID
- its own `codex/<task-id>` branch
- its own `docs/execution/tasks/<task-id>/` packet
- `preflight.sh` before broad edits
- `ship-check.sh` before a final push or PR

## Prompt Pack

### Weekly workflow health audit

- Goal: catch drift across workflow surfaces before it turns into confusion
- Suggested automation name: `Workflow health audit`
- Recommended mode: `Local`
- Suggested cadence: weekly
- Expected output: findings only, no edits

```text
Audit Workflow V2 health in this repo. Compare AGENTS.md, .agents/skills/botbrigade/**, .codex/**, docs/execution/**, docs/worktree-protocol.md, docs/workflow-enforcement.md, docs/codex-app-workflow.md, and tests. Look for stale phase references, conflicting rules, missing links, missing ADR references, broken packet assumptions, or docs that no longer match scripts. Return only actionable findings with file paths, why they matter, and the smallest useful follow-up slice. Do not edit files.
```

### ADR staleness audit

- Goal: detect ADRs that no longer match the live workflow contract
- Suggested automation name: `ADR staleness audit`
- Recommended mode: `Local`
- Suggested cadence: every two weeks
- Expected output: findings only, no edits

```text
Audit ADR freshness for Workflow V2. Compare docs/adr/** against AGENTS.md, docs/workflow-v2-design.md, docs/workflow-enforcement.md, docs/codex-app-workflow.md, .codex/**, and scripts/workflow/**. Flag ADRs that look stale, missing, superseded, or mismatched to the current contract. Return file paths, stale signals, and whether the smallest fix is 'update ADR', 'new ADR', or 'no action'. Do not edit files.
```

### Changelog and release hygiene audit

- Goal: catch shipped workflow changes that lack migration or release notes
- Suggested automation name: `Release hygiene audit`
- Recommended mode: `Local`
- Suggested cadence: weekly or before a release
- Expected output: findings only, no edits

```text
Audit release hygiene for recent workflow changes. Inspect docs/execution/release-rollout-note.md, README.md, docs/workflow-v2-design.md, docs/workflow-enforcement.md, docs/worktree-protocol.md, docs/codex-app-workflow.md, and any release-history surface in the repo. Look for maintainer-facing or user-facing workflow changes that need migration notes, rollout notes, or release-history updates. Return only findings with file paths and the smallest useful fix. Do not edit files.
```

### Agent-instruction drift audit

- Goal: keep repo policy, skills, and custom agents aligned
- Suggested automation name: `Instruction drift audit`
- Recommended mode: `Local`
- Suggested cadence: weekly
- Expected output: findings only, no edits

```text
Audit instruction drift across Workflow V2 control surfaces. Compare AGENTS.md, package/codex-home/config.workflow.toml, .agents/skills/botbrigade/**, .codex/agents/*.toml, .codex/README.md, docs/codex-app-workflow.md, and docs/workflow-research-and-retro.md. Flag contradictory guidance, missing role definitions, stale helper names, or mismatched gate behavior. Return only actionable findings with file paths, impact, and the smallest useful follow-up. Do not edit files.
```

### Template consistency audit

- Goal: keep templates, task-packet bootstrap, and integrity tests honest
- Suggested automation name: `Template consistency audit`
- Recommended mode: `Local`
- Suggested cadence: every two weeks
- Expected output: findings only, no edits

```text
Audit execution-template consistency. Compare docs/execution/README.md, docs/execution/templates/**, docs/execution/tasks/README.md, scripts/workflow/init-task-packet.sh, scripts/workflow/validate-worktree.sh, and tests/test_workflow_integrity.py. Look for files the bootstrap script forgets, template sections missing from tests, or docs that no longer match the packet contract. Return only actionable findings with file paths and the smallest useful fix. Do not edit files.
```

## Mixed Human Plus Automation Guidance

- Keep audits read-only unless a human explicitly wants the automation to patch docs.
- If a recurring audit starts proposing the same fix repeatedly, turn that pattern into a workflow-maintenance slice instead of letting the automation nag forever.
- If an automation needs to write, move it to a worktree and treat it like a non-trivial task.
- If local environments are incomplete or unavailable, keep the automation prompt read-only and rely on repo scripts plus tracked packets.
