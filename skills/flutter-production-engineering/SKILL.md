---
name: flutter-production-engineering
description: Stabilize or refactor an existing Flutter feature that spans UI, asynchronous work and data boundaries. Use for cross-layer regressions, risky migrations or production reliability fixes.
metadata:
  category: mobile-development
  framework: flutter
  language: dart
  version: 1.1.0
  researched_on: '2026-10-16'
  validated_local_sdk: Flutter 3.47.6 stable / Dart 3.13.5
---

# Production feature repair

## Establish the failure

- Trace one user action from entry point to state change, side effect and rendered result.
  Identify the first contract violation. Check real SDK constraints and direct callers before
  changing an API.
- Capture a failing example or a characterization test. For a refactor preserve visible states,
  navigation, persisted formats, analytics semantics and error recovery. Separate intended
  behavior changes from mechanical moves.
- If the defect is local, stop at the owning widget or function. For a coupled feature extract
  one decision or external boundary with a clear owner. Keep existing state management and
  injection unless they cause the failure.

## Control partial outcomes

- Keep builds pure. Trigger work once per intent and give each controller, stream or timer a
  teardown path. On replacement detach old listeners. Check mounted for UI access and request
  identity for stale success and failure.
- For search use latest-result semantics. See [the search
  example](references/examples/latest_search.dart) when earlier futures can complete last. For
  writes serialize conflicting changes and reconcile uncertain outcomes before retry.
- Preserve server authorization, account isolation and privacy on cache hits, retries and
  logout. Avoid clearing good data on transient failure. Stage destructive schema changes with
  recovery for existing installs.
- Keep localized errors actionable. Retain form input, accessibility and RTL behavior on
  loading, failure and retry. For platform discrepancies check [adaptive
  behavior](references/platform-and-adaptive.md).
- Profile only an observed performance issue. Separate build, layout, raster, memory and I/O
  evidence before optimizing.

## Special cases

- For a blocked import measure parsing, transfer and state publication separately. On native
  compare a coarse isolate job with smaller batches. Flutter web's `compute` runs on the current
  event loop. Use bounded yielding or a compatible web worker, not `Isolate.run` on web. See
  [rendering and CPU](references/rendering-and-performance.md) for trace interpretation.
- On logout revoke access while preserving durable user documents and required recovery keys
  according to ownership. Never bundle server-only secrets.
- In a review identify each affected location and observable consequence. Separate
  version-dependent concerns from demonstrated failures.

## Finish the slice

Run a focused regression and the nearest affected caller check. Widen to migration fixtures,
integration tests or device checks when crossing those boundaries.
For staged replacement see [refactoring decisions](references/refactoring-and-review.md). For
uncertain test scope see [test selection](references/testing-strategy.md).
Report the fixed path, evidence and any remaining release risk.
