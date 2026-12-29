---
name: dart-flutter-equatable-engineering
description: Define value equality using Equatable or EquatableMixin in Dart. Use when Bloc emissions, selectors, tests, sets or map keys behave unexpectedly because of props or mutation.
---

# Value equality

## Determine what equal means

Identify the consumer before editing `props`. Two values may be the same entity by ID but
different snapshots for rendering.
Keep identity semantics for live controllers and resources. Reuse existing record, generated or
manual equality where it already matches.

- For Equatable include every property that distinguishes observable values. Keep order stable.
  Use `List<Object?>` for nullable elements. Include inherited state via `...super.props` when
  extending that contract.
- Runtime type participates in Equatable equality. Check subclasses explicitly. Avoid overriding
  equality independently of hashCode.
- Keep the entire compared graph stable. A final list can still mutate. Copy mutable inputs and
  replace changed collections and elements. An unmodifiable view alone may still reflect an
  external mutation.
- Avoid mutable keys, time-dependent getters and freshly computed large graphs in `props`. For
  collection and hash behavior see [equality modeling](references/01-equality-modeling.md).

## Diagnose missed updates

Compare the previous and candidate states at the emission point and then the selected value.
Check `copyWith` for nullable clearing and retained collection references. Avoid random
timestamps to force an emission. Route repeatable effects through their intended event path.
Keep secrets out of `stringify` and debug output. For Bloc suppression or diagnostics see [state
equality](references/02-bloc-state-and-stringify.md).

Test equal independently created values, a change in each material field, matching hashes for
equal values and the observed consumer behavior. Include a mutation attempt on source data when
relevant.
