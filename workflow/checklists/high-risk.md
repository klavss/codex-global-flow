# High-Risk Planning Checklist

Use this when a task touches risky product, infra, or workflow behavior.

## Safety

- could prompt injection or untrusted content influence decisions?
- are sensitive reads or writes involved?
- do tool approvals or sandbox limits need to stay strict?

## Observability

- what would tell us this change broke in production?
- what errors, traces, or release tags should exist?
- what remains hard to diagnose after ship?

## Rollout

- can the change be feature-flagged or canaried?
- what is the rollback path?
- who owns rollback if the change fails?

## Compatibility

- does this change affect contracts, clients, schemas, or downstream consumers?
- if yes, what is the compatibility story?
