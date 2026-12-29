---
name: flutter-hive-persistence-engineering
description: Maintain Hive or Hive CE boxes in Flutter. Use for adapter IDs, schema evolution, encrypted boxes, initialization order, concurrent access and migration of existing key-value data.
---

# Hive persistence

## Identify the format

- Check whether the app uses original Hive or Hive CE, its Flutter integration and generator.
  Preserve box names, keys, adapter registrations and encryption settings. Do not assume package
  families or generated schemas are interchangeable.
- Prefer boxes for key-based access. For joins, relational constraints or atomic multi-record
  workflows evaluate existing database facilities first.
- Initialize storage before opening boxes. Register adapters once before decoding. Match typed
  box access to the original contract. Reuse a scope-owned open box and close after listeners
  and writes finish.

## Keep data readable

- Use stable logical keys. Positional access such as `getAt` is unsuitable for persistent
  identity. Scope private values by account and clear only intended entries on logout.
- Treat type and field IDs as published data. Never renumber, recycle retired IDs or infer them
  from property order. Preserve CE schema files and reservations when regenerating. For adapter
  changes see [schema migrations](references/02-adapters-schema-migrations.md).
- Supply safe defaults for absent fields. Test unknown enum values. For an incompatible change
  read the old format, write and verify the new one, and retain a recovery path through
  interruption. Avoid destructive fallback on decode errors.
- Await writes before confirming durability. Serialize conflicting read-modify-write operations.
  Avoid assuming independent boxes form one transaction. Check installed `IsolatedHive` support
  before multi-isolate use.
- Keep encryption keys outside the box and application bundle. Plan backup and key loss
  together. For encryption or concurrent ownership see [storage
  access](references/03-access-cache-security-concurrency.md).

Test reopen with a real old fixture, missing key, failed write and account switch. Verify data
values as well as schema metadata.
