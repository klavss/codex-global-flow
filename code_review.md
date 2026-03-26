# Code Review Policy

Review for project outcome, not just diff cleanliness.

## Always Check

- correctness and regression risk
- missing validation
- install or uninstall safety
- config preservation
- hidden coupling
- observability and rollback clarity
- documentation drift

## This Repo Specifically

- keep `Codex Global Flow` as the public package name and `BotBrigade` as the workflow name
- keep public role names and legacy aliases consistent with [workflow/compatibility.json](workflow/compatibility.json)
- do not let generated GitHub instructions become more authoritative than the source fragments
- keep code-review-relevant instruction files short and deterministic
- do not present draft packet contracts as frozen standards
- call out any installer behavior that could overwrite user state without a reversible backup
- call out any config merge logic that could silently drop user defaults

## Good Review Output

- findings first
- file references when possible
- what is verified vs inferred
- explicit residual risk when there are no hard findings
