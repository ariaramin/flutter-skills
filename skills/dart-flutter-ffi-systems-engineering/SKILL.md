---
name: dart-flutter-ffi-systems-engineering
description: Integrate a native C ABI through dart:ffi. Use for binding generation, library packaging, pointer ownership, struct layout, callbacks across threads and native memory or lifetime failures.
---

# Dart FFI boundaries

## Establish the ABI

- Start with the actual header, linked binary, target triples and compiler flags. Keep ordinary
  Dart logic in Dart. Use platform APIs for framework-managed UI lifecycles.
- Match integer widths, signedness, pointer size, calling convention and platform-dependent
  types. Check C bool versus platform BOOL. Verify struct size, alignment, packing and offsets
  against a native probe per ABI.
- Prefer existing generated bindings for substantial headers. Regenerate from pinned inputs. Use
  a small stable C wrapper for C++ exceptions, macros, variadic functions or ownership rules the
  binding cannot express. For binding choices see [toolchain and
  bindings](references/01-decisions-toolchain-bindings.md).
- Check the project's supported SDK before choosing code assets, build hooks, `@Native` or
  explicit `DynamicLibrary` lookup. Verify symbols survive release linking on each shipped
  architecture. Use [platform packaging](references/04-platform-build-performance-security.md)
  for loader failures.

## Make ownership explicit

For each allocation or handle identify creator, borrower, valid interval, deallocator and thread
restrictions.
Pair the exact allocator and release function. Never free borrowed memory or native-library
memory with an unrelated allocator.

- Check nullability, length units, multiplication overflow, capacity, encoding, terminators and
  embedded NUL before calling. Keep buffers alive until native consumers finish. Release outputs
  even after partial failure.
- `asTypedList` exposes a view backed by native memory. Copy before releasing or transferring
  ownership. An arena is safe only for work ending inside its scope.
- Make close deterministic and guard use after close and repeated release. Detach any finalizer
  before manual cleanup. Use finalizers only as a fallback with an appropriate native callback.
- Translate status and error outputs immediately. Capture thread-local error information before
  other calls can replace it. Preserve native failure context without exposing user data.

## Coordinate threads

- A synchronous isolate-local callback must run on its permitted thread. Use
  `NativeCallable.listener` only for asynchronous void delivery where the payload remains valid
  until consumed. Stop native producers and drain callbacks before closing the callable.
- Isolates do not make a shared native library thread-safe. Follow its synchronization and
  thread-affinity contract. Avoid leaf calls for blocking or callback-capable functions. For
  callback ownership see [memory and
  callbacks](references/02-memory-layout-strings-callbacks.md).

Test a known native result, invalid length, failed allocation or status, repeated close and
shutdown with work pending. Verify packaging on actual target ABIs. A successful lookup alone
cannot establish layout correctness.
