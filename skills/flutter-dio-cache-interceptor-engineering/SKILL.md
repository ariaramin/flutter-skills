---
name: flutter-dio-cache-interceptor-engineering
description: Configure or debug dio_cache_interceptor on a Dart or Flutter Dio client. Use for CacheOptions, policy overrides, cache stores, validators, stale fallback and session isolation.
metadata:
  package: dio_cache_interceptor
  researched_version: 4.0.7
  researched_on: '2026-09-02'
---

# Dio cache interceptor

## Check the installed implementation

Inspect the resolved `dio_cache_interceptor` and `http_cache_core`, existing interceptor order
and effective request options. These policy details target 4.0.7.
Start with an eligible read and a bounded store. Exclude credentials, one-time URLs, health
data, payments, authorization-sensitive responses, mutations, streams and downloads from general
caching.
For sensitive requests bypass this interceptor entirely. In 4.0.7 even `noCache` can reach a
retained entry on error if network or status fallback remains enabled.

## Select the policy

| CachePolicy | Behavior |
| --- | --- |
| `request` | Use a fresh entry or revalidate according to HTTP directives |
| `refresh` | Go to network and store eligible responses |
| `noCache` | Bypass reuse and delete a matching entry on response |
| `forceCache` | Prefer retained data and force storage on miss |
| `refreshForceCache` | Go to network and force storage |

Force policies in 4.0.7 can bypass checks for status, attachments and `no-store`.
Avoid them where origin directives, privacy or authorization matter.
Cache hits can extend `maxStale`. Enforce hard display deadlines from the original response time
independently of retention.

## Configure once

- Install `DioCacheInterceptor(options: options)` on the intended client. Ensure identity and
  representation are known before lookup. Derive request overrides from the shared options so
  they retain the store and key builder.

```dart
final response = await dio.get<Map<String, dynamic>>(
  '/catalog',
  options: options.copyWith(policy: CachePolicy.refresh).toOptions(),
);
```

- Check the actual default key builder. Partition by opaque account and tenant scope, locale,
  representation and relevant query parameters. Never key on bearer tokens. Use separate stores
  when identity cannot be included reliably.
- Use `MemCacheStore` for transient reads or deterministic tests. Check persistent store
  initialization, platform support, cleanup, encryption coverage and close ownership. Avoid
  forced POST caching. A body-dependent read needs explicit safe semantics and a distinct key.
- Verify ETag or Last-Modified reaches the revalidation request. Check that 304 restores the
  correct cached body. Web clients also depend on CORS visibility of headers.
- On successful mutation evict dependent keys. On logout stop prior writes and purge or retire
  that scope. Prevent completed old requests from populating the next session.

## Decide fallback separately

`hitCacheOnNetworkFailure` and `hitCacheOnErrorCodes` opt into fallback.
A retained response can be older than expected. Bound its age and tell the UI when it is stale.
Exclude cancellation, 401 and 403. Handle a real miss and storage errors. A failed cache write
can reject an otherwise successful request.

Test request counts and returned bodies with a controlled adapter. Include refresh, expiry, 304,
offline with and without data, account switch and a failing store.
