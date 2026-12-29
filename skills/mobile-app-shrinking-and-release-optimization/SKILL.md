---
name: mobile-app-shrinking-and-release-optimization
description: Reduce mobile release size or resolve a shrinker regression. Use for Android R8 rules, missing resources, reflection and JNI failures, native symbols, ABI delivery or Apple linker behavior.
---

# Release size and shrinking

## Compare the same product

Measure one release variant, target ABI, channel and feature set. Keep download size, installed
footprint, universal archives and per-device delivery distinct.
Use artifact analysis to identify Dart code, native libraries, assets, fonts, resources and
dependency changes before altering build settings.

## Fix the measured contributor

- Prefer removing confirmed unused resources, duplicate assets or an unnecessary dependency.
  Check generated references, dynamic asset names and localization before deleting anything.
- Android app bundles enable split delivery. Inspect delivered splits and their native
  libraries. Distinguish R8 code removal and renaming from resource shrinking and Flutter tree
  shaking.
- For release-only crashes retrace with the exact mapping. Identify reflection, serialization,
  JNI or dynamically loaded resources. Check merged consumer rules. Preserve only the required
  class, name, constructor, member or attribute. Avoid package-wide keep rules and blanket
  warning suppression.
- For conditional rules and optimization flags see [R8 diagnostics](references/android-r8.md).
  Do not rely on historical Flutter shrink switches without checking the installed toolchain.
- For Apple check dead stripping, architectures, embedded frameworks, dynamic registration and
  dSYMs. For platform delivery differences see [native size analysis](references/platforms.md).
- Retain matching Dart split debug info, R8 mappings and native symbols privately. Obfuscation
  does not guarantee smaller output or protect client secrets.

For Android libraries ship narrow consumer rules and test them in a minified consuming
application. Kotlin/Native and Apple linking need a separate check of interop, exports and
framework slices. For Flutter compare size analysis output with the actual device download
before considering deferred delivery.

Rebuild only the affected variant. Recheck the original path in a signed or representative
release and compare like-for-like size. Exercise dynamic integrations and verify crash decoding
before accepting savings.
