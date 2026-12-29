---
name: flutter-memory-leak-engineering
description: Find and fix a Flutter memory leak, retained route or missing disposal. Use for heap retaining paths, repeated navigation growth, leaked controllers, listener ownership and leak_tracker diagnostics.
---

# Find the retaining owner

## Reproduce and classify

- Repeat the smallest create, use and remove cycle. Let transitions and pending cleanup finish.
  Compare live instances and retaining paths across cycles after comparable collection
  opportunities.
- Separate Dart heap growth from allocation churn, bounded caches and native images, textures or
  plugin memory. RSS remaining high after disposal alone cannot prove retention.
- For leak_tracker, `notDisposed` suggests a missing teardown, `notGCed` suggests a remaining
  reference after disposal and `gcedLate` indicates delayed collection. Verify instrumentation
  and the observation window. See [tracker behavior](references/01-tracker-foundations.md) for
  version differences.

## Repair ownership

1. Locate the creator, intended lifetime, current holder and last valid use. A consumer
   borrowing a controller removes its own listener and leaves disposal to the creator.
2. In State subscribe once, detach from the old dependency in `didUpdateWidget` or dependency
   change handling, then detach on dispose. Cancel timers and subscriptions, remove observers
   and overlay entries, and dispose owned animation controllers before the ticker provider.
3. Break long-lived references from singleton listeners, closures, stream callbacks and cache
   keys to routes, contexts or state. Bound retained collections. For mixed ownership see
   [resource lifetimes](references/02-ownership-lifetimes.md).
4. Stop producers before releasing their consumers. Cancel pending work where possible. Dispose
   late-created resources even when unmounted. A mounted guard protects UI access without
   releasing references.

## Verify the fix

Exercise replacement and removal, pump past teardown and repeat the original cycle. Check that
cleanup runs once and the next instance works.
Use existing leak tests when supported. For instrumentation or false positives see [test
diagnostics](references/03-testing-diagnostics-ci.md). Avoid broad ignores, forced GC in
production and claims of native cleanup based solely on Dart snapshots.
