---
name: flutter-dart-package-engineering
description: Author or evolve a reusable Dart package or Flutter plugin. Use for public API compatibility, plugin registration, platform implementations, consumer testing, versioning and pub.dev release preparation.
metadata:
  category: mobile-development
  framework: flutter
  language: dart
  version: 1.0.0
  researched_on: '2026-10-25'
  validated_local_sdk: Flutter 3.47.6 stable / Dart 3.13.5
---

# Package and plugin authorship

## Set the public boundary

- Check current exports, consumer examples, supported SDK range, published versions and existing
  release policy. Keep a pure Dart package independent of Flutter where possible. Add a plugin
  only for a real platform bridge.
- Keep implementation under `lib/src` and export a small intentional API. Document errors,
  nullability, async completion, resource ownership and disposal. Preserve existing call sites
  and implementers.
- Check type parameters, constructor defaults, enum cases, added interface members and raised
  minimum SDKs for breakage. Deprecate with a migration path and choose a compatible version
  increment, including pre-1.0 conventions.
- Declare direct runtime dependencies and use development dependencies for tooling. Keep
  supported ranges grounded in tested versions. For difficult API changes see [public contract
  guidance](references/api-design-and-code-quality.md).

For a new package layout see [package types](references/package-structure-and-types.md).
For publication distinguish mandatory pub validation, scoring guidance and local conventions.
A library should let consumers resolve compatible dependency versions. Test lower bounds before
claiming support. Treat 1.0 as an API stability commitment.

## Native integrations

Match `flutter.plugin.platforms` to actual implementations. Check registration, generated
channels, argument validation, callback threading, attachment and teardown. Return a defined
unsupported result on other platforms.
Use federation only where independent implementations or release ownership justify it. See
[plugin setup](references/plugins-and-platforms.md) for platform interfaces and packaging.

When evolving a federated interface, a method with a default implementation can preserve
existing subclasses. Check classes using `implements` separately. Coordinate minimum compatible
versions and bump each package for its own API changes. Prioritize security fixes for affected
consumers.

For hot widget wrappers pass through stable children. Avoid recursive widget equality and
per-frame platform messages. Batch native work and measure in the example app. See [resource
costs](references/performance-and-resources.md) for channel overhead.

## Validate the consumer

Run an affected test through the exported API. Use an example app or native integration check
for registration and release loading.
For release preparation check version, changelog, README, license, examples and the package
contents from `dart pub publish --dry-run`. Inspect for secrets and accidental files.
Distinguish publish blockers from scoring recommendations. See [release
preparation](references/publishing-and-maintenance.md) for maintenance or compatibility changes.
Only publish or retract with explicit authorization.
