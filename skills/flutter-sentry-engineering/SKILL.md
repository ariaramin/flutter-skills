---
name: flutter-sentry-engineering
description: Configure sentry_flutter crash reporting, tracing and release diagnostics. Use for duplicate or missing events, privacy filters, sampling, source maps, dSYMs, R8 mappings and symbolication.
---

# Sentry integration

## Capture once

Locate existing initialization, framework and platform error handlers, navigation and HTTP
integrations, isolate boundaries and CI upload steps.
Use the installed `SentryFlutter.init` bootstrap pattern. Keep bindings and app startup in
compatible zones. Avoid layering duplicate capture paths over automatic instrumentation.

- Capture handled exceptions with the original stack when action is needed. Keep tags
  low-cardinality and breadcrumbs bounded. Clear identity and session-specific scope on logout.
- Review data before collection. Redact URLs, headers, request bodies, personal data and
  exception text. Check `beforeSend` and `beforeBreadcrumb` for the installed version. Review
  transactions, attachments, screenshots, replay and native events separately.
- Keep privileged upload tokens in protected CI secrets. Separate environments. Restrict
  distributed trace propagation to trusted destinations. Set sampling using actual volume,
  overhead and permitted data.
- Align release, `dist` and artifact identifiers with the running build. Retain matching Flutter
  split debug info, native symbols, R8 mapping, dSYMs or web source maps for the actual targets.

For missing events, privacy controls or platform symbol upload search [the Sentry
guide](references/production-guide.md) for that integration.
For example, look for `Releases and Symbolication` or `HTTP Privacy`.
Verify filtering using a synthetic event. With authorization check a non-production release for
one correctly tagged and symbolicated report. Separate local capture, accepted delivery and
readable stack evidence.
