---
name: flutter-doc-scanner
description: Launch flutter_doc_scanner's native ML Kit or VisionKit UI from Flutter. Use for system document scanning, image or PDF results, platform cancellation and URI handling.
---

# Native document scanner

## Check system support

- The Android flow uses Google Play services. Check availability and allow for a first-use
  module download. The scanner itself needs no app camera grant. Provide a fallback for
  unsupported devices or unavailable services.
- On iOS verify VisionKit support and `NSCameraUsageDescription` on a physical device. Handle
  denial and cancellation. For version 0.0.21 check Android minSdk 21 and iOS 13 against the
  full dependency graph.
- Gate scanning on supported mobile targets. For native configuration and engine differences see
  [platform setup](references/platform-setup-and-native-internals.md).

## Request one result

Launch once from an active screen, guard reentry and release the guard in `finally`.
Prefer typed methods on `FlutterDocScanner()` over the platform-dependent `getScanDocuments`.

- `getScannedDocumentAsImages(page: 1)` returns a nullable `ImageScanResult`. Check `images` for
  usable entries. For fast capture see [single-picture
  mode](examples/fast-single-picture-scan.md). JPEG quality must be between 0 and 1. Verify
  platform support before relying on format or automatic processing.
- `getScannedDocumentAsPdf(page: limit)` returns a nullable `PdfScanResult`. Check `pdfUri` and
  `pageCount`. For sequential review and export see [the PDF
  example](examples/multi-page-pdf-scanner.md).
- `getScanDocumentsUri` is Android-only. Supply a positive page limit and enforce the actual
  product limit after capture, since native UI behavior differs.
- Null normally signals user cancellation. Handle `DocScanException` by code, malformed platform
  results separately and platform failures without assuming every error is cancellation. Check
  mounted and request identity after awaiting.

## Retain only accepted files

- Parse the result before opening. Use the platform resolver for `content://`, `File.fromUri`
  for local file URIs and a file API for plain paths. Never strip a scheme by string
  replacement.
- Copy transient results while access is valid. Bound bytes and page previews. Protect private
  scans from logs, backups and unintended gallery exposure. Clean up only owned files when
  readers finish, including persistent iOS intermediates.
- Verify cancellation, unavailable services, repeated taps and a real reopened export on each
  target. For result shapes see [typed results](references/api-reference.md). For stuck launches
  or invalid URIs see [native failure cases](references/troubleshooting-and-edge-cases.md).
