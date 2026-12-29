---
name: document-camera-frame
description: Implement a framed document camera with document_camera_frame, including guided alignment, front and back capture, text extraction, retakes and file export. Use when capture needs an in-app frame.
---

# Guided document capture

## Pick the capture mode

- Check the installed package and the required document shape, sides, output and review policy.
  Use the built-in framed UI for alignment, minimal or overlay for custom guidance, kiosk for
  unattended capture with an escape path and textExtract for supported text recognition.
- `DocumentCameraUIMode.camScanner` delegates to native scanning. Check option support there
  before promising custom controls, framing, both sides or OCR. For that mode see [the native
  workflow](examples/native-camscanner-workflow.md).
- The 2.6.13 setup guide targets Android compileSdk 36, minSdk 24 and iOS 15.5. Check the
  resolved CameraX and ML Kit dependencies before changing targets. For native build issues see
  [platform configuration](references/platform-configuration.md).
- Check CAMERA in the Android merged manifest and iOS `NSCameraUsageDescription`. Follow the
  camera dependency's microphone usage description requirements. Avoid requesting recording
  access for a silent scan. Recheck permission after Settings and allow cancellation or an
  approved fallback.

## Own the result

1. Push a route displaying `DocumentCameraFrame` from a user action. Await
   `Navigator.push<DocumentCaptureData>` once, prevent overlapping launches and treat null as
   cancellation. Check mounted before displaying results.
2. Check the requested output's nullable fields. For two sides verify `frontImagePath` and
   `backImagePath` in order. Use preview paths for unsupported image formats such as TIFF. For
   PDF open `pdfPath` and confirm pages before submission.
3. Enable text extraction only if required. Treat `frontOcrText` and `backOcrText` as unverified
   suggestions. Check the bundled recognizer's script support. Latin recognition cannot
   establish Persian accuracy. Offer correction and avoid automatic cloud fallback.
4. Keep accepted files private and readable through upload or export. Remove superseded copies
   once readers finish. Avoid logging paths, OCR text or identity data. On abandonment clean up
   app-owned intermediates.
5. Do not open a second camera behind the route. Verify background recovery, native scanner
   availability and what happens when detection never stabilizes. Keep manual capture accessible
   where possible.

For unusual constructor or format options see [the package API](references/api-reference.md).
For paired identity pages see [two-sided capture](examples/id-card-and-passport-capture.md).

Test synthetic pages on each affected platform, including glare, rotation, retake of only one
side, denial, cancellation and an interruption during processing.
