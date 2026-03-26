# Draft Packet Envelopes

These packet contracts are `draft v0` companion summaries.

They are here to make BotBrigade handoffs less fuzzy while the public package is being dogfooded.
They are not final standards, and they do not replace the fuller artifacts BotBrigade still expects.

## Why Drafts

- we want structure now
- we do not want to pretend the shapes are finished
- we can tighten them after more real runs
- we want concise summaries without stripping out important context

## Current Packets

- `plan.packet.v0.schema.json`
- `review.packet.v0.schema.json`
- `test.packet.v0.schema.json`
- `final.packet.v0.schema.json`

Examples live in `workflow/contracts/examples/`.
Invalid fixtures for tests live in `tests/fixtures/invalid/`.
Supported validation behavior is documented in `workflow/contracts/json-schema-subset.md`.
