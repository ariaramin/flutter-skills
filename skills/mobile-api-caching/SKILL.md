---
name: mobile-api-caching
description: Design API response caching and offline reads for mobile clients. Use for HTTP freshness, ETags, stale fallback, request coalescing and invalidation across mutations, accounts or devices.
---

# API response caching

## Establish the contract

- Inspect a representative sanitized request, headers and existing client or repository
  behavior. Identify the authoritative writer, maximum staleness and consequences of stale data.
  A repeated request alone may need only in-flight deduplication.
- Use HTTP caching if server directives cover the requirement. Use a local read model when
  records must be queryable or available offline after eviction. Avoid two independently
  expiring copies. Check client defaults on each target, including URLCache, Android clients and
  browser-managed caches.
- Default to safe reads. Exclude credentials, one-time links, entitlements and sensitive
  responses without a specific approved retention policy.

## Read and refresh

1. Partition by method, resource, meaningful query parameters, account, tenant, locale and
   representation. Honor `Vary` including `*`. Keep credentials out of keys and diagnostics.
2. Respect `no-store`. Revalidate `no-cache` before reuse. `private` restricts shared caches.
   For freshness account for `Date`, `Age`, `max-age` and applicable `Expires`. Avoid assuming
   that missing headers grant a long TTL.
3. For stale content send `If-None-Match` with the ETag or `If-Modified-Since` with
   Last-Modified. On 304 merge applicable metadata and reuse the matching body. If the body is
   missing, recover with an unconditional fetch.
4. Coalesce same-key work. Bound concurrency, deadlines and retries. Atomically commit only a
   complete, current response. Drop late results after writes, invalidation or account changes.
5. Serve stale during refresh or outage only within allowed limits. Respect mandatory
   revalidation. Expose age and recovery. Never hide cancellation, revocation or access denial
   behind a cached success.

## Writes and lifecycle

- Reconcile mutation results with detail, list, pagination and aggregate entries. On logout
  invalidate the old partition and outstanding requests. Bound disk use and recover from partial
  writes.
- For required offline writes persist user intent separately. Define operation identity,
  idempotency, conflict resolution, retry limits and visible pending or failed state. Avoid
  replaying a mutation after an ambiguous success without server protection.

For editable offline records make the local database the read source. Keep tombstones until
acknowledged, advance sync cursors with the corresponding commit and serialize sync per account.
Use unique scheduled work where the OS supports it. Recheck inventory, price and authorization
on the server before checkout even when browsing can use stale data.

Verify fresh hit, 304, changed 200, offline miss, denied access and a stale response racing a
write.
Use [HTTP and platform sources](references/authoritative-sources.md) when interpreting a
directive or client-specific default.
