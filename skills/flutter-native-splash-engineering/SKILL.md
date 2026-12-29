---
name: flutter-native-splash-engineering
description: Configure Flutter's native launch splash with flutter_native_splash. Use for pre-engine branding, Android 12 masking, light and dark variants or a flash before the first Flutter frame.
---

# Native splash handoff

## Isolate the visible phase

Capture a cold launch. Separate the OS launch surface, first Flutter frame and later loading UI.
Inspect the existing generator YAML, generated resources and startup owner. Keep unrelated
platforms and native customizations intact.

- Android before 12 uses launch resources. Android 12 and later use the system splash and masked
  icon with distinct branding constraints. Configure the relevant section separately and check
  night resources.
- On iOS inspect the launch storyboard and image assets. Use static launch content and check the
  intended build configuration.
- On web inspect the generated HTML, loading assets and actual bootstrap removal path. Check
  cached deployments.
- Align background color, image scale, system bars and light or dark appearance with the first
  Flutter surface. For flavor files or generated resource conflicts see [platform
  generation](references/production-guide.md).
  Search only the relevant heading, such as `iOS Asset Scaling` or `Web Generated Assets`.

## Release the first frame

Allow normal removal when the first frame is ready. Use `FlutterNativeSplash.preserve` only for
a short prerequisite with an initialized binding.
Give `remove()` one owner on both success and failure. Never hold the splash indefinitely for
network access. Show an accessible recovery screen for a failed startup.

Run the existing generator only for intended targets and review the resource changes. Verify
cold launch in affected modes, including slow or failed initialization. Measure actual startup
separately from the visual transition.
