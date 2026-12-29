---
name: hydrated-bloc
description: Persist and restore selected Bloc or Cubit state with hydrated_bloc. Use for storage initialization, key collisions, hydration failures, schema evolution and account-specific clearing across restarts.
metadata:
  version: 1.0.0
  source: official-hydrated_bloc-research
  analyzed_package: hydrated_bloc 11.0.0
---

# Hydrated state

## Decide what survives restart

Keep a small, reconstructible snapshot such as preferences or a draft.
Use a database for queryable records or an offline write queue.
Exclude credentials, transient errors, loading flags, controllers and decisions that require
fresh authorization.

## Initialize before construction

- Inspect the installed storage API. With v11, initialize Flutter bindings, await
  `HydratedStorage.build` and set `HydratedBloc.storage` before creating hydrated instances, or
  supply an explicit storage.
- Use `HydratedStorageDirectory.web` on web. For native storage wrap the selected path in
  `HydratedStorageDirectory`. Choose app support for durable data and temporary storage only
  when eviction is acceptable. Avoid unconditional IO imports on web.
- `HydratedCubit` and `HydratedBloc` hydrate during construction. With `HydratedMixin` call
  `hydrate()` once when fields needed by deserialization and key selection are ready. Avoid late
  dependencies that hydration reads before initialization.
- Override `storagePrefix` with a stable version-independent identifier. Runtime type strings
  can change after obfuscation. The token concatenates prefix and `id`, so use unambiguous
  separators and a stable, non-sensitive scope per account or instance.

## Preserve compatibility

- `toJson` should return a bounded JSON-safe map. Returning null skips a write and can leave an
  older snapshot. Explicitly remove obsolete data.
- Validate types, nulls, enum values and bounds in `fromJson`. Migrate known versions and test
  old fixtures. A null result falls back to initial state. Do not overwrite unknown newer data
  if a downgrade must preserve it.
- In v11 distinguish `HydrationErrorBehavior.retain` from `overwrite` on hydration failure.
  Retain can prevent subsequent writes. Surface recovery without logging payloads. Observe
  asynchronous write failures separately from successful state emissions.
- If encryption is required, protect the key separately, plan key loss and rotation, and verify
  platform guarantees. Never embed a shared key.

## Switch accounts safely

Stop producers and close old instances before clearing their scoped data.
Await pending writes where the storage permits it. `clear()` deletes that token's persisted
value but does not reset live state.
Recreate clean state under the new identity. Avoid clearing unrelated users or boxes.

Test with isolated storage. Construct a fresh instance after writing, then exercise corrupt and
legacy snapshots, logout, late emissions and two accounts. Restore shared test storage
afterward.
