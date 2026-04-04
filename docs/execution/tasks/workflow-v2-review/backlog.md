# Backlog

This file is only for intentionally deferred work. It is not an active task board.

| Deferred item | Why deferred | Return trigger | Owner |
| --- | --- | --- | --- |
| Decide whether the top-level `docs/execution/*.md` compatibility fallback should later collapse into a thinner pointer surface | ADR-0010 intentionally keeps the fallback for safety in this branch instead of widening the slice into a removal project. | After the repo no longer depends on fallback-only local slices | workflow owner |
| Decide whether repo-kit `upgrade` should prune known stale managed workflow files instead of only refreshing the current managed set | This slice keeps `upgrade` small and safe by refreshing managed files without inventing a broader pruning or manifest-migration model. | After real repo-kit upgrades show that stale managed files are a practical maintenance problem | workflow owner |
