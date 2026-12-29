---
name: flutter-multi-environment
description: Configure Flutter development, staging or production variants. Use for native flavors, Xcode schemes, app identifiers, Dart defines, service configuration and preventing cross-environment releases.
---

# Environment selection

## Identify what varies

- Trace the existing invocation through entry point, build system and runtime configuration.
  Preserve working entry points. A Dart-only value needs no new native variant.
- Use build variants for install identity, native service files, branding, entitlements or
  signing. Use compile-time values such as `const String.fromEnvironment` for public Dart
  settings. Build mode controls compilation and is independent of deployment environment.
- Centralize parsing and validation at startup. Reject missing, unknown or contradictory release
  settings. Avoid fallback to production. Compiled defines, .env assets and bundled files are
  readable by users.

## Align the target

- Android: check flavor dimensions, application ID suffixes, source sets, signing certificates
  and variant-specific service files.
- Apple: align shared schemes and build configurations with bundle IDs, entitlements, service
  files, dependency configuration and archive actions.
- Check `appFlavor` availability for the selected build. For web and desktop verify actual tool
  support instead of relying on Android semantics. For native wiring see [flavors and
  schemes](references/platforms-and-native-integration.md).
- Keep endpoints, analytics, crash reporting, OAuth callbacks, associated domains, push
  configuration and storage scopes consistent. Avoid sending test activity to live services.
- Match IDE, local and CI invocations. Document the actual combination only when changing that
  contract. For CI drift see [build
  verification](references/workflow-ci-testing-performance.md).

Test the selected configuration and a rejected mismatch. For native changes inspect the built
artifact's ID, service project and public endpoint without printing credentials.
