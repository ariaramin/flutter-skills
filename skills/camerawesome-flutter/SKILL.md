---
name: camerawesome-flutter
description: Integrate CamerAwesome for an in-app Flutter camera on Android or iOS. Use for custom preview controls, photo capture, video recording, sensor switching and real-time frame analysis.
---

# CamerAwesome capture

## Choose the session

- Inspect the existing camera owner and output contract. For a system picker alone, keep the
  picker. Avoid opening two sessions against the same hardware.
- Use `CameraAwesomeBuilder.awesome` for built-in controls and `.custom` when the app owns
  controls. Use `.previewOnly` for a viewfinder or `.analysisOnly` for analysis without a
  visible preview. Confirm constructor arguments against the locked package.
- Scope the builder to the visible capture route. Keep its identity stable across overlay
  changes. Stop or release the session when the route is covered or backgrounded as required by
  the plugin. Verify automatic lifecycle handling before adding an observer.

## Platform setup

- Check native dependencies. CamerAwesome 2.5.0 declares Android minSdk 24 and iOS deployment
  target 12.0.
- Check the merged Android manifest for CAMERA, request runtime access and declare RECORD_AUDIO
  only for sound. App-private captures need no broad storage grant. For gallery export use the
  target OS media APIs.
- Set `NSCameraUsageDescription` on iOS and `NSMicrophoneUsageDescription` when the audio path
  is enabled. Check native microphone configuration even for photo-only builds. Enable GPS
  metadata only with a product need, consent and matching location permissions.
- Check denial, permanent denial, restricted access, missing hardware and camera-in-use
  separately. Provide retry, settings or another input method as appropriate. Recheck on return
  from settings before resuming.

## Capture and recovery

1. Select `SaveConfig.photo()`, `.video()` or `.photoAndVideo()`. For custom paths create
   writable parents and unique filenames per capture and sensor. Match extension and encoding.
2. While in `PreparingCameraState`, disable capture. Dispatch through the current
   `CameraState.when` mode. Invoke `takePhoto()` in photo mode, `startRecording()` in video mode
   and stop from the recording state. Serialize mode changes, switching, shutter and
   finalization.
3. Use one completion path. With `onMediaCaptureEvent`, distinguish capturing, success and
   failure. Inspect `captureRequest.when` for single versus multiple outputs. Validate each
   returned file before preview, upload or navigation.
4. On interruption or lack of space, release the busy guard and handle incomplete files. Decide
   explicitly whether to finalize or discard a recording. Ignore late events after navigation,
   session replacement or disposal.
5. Copy accepted temporary files to owned storage if needed. Delete abandoned app-owned copies
   after consumers finish. Avoid exposing image bytes, GPS, paths and document details in
   telemetry.

## Custom controls and analysis

- Respect available sensors, flash modes, zoom ranges and recording capabilities. Use preview
  coordinates for focus. Check rotation, crop, front-camera mirroring and saved EXIF separately.
  Give custom controls labels, usable targets and visible disabled states.
- Supply `imageAnalysisConfig` and `onImageForAnalysis` together. Choose a resolution and frame
  rate the detector can sustain. Await processing, allow one frame in flight and drop obsolete
  frames. Release the guard even on errors.
- Match the detector's actual input layout. Handle Android YUV or NV21 conversion and iOS BGRA,
  row and pixel strides, orientation and buffer lifetime. Map results through the preview fit
  and crop before drawing overlays.
- For 2.5.0 check
  `CameraCharacteristics.isVideoRecordingAndImageAnalysisSupported(sensorPosition)`
  before combining analysis and recording. Check multi-sensor capability separately. Fall back to
  a simpler stream combination if negotiation fails.
- Cancel owned subscriptions and close detectors after pending work drains. Leave plugin-owned
  camera resources to the builder.

## Verify on hardware

Capture, retake, rotate, background and reopen. Check actual output and denial recovery.
For video verify audio choice, stop and interrupted finalization. For analysis check overlay
alignment and bounded frame backlog.
