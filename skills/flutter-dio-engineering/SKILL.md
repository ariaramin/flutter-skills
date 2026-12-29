---
name: flutter-dio-engineering
description: Build or repair a Dart Dio HTTP client. Use for request options, auth interceptors, token refresh races, cancellation, retries, uploads, downloads and DioException handling.
---

# Dio client behavior

## Follow one request

- Trace the existing client, adapter, base URL, interceptors and error mapping. Reuse a
  configured client within a trust boundary. Keep credentials away from unrelated hosts and
  redirect targets. Preserve certificate verification.
- Check the pinned Dio major version and how `BaseOptions` and request `Options` merge. Set
  connect, send and receive timeouts by operation. Use an overall deadline where retries or
  streaming could extend work.
- Validate expected status, content type, missing fields and malformed payloads at the boundary.
  Distinguish cancellation, timeout, connectivity, bad response and parsing errors. Preserve
  stack traces and sanitize diagnostics.

## Interceptors and retries

- Complete each handler once through `next`, `resolve` or `reject`. Account for short-circuiting
  and the actual ordering of auth, retry, cache and logging. Avoid recursive refresh through the
  same interceptor.
- Share one refresh per session. Recheck the failed request's token generation before
  refreshing. Stop retries after logout, cancellation or one replay. A queued interceptor alone
  does not prevent cross-session races.
- Retry only transient failures with a bounded delay, jitter and Retry-After where applicable.
  Require idempotency for mutations and rebuild consumed streams or multipart bodies. Never
  blindly replay an ambiguous payment or upload.
- For refresh and retry interactions see [interceptor
  sequencing](references/02-auth-interceptors-reliability.md).

## Transfer ownership

- Tie `CancelToken` to the logical operation. Guard late results when cancellation cannot stop
  the work. Avoid sharing tokens between unrelated requests.
- Stream large transfers. Validate length and output paths, handle partial files and publish
  only a complete result. Check adapter and browser constraints before assuming filesystem or
  streaming support. See [transfer
  handling](references/03-data-transfers-platform-performance.md) for large bodies.

Use the existing adapter seam to simulate concurrent failures, malformed responses, cancellation
and terminal retry. Assert one refresh, bounded attempts and no sensitive values in logs.
