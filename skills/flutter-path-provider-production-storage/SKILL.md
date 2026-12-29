---
name: flutter-path-provider-production-storage
description: Select and manage Flutter filesystem locations with path_provider. Use for temporary files, durable app data, cache directories, downloads, portable paths, cleanup and sandbox migrations.
---

# Storage location and lifetime

## Pick a location by promise

| Data | Starting point |
| --- | --- |
| Short-lived working file | `getTemporaryDirectory()`, tolerate eviction |
| Replaceable cache | `getApplicationCacheDirectory()` with size and age bounds |
| Private durable application state | `getApplicationSupportDirectory()` |
| User-created documents | `getApplicationDocumentsDirectory()` or a user-selected location |
| Visible export | Platform save flow or supported downloads location |

Check the pinned platform implementation. Downloads and external directories can be absent or
inaccessible. App-specific external storage is different from a public gallery.
Use a browser storage or export API on web. For platform mappings see [directory
support](references/01-storage-semantics-platforms.md).

## Preserve access and data

- Persist a relative identifier when the sandbox root may move. Resolve the root at use time.
  Use existing path or URI helpers. Never treat a content URI as a local path.
- Generate safe filenames. Reject traversal, absolute input and paths escaping the intended
  root, including symlinks. Check permissions, backup defaults and privacy separately. A private
  directory cannot replace encryption for secrets.
- Stream large files. For durable replacement write a sibling temporary file, close and verify
  it, then replace using supported filesystem semantics. Handle low space, collisions,
  interrupted copies and missing directories.
- During migration verify the destination before retiring the original. Coordinate cleanup with
  current readers. Delete only files the app owns. See [retention and
  migrations](references/03-security-privacy-lifecycle-migrations.md) for sandbox moves.

Test missing and evicted files, interrupted replacement and reopening after restart. Check
actual user visibility for an export.
