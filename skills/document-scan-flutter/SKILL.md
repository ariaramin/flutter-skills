---
name: document-scan-flutter
description: Use document_scan for headless document edge detection, editable corners, perspective correction, filters, live frame analysis and PDF assembly in Flutter when the app owns capture and UI.
---

# Headless document scanning

## Input boundary

- `document_scan` supplies detection and processing. The host owns camera, permissions, image
  import, review and saving. For an existing file, skip camera setup entirely.
- Check the locked plugin and native build files. Version 0.3.1 declares Android minSdk 24 and
  iOS 13. Check native detection availability on other targets separately from Dart processing.
- Prefer `ScanInput.file(path)` for a readable encoded still. In 0.3.1 `ScanInput.bytes`
  requires width and height, and the processor decodes encoded image bytes. Never pass arbitrary raw camera planes as a
  JPEG.
- For live capture choose `ScanInput.bgraFrame` or `.yuvFrame` matching the actual format.
  Preserve plane order, row and pixel strides, dimensions and clockwise rotation. Copy borrowed
  buffers if retained beyond the callback.

## Still image

```dart
final scanner = DocumentScanner();
final input = ScanInput.file(path);
final corners = await scanner.detectCorners(input);
if (corners == null) return null;
return scanner.scan(input, corners: corners, filter: ScanFilter.none);
```

Use the one-call `scan(input)` when no preview or correction is needed.
In 0.3.1 this uses lenient detection, enhancement and PNG output.
Set filter and format deliberately for faint handwriting, stamps or color evidence.

- For review, start with balanced detection. In 0.3.1 corners are normalized to 0…1 in the
  upright image. Preserve top-left, top-right, bottom-right, bottom-left order. Check EXIF rotation
  before adding a second transform.
  Invert preview rotation, mirroring, fit and cropping when mapping edited points back. Reject
  crossed or degenerate quadrilaterals.
- Pass confirmed corners to `scan` or `DocumentProcessor.crop` so a second detection cannot
  silently replace the edit. Re-detect on the original still when live geometry differs.
- Treat a null result as a recoverable miss. Offer manual adjustment or retake. Distinguish
  decode, plugin, filesystem and native failures from no document. Keep the original available
  until the accepted output is verified.

## Live detection

- Use `DocumentDetector.detectStream` with a nonzero `minInterval`. Bound work at capture too.
  Avoid a queue of full-resolution frames. Start with strict detection for auto-capture.
- Draw on `DetectionSuccess`. A `DetectionSkipped` is not a negative observation. Handle
  `DetectionEmpty` and `DetectionError` separately. Confidence is nullable and engine-specific,
  so calibrate against representative images per platform.
- Use `CornerStabilizer` for overlay jitter and `AutoCaptureAnalyzer.bindEvents` for hold
  detection where available. Reset after rotation, sensor change or loss. Lock the shutter until
  capture and review finish.
- Cancel the subscription, stop the owned stream and release camera resources on exit. Discard
  results from obsolete sessions before updating UI.

## Pages and export

- Keep page order, rotation and edits explicit. Retain returned `ScanSession` values when using
  its immutable operations. Bound input pixels and output dimensions. Process long scans
  incrementally and release discarded bytes.
- Feed `pagesToPdf` image pages encoded as PNG or JPEG. Avoid wrapping already encoded PDFs.
  Verify page count, order and readability before deleting private working copies.
- Keep sensitive scans out of logs, galleries, backups and uploads unless explicitly required.
  OCR is a separate operation.

Test synthetic skewed, rotated, blank and low-contrast pages, including a manual edit.
For live mode check skipped frames, cancellation and duplicate captures. Reopen the exported
file.
