---
name: flutter-pro-image-editor-engineering
description: Integrate pro_image_editor in Flutter. Use for crop, drawing and layer tools, undo history, callback ownership, draft restoration, export quality or memory failures during editing.
---

# ProImageEditor

## Open a stable session

- Check the installed constructors and callback signatures. Use `ProImageEditor.file` for
  supported local files and `ProImageEditor.memory` for existing bytes or browser input. Avoid
  base64 round trips.
- Validate dimensions and orientation before editing. Keep source identity and widget key
  stable. Preserve the original separately if re-editing is required.
- Enable only requested tools. Keep gestures and temporary edits local. Bound history for large
  sources. For custom layers or persisted drafts see [tool and state
  ownership](references/03-state-tools-and-lifecycle.md).

## Export once

- Assign completion to one callback. Check how `onImageEditingComplete`,
  `onCompleteWithParameters` and `onCloseEditor` interact in this version. Avoid duplicate pop,
  save or upload. Treat cancel separately.
- Bound output size and choose JPEG for opaque photos or PNG for alpha. Disable unused layer
  captures. Check EXIF, GPS and rotation on both unchanged and re-encoded paths.
- Preserve edits on export failure. Ignore results from obsolete sessions. Leave enough lifetime
  for accepted bytes to reach their owner, then release temporary buffers and files.
- For stalls separate capture, pixel buffers, encoding and downstream work. Check worker
  configuration on web before moving large exports onto the UI thread. See [memory and
  export](references/02-processing-memory-and-export.md) for processor tuning.

Test edit, undo, cancel and reopen. Decode a real export and assert dimensions, orientation,
alpha and one downstream operation.
