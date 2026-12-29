---
name: freezed-production-engineering
description: Model immutable Dart values and sealed unions with Freezed. Use for generated copyWith, equality, JSON discriminators, build_runner failures and compatible model migrations.
---

# Freezed models

## Check the model contract

- Prefer a plain class, record or native sealed type for trivial data. Use existing Freezed
  conventions where generated copying, equality, unions or serialization earn their cost.
- Inspect resolved `freezed`, `freezed_annotation` and JSON generator versions. Match part names
  to the library. For Freezed 3 factory-based models use an appropriate abstract or sealed
  declaration. Check the installed generator before porting older examples.
- Keep mutable collections out of immutable snapshots. Copy at ingress if callers retain a
  mutable reference. Check equality semantics for nested values. Avoid adding another equality
  implementation.
- Test omitted versus explicitly null fields in `copyWith`. Preserve validation across factories
  and copies. For methods requiring generated inheritance check private constructor
  requirements.

## Serialize only when needed

Use the generated part and a matching `fromJson` factory for a wire model. Preserve field names,
discriminator values, defaults and nested conversion behavior. Avoid coupling public formats to
renamed Dart constructors.
For unknown variants choose an explicit safe fallback or typed failure. Use exhaustive Dart
switches where supported.
See [union and JSON settings](references/02-unions-json-configuration.md) for custom
discriminators and converters.

Run the existing scoped generator workflow after source edits. Do not hand-edit generated files
or discard unrelated conflicts. For generator drift see [build
tooling](references/03-performance-build-tooling.md).
Verify a prior payload, a nullable update and a representative round trip. Check generated diffs
for accidental format changes.
