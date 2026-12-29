---
name: flutter-expert-tips
description: Assess a Flutter tip, inherited snippet or Dart idiom for correctness on the current SDK. Use for modernization questions, obsolete advice and focused comparisons of alternative implementations.
---

# Evaluate a Flutter idiom

Start with the specific claim and its caller. Identify the SDK range, nullability, lifecycle and
observable behavior the example assumes.
Keep working code when a proposed rewrite changes only taste.

## Check the mechanism

- For a Dart shortcut compare evaluation order, lazy iteration, pattern exhaustiveness, null
  behavior and allocation. Avoid replacing a readable branch with an obscure extension.
- For context lookup identify the ancestor and dependency being registered. After an await check
  the same context is mounted. Never keep a short-lived context in a long-lived object.
- For subscriptions detach from the old source on replacement and dispose owned resources. A
  mounted check alone leaves background work running.
- For layout advice follow the constraints and parent data. For rebuild advice distinguish
  widget construction from layout and paint. Require a measured symptom before claiming a
  speedup.
- For a legacy API consult the resolved SDK's deprecation and replacement semantics. Preserve
  callers at the supported minimum. For copied tips check provenance before attributing claims.

## Decide

State whether the advice applies, needs adaptation or should be skipped. Show the smallest
relevant change and a counterexample or focused check, such as parent replacement, disposal
during an await or narrow width.

Use [modernization notes](references/modernization-and-legacy.md) for outdated samples, [stream
pitfalls](references/async-and-streams.md) for ordering questions, [context
lookup](references/widgets-and-context.md) for ancestry issues and [the source
map](references/source-map.md) for attribution.
