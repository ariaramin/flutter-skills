---
name: senior-mobile-architecture
description: Evaluate architecture across native Android, iOS or mixed mobile clients. Use for shared policy versus platform responsibilities, modular boundaries, offline synchronization and cross-platform migration trade-offs.
---

# Mobile architecture review

## Locate the decision

Map one capability from user action through presentation state, business rules, I/O and
recovery.
Identify what must agree across platforms and where OS behavior differs. Check release cadence,
installed-version compatibility and existing test seams.

- Keep invariants and protocol semantics consistent. Preserve native navigation, accessibility,
  lifecycle and permission behavior when sharing UI would obscure them.
- Use a simple feature boundary until independent ownership, release, reuse or test isolation
  justifies a module. Prefer a narrow adapter around a volatile SDK to an extra layer around
  each type.
- Name the owner and lifetime of state across recreation, backgrounding, termination and account
  switching. Distinguish restored UI from durable facts and server authority.
- For concurrent work define cancellation, ordering, retry safety and response freshness. For
  background sync account for OS scheduling limits, token expiry and interrupted writes.
- For offline use identify the source of truth, pending changes, conflict policy and
  compatibility with older clients. Preserve authorization and isolate cached data per account.
- Check that telemetry can diagnose a failure without exposing payloads. Consider latency,
  memory, energy and release complexity only where they change the choice.

## Decide and verify

Compare the current design with one smaller or safer alternative. Give concrete evidence,
migration cost, rollback and the test that distinguishes success.
For a shared protocol test both clients against the same contract plus one platform-specific
lifecycle failure.

Use [architecture styles](references/architecture-patterns.md) for an explicit pattern
comparison, [API evolution](references/networking-api-design.md) for client/server changes and
[provenance](references/source-traceability.md) for curriculum questions.
Do not attribute inferred recommendations to unavailable recordings or transcripts.
