---
name: flutter-image-performance
description: Reduce Flutter image decode memory, slow image feeds and blurry or oversized assets. Use for decode dimensions, ImageCache behavior, precaching, thumbnails and image-provider identity.
---

# Image decode and display

## Identify the cost

Compare encoded bytes, source dimensions, intended logical bounds, device pixel ratio and
decoded dimensions.
An uncompressed RGBA frame alone costs roughly width × height × 4 bytes. Include multiple live
frames, animated images and GPU copies when diagnosing peak memory.

- Request a server thumbnail near the needed physical size when transfer dominates. Keep aspect
  ratio and allow for `BoxFit.cover` cropping or deliberate zoom.
- Give layout stable bounds. Use `cacheWidth`, `cacheHeight` or `ResizeImage` for suitable
  native decoders. Choose a dimension that avoids distortion and undersampling. Check web
  behavior separately since browser decoding may ignore hints.
- Bucket sizes for responsive layouts to limit duplicate provider keys. Preserve relevant
  authorization and content identity. Do not change URLs on every build to force refresh.

## Manage reuse

- Distinguish Flutter's in-memory `ImageCache` from HTTP, CDN and persistent file caches.
  Inspect live listeners and pending loads before raising cache limits. Evict the specific
  representation when content or account changes.
- Precache only likely next images with the same provider key and decode size. Stop scheduling
  on exit. Avoid retaining original files, decoded bytes and thumbnails simultaneously.
- Use lazy feed children, bounded placeholders and meaningful labels for informative images.
  Keep failed loads recoverable. Avoid exposing private image URLs in errors.

For provider keys, animated images or platform decoding differences see [image implementation
details](references/implementation-guide.md).
Compare the same feed cold and warm. Check physical sharpness, peak memory and fast scroll on
the affected target.
