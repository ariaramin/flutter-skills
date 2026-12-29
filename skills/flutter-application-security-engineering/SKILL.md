---
name: flutter-application-security-engineering
description: Assess or fix a Flutter security boundary involving authentication, authorization, sensitive data, transport, untrusted input or third-party code. Use for threat modeling and evidence-backed application security reviews.
---

# Flutter application security

## Trace the requested surface

Identify the actor, protected resource, entry point, trusted decision and consequence.
Trace the smallest affected flow through relevant native, web and server boundaries.
Use authorized fixtures. Label controls outside the inspected scope as unverified.

## Apply controls at the boundary

- **Sessions.** Use the provider's supported flow. For native OAuth use the system authorization
  surface and PKCE. Verify callback binding, state and applicable nonce. Enforce identity, role
  and resource ownership server-side on every operation. Client redirects provide UX only.
- **Session changes.** Bound refresh retries, invalidate prior requests and isolate persisted
  data by account. Revoke where supported and clear local access on logout. For callback and
  refresh races see [session handling](references/01-foundations-auth-session.md).
- **Secrets.** Exclude private keys and privileged credentials from binaries, JavaScript and
  build defines. Use vetted cryptographic and platform storage APIs with recovery and rotation.
  Keep TLS verification enabled. Plan certificate rotation before considering pinning.
- **External data.** Validate type, size, range and origin on receipt. Parameterize queries,
  encode for the output context and constrain file paths. Reject untrusted redirect targets.
  Limit WebView bridges, permissions and navigation. For browser sessions address XSS, CSRF and
  cookie scope. See [web and input checks](references/03-input-links-webview-web.md) for those
  surfaces.
- **Privacy.** Minimize collection and permissions. Check logs, analytics, crash reports,
  backups, caches and screenshots. Use synthetic fixtures. For plugins inspect native
  privileges, dependency provenance and relevant advisories. See [data and supply
  chain](references/04-data-plugins-supply-chain.md) for an SDK audit.
- **Availability.** Bound payloads, retries and concurrent work. Rate-limit abuse-sensitive
  server operations. Preserve safe recovery from partial failure. Fail closed for protected
  actions whose authorization is unknown.

## Check a negative path

Verify allowed access still works and a relevant invalid, expired, cross-account or malformed
request fails safely.
Report the concrete path, impact, evidence, remediation and residual risk with secrets redacted.
Avoid certifying untested platforms.
