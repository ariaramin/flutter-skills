---
name: flutter-production-logging
description: Design or fix Flutter application logging. Use for structured diagnostic events, error routing, redaction, duplicate reports, correlation and bounded log delivery across platforms.
---

# Application diagnostics

## Choose the signal

Identify the operational question and current sinks. Use a diagnostic event for a decision or
failure, a metric for aggregate frequency and a trace for latency.
Assign one owner per error. Keep product analytics and authoritative audit records separate.

- Use stable event names, severity, operation, outcome, duration and safe error categories.
  Prefer opaque correlation IDs scoped to an operation. Avoid raw user identifiers and unbounded
  labels.
- Allowlist fields before formatting or forwarding to any sink. Scrub nested errors, stack
  context, URLs and headers. Exclude credentials, cookies, bodies, payment details and health
  data. Avoid dumping arbitrary objects through `toString`.
- Preserve stack traces when propagating failures. Coordinate `FlutterError.onError`,
  `PlatformDispatcher.instance.onError`, existing zones and isolate handlers. Preserve
  development diagnostics and handler semantics. For duplicate or missing failures see [error
  routing](references/02-errors-reporting.md).
- Filter before expensive message construction. Avoid per-frame logs. Bound queues, rotation,
  retry and offline retention. A failing logger must not recursively report itself or block a
  user operation.
- Respect consent and deletion obligations across native consoles, files, crash tools and remote
  sinks. For platform leakage see [sink privacy](references/04-security-platforms.md).

Test a synthetic failure with a sentinel secret. Check the final serialized event at each
affected sink for redaction, one report and useful location. Simulate a disconnected sink for
delivery changes.
