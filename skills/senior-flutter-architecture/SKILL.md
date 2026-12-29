---
name: senior-flutter-architecture
description: Review Flutter app architecture or design feature boundaries. Use when state ownership, dependency direction, navigation, modularization or offline data flow requires a structural decision across widgets and services.
---

# Flutter architecture decisions

## Trace a vertical slice

- Identify the concrete change pressure. Follow a route or interaction through widget state,
  business decisions, data access and the return path. Locate the authoritative value, mutation
  point, dependency construction and cleanup.
- Inspect one sibling feature and tests. Distinguish an observed defect from an unfamiliar
  convention. Prioritize data loss, authorization and ownership bugs before folder structure.
- Compare keeping the current design with the smallest change that contains the problem. Name
  the trade-off and what future evidence would justify more structure.

## Choose boundaries by responsibility

- Local transient interaction belongs in the widget. Share state when multiple consumers must
  agree. Model independent failure, retry and cancellation explicitly. For contested ownership
  see [state boundaries](references/state-management.md).
- Let a repository coordinate sources, isolate a remote contract or provide a useful test seam.
  Add mapping where representations differ. Extract a use case only for a coherent reusable
  policy or orchestration that no existing owner fits.
- Keep dependencies explicit. Use constructors for a short graph. Add scopes for session or
  feature lifetimes when actual sharing requires them. Avoid global access from domain
  decisions.
- Keep public destinations reconstructible from route data. Preserve back behavior and pending
  authenticated destinations. For nested navigation see [routing
  ownership](references/navigation-routing.md).
- For offline edits name the durable source, conflict rule and invalidation after account
  changes. See [offline synchronization](references/data-layer-offline-sync.md) when designing a
  queue.
- Start new apps feature-first. Split a package only for a real API, ownership, build or
  distribution boundary. Prefer composition to inheritance for independent variation.

## Review or migrate

For a review, cite the relevant location, failure scenario, impact and smallest corrective test.
For a migration protect the current contract, redirect one caller and keep a rollback path until
parity is verified.
Use [migration tactics](references/migration-refactoring.md) for multi-step replacement and
[source notes](references/source-traceability.md) only for attribution. Keep project
observations separate from source claims.
