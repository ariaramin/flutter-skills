---
name: flutter-firebase-core-engineering
description: Initialize Firebase Core in Flutter or diagnose wrong project, missing options and duplicate default app errors. Use for FlutterFire configuration, flavors and initialization across entry points.
---

# Firebase bootstrap

## Match the app identity

- Identify the target platform, entry point, flavor, application or bundle ID and Firebase
  project. Compare generated `firebase_options.dart` with platform configuration for that
  target.
- Reuse existing configuration when correct. Run FlutterFire configuration only for intended app
  registrations and inspect generated diffs. Do not create remote apps or change live projects
  without authorization.
- Client Firebase options identify a project. Keep privileged service credentials off clients
  and enforce backend access rules independently.

## Sequence startup

Initialize Flutter bindings before platform calls. Await
`Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform)` when using generated options, before accessing
dependent plugins.
Share one initialization future per intended app and isolate. Avoid racing startup from widget
builds or top-level singletons.
Use named secondary apps only for a real additional project and verify plugin support.

For background handlers initialize what that isolate needs. On unsupported targets disable the
dependent feature cleanly. Surface initial failure with a bounded retry or safe degraded screen.
Avoid blocking unrelated UI on optional services.

For duplicate-app errors, native file selection or multi-project setup see [Firebase bootstrap
diagnostics](references/production-guide.md).
Search only the relevant heading, such as `Duplicate Initialization` or `Apple Build Configurations`.
Verify a cold launch against the intended non-production project and check failure handling. Hot
reload cannot validate native configuration.
