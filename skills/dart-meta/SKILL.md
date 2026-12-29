---
name: dart-meta
description: Choose or audit package:meta annotations in Dart or Flutter. Use for analyzer-enforced visibility, inheritance, immutability, required result handling, lifecycle contracts and API deprecation.
---

# Dart metadata

## Choose the enforcement mechanism

Check the supported Dart language version, resolved `meta`, analyzer options and downstream
consumers.
Prefer language enforcement where it expresses the contract. Library privacy, required named
parameters, sealed hierarchies and class modifiers have different reach from analyzer hints.

| Intent | Decision |
| --- | --- |
| Hide implementation | Use library privacy and curated exports. Consider `@internal` for package-internal cooperation |
| Subclass-only use | Check `@protected` access rules and the intended receiver |
| Test seam | Use `@visibleForTesting` only for a real test need. It cannot grant private access |
| Stable state | `@immutable` checks final fields including inherited fields. Protect mutable contents separately |
| Base lifecycle obligation | Use `@mustCallSuper` when the base performs necessary work. Specify ordering in the contract |
| Important return value | Use `@useResult` when ignoring the result loses work or ownership |
| Retirement | Use `@Deprecated` with the replacement and migration guidance |

## Preserve compatibility

- Check the annotation's allowed target and inheritance in the installed version. New
  restrictions can break consumers' analysis. For subclass obligations see [inheritance
  constraints](references/inheritance-modern-dart.md).
- Keep production imports available to consumers. Avoid adding an annotation library solely for
  decoration. Ordinary analyzer hints cannot enforce security, runtime behavior or a performance
  improvement.
- For specialized tooling, compiler hints or unusual combinations verify the actual analyzer or
  compiler effect in [the annotation catalog](references/api-catalog.md) and pinned SDK.

Analyze one intended use and one prohibited use, including a separate library or package when
visibility matters. Verify that the expected diagnostic is active.
