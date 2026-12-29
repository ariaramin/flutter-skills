---
name: flutter-plugin-style-architecture
description: Design a compiled-in Flutter extension system for independently contributed features. Use for capability registration, host contracts, plugin dependencies, startup order and reversible feature teardown.
---

# Compiled-in feature plugins

Use a plain list, callback or constructor when there is one extension point and no lifecycle.
Introduce a registry when independent contributors must supply capabilities through a stable
host API.
For native plugin packaging use the platform registration contract instead.

## Assemble explicitly

- Give the host a small contract for contributed routes, commands or services. Keep
  implementations out of the contract package and let the app select them at the composition
  root.
- Make registration reachable in AOT builds. Use explicit imports and typed factories. Avoid
  runtime class discovery and assumptions about loading arbitrary executable code.
- Validate unique IDs, route collisions, required capabilities and cycles before starting
  anything. Keep dependency order deterministic and define which plugins are optional.
- Scope access to what a plugin needs. A registration interface does not sandbox native code.
  Enforce authorization at each protected operation.
- Keep construction cheap. Await prerequisites before dependent initialization. If a plugin
  fails, unwind initialized resources in reverse order and expose a recoverable degraded state
  for optional features.
- On removal stop new work, cancel subscriptions and pending requests, unregister routes or
  handlers and drain owned resources. Make repeated disposal safe. Ignore completions from a
  previous instance.

## Verify the host contract

Use a fake contribution to test duplicate IDs, a missing dependency and partial startup failure.
Test that re-registration leaves one listener and one route.
For multi-plugin assembly see [the host example](references/reference-implementation.md). For
teardown races see [async cleanup](references/research-async-cleanup.md). For platform
registration differences see [native integration](references/research-platforms.md).
