---
name: flutter-image-picker-production-engineering
description: Pick or capture images and videos through Flutter image_picker. Use for XFile handling, Android lost results, platform picker permissions, cancellation and temporary media ownership.
---

# System media picker

## Select and recover

- Choose `pickImage`, `pickMultiImage`, `pickVideo` or supported mixed-media methods on the
  installed `ImagePicker`. A persistent custom preview needs a camera session instead.
- Launch from a user action and block overlapping requests. Treat null or an empty selection as
  cancellation. Handle platform errors separately and check mounted after awaiting.
- On Android handle `retrieveLostData()` at startup because the external activity can outlive
  the app process. Check recovered files and exception, associate results with the originating
  pending action and prevent duplicate processing. Check activity launch mode if every result is
  canceled.
- Prefer system photo selection to broad storage permissions. On iOS verify
  `NSPhotoLibraryUsageDescription`, `NSCameraUsageDescription` and microphone usage for video as
  applicable. Check metadata options, limited library access and HEIC on hardware.
- Confirm desktop camera delegate support, macOS entitlements and browser user-gesture
  requirements before promising capture. For platform-specific failures see [picker
  integration](references/02-platform-integrations.md).

## Handle XFile safely

Keep `XFile` until a consumer requires bytes or a real native path. A web path may be a blob
URL.
Validate actual size, supported type and decoded dimensions. Bound concurrent reads. Treat
picker quality and dimension limits as hints and validate final outputs.
Copy temporary camera media to owned storage before promising persistence. Strip unwanted
location metadata and clean up abandoned copies after use.

Test cancellation, denial, large input, replacement while awaiting and a real reopened file. For
Android recovery exercise activity destruction. For transcoding or privacy constraints see
[media processing](references/03-media-pipeline-performance-security.md).
