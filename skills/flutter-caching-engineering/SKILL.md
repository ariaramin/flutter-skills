---
name: flutter-caching-engineering
description: Design Flutter app-level caching for derived objects, expensive computations or reusable resources. Use to decide ownership, key scope, invalidation, eviction and memory versus disk lifetime.
---

# Application cache policy

## Decide what to retain

- Identify the repeated cost and allowed staleness. If a widget rebuild starts duplicate work,
  fix the future's lifetime first. If only simultaneous requests repeat, coalesce in flight and
  remove entries on completion or error.
- Check existing framework, client and repository caches. Give each cached representation one
  owner. For a pure image sizing issue inspect decode dimensions before adding another byte
  cache.
- Use memory for small session data, a cache directory for replaceable files and durable storage
  for data promised offline. Treat OS eviction as a normal miss. Avoid caching secrets or
  authorization decisions.

## Define behavior

- Key by stable resource ID, relevant arguments, tenant, user, locale and transformation or
  schema version. Avoid raw tokens and personal values in file names. Include theme or size only
  when output changes.
- Choose expiration from the product requirement. Distinguish refresh time from the last
  acceptable display time. Never extend validity just by reading. Respect HTTP `no-store`,
  validators and `Vary` when retaining a response.
- Bound entries and bytes. Evict least useful entries, close owned disposable values safely and
  avoid retaining contexts. Recover from corrupt cache entries without deleting durable user
  data.
- On mutation invalidate dependent lists and aggregates as well as detail keys. Fence late
  completions by generation so a slow load cannot undo a write or repopulate after logout.
- Share refreshes per key. One departing listener should not cancel another's work. Surface
  stale state and retry when appropriate. A cached read cannot guarantee offline writes.

Test a hit, expiry with a controlled clock, invalidation while loading, account switch and a
cold miss. Compare memory, latency or duplicate work only for the stated goal.
For platform eviction or HTTP specification questions see [source
links](references/authoritative-sources.md).
