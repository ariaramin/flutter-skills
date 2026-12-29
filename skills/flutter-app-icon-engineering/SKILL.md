---
name: flutter-app-icon-engineering
description: Create or troubleshoot Flutter launcher icons and app identity assets. Use for adaptive Android layers, Apple asset catalogs, web manifests, desktop icons and flavor-specific generation.
---

# Launcher icons

## Find the source

Identify the target platforms and variants, authoritative artwork and existing generator or
native asset pipeline.
Keep notification icons, splash artwork and launcher icons separate. Preserve unaffected flavors
and custom native files.
Use the installed `flutter_launcher_icons` configuration when it covers the request. Check
supported keys before adding a generator or copying a version-specific example.

## Prepare each target

- Android needs legacy mipmaps plus adaptive foreground and background where supported. Keep
  essential artwork within the central 66 dp safe circle on the 108 dp canvas. Check monochrome
  themed icons and both manifest icon attributes where used.
- Apple targets use named asset catalogs. Check the selected build setting, Contents.json
  entries and required store artwork. Use an opaque standard iOS source and verify
  target-specific dark or tinted variants separately. Avoid baked-in corner masks.
- Web needs matching favicon, manifest paths, dimensions and maskable safe area. Check install
  behavior and cached metadata.
- On desktop check the actual resource bundle, Windows multi-resolution ICO or Linux desktop
  integration. For target paths and generation details see [platform
  assets](references/platform-implementation.md).

Inspect the generated diff for unrelated overwrites. Verify an installed icon at small size,
launcher masking, contrast and the intended variant. Distinguish stale launcher cache from a
wrong packaged resource before regenerating.
