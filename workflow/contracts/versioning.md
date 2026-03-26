# Packet Versioning

## Current State

- version: `v0`
- stability: draft

## Rules

- add new fields in a backward-compatible way when possible
- do not silently change the meaning of an existing field
- when a packet shape changes materially, add a new version
- keep examples for every supported version
- do not call a version stable until it survives several real runs
