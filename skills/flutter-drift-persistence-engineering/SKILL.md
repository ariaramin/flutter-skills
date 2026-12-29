---
name: flutter-drift-persistence-engineering
description: Implement offline relational storage with Drift and SQLite in Flutter. Use for table definitions, typed queries, reactive reads, transactions, schema migrations and database isolate ownership.
---

# Drift persistence

## Establish the data contract

- Identify the existing database owner, executor, file location, schema history and supported
  targets. Reuse the established connection. For a new store choose durable app storage for
  irreplaceable records and check web persistence separately.
- Define stable primary keys, nullability, uniqueness, references and deletion policy from real
  invariants. Include account scope in queries and uniqueness where required. Confirm foreign
  key enforcement on each connection.
- Use typed expressions or bound parameters for values. Allowlist dynamic column or ordering
  choices. Select only needed fields and use deterministic ordering with a tie-breaker for
  pagination. Check query plans before adding indexes.
- Use `watch()` only for data that should update live. Scope subscriptions to visible consumers,
  avoid N+1 streams and declare dependencies for custom SQL. See [queries and
  schema](references/02-schema-and-queries.md) for joins or custom statements.

## Make writes atomic

Group related changes in an awaited transaction. Await every operation in its scope. Keep
network calls outside it.
For offline mutations persist the changed records and pending action atomically if
synchronization is required. Define retry identity and conflict resolution.
Batch large imports within resource limits. Keep heavy database work off the UI isolate using a
supported executor. See [platform and isolate setup](references/04-platforms-and-concurrency.md)
for shared connections.

## Preserve installed data

- Bump `schemaVersion` for a released schema change. Keep historical exports and use the
  repository's migration generator where configured. Backfill before tightening constraints.
- Verify a fresh create and upgrades from supported fixtures. Assert records, relationships and
  account boundaries after reopening. Test interruption or rollback for risky transformations.
  Never solve a migration failure by silently dropping the database.
- Regenerate affected code without hand-editing outputs. Close the database at the owning scope
  after consumers finish. For migration tests see [schema
  evolution](references/05-migrations-testing-and-operations.md).
