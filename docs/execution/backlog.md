# Backlog

This file is only for intentionally deferred work. It is not an active task board.

| Deferred item | Why deferred | Return trigger | Owner |
| --- | --- | --- | --- |
| Decide which recurring audits should stay optional and which should become strongly recommended defaults | Phase 6 adds the prompt pack, but not checked-in schedules or a default policy. | After two or three real dogfooded workflow slices | workflow owner |
| Decide whether the top-level `docs/execution/*.md` compatibility fallback should later collapse into a thinner pointer surface | ADR-0010 keeps the fallback for safety, but it is no longer a peer packet mode for new non-trivial work. | After the repo no longer depends on fallback-only local slices | workflow owner |
| Check in a real Codex local-environment config file once the official docs publish the generated filename or schema | Phase 4 intentionally avoids inventing a hidden `.codex` file contract. | When official Codex docs document the generated local-environment file shape | workflow owner |
