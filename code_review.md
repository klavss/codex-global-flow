# Code Review Policy

Review for project outcome, not just diff cleanliness.

## Always Check

- correctness and regression risk
- missing validation
- hidden coupling
- observability gaps
- rollout or rollback hazards
- documentation drift

## This Repo Specifically

- keep the repo-local overlay clearly separate from upstream BotBrigade truth
- do not let generated GitHub instructions become more authoritative than the source fragments
- keep code-review-relevant instructions within the first 4,000 characters of any custom instruction file
- do not present draft packet contracts as frozen standards
- call out any placeholder that looks wired when it is not

## Good Review Output

- findings first
- file references when possible
- what is verified vs inferred
- explicit residual risk when there are no hard findings
