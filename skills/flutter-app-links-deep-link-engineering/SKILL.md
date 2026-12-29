---
name: flutter-app-links-deep-link-engineering
description: Implement incoming Flutter deep links, Android App Links or iOS Universal Links. Use for OS association, app_links delivery, cold starts, duplicate events and authenticated destination handling.
---

# Incoming links

## Assign one receiver

- Check the installed Flutter version, router, native handlers and any `app_links` integration.
  Keep built-in routing if it already delivers the required links.
- When a plugin owns delivery, check Flutter's native deep-link opt-out settings on the affected
  platforms. Create the receiver early. Verify whether the installed URI stream includes the
  initial link before combining it with an initial read. Own and cancel one subscription.
- On Android check VIEW, DEFAULT, BROWSABLE, autoVerify and matching intent filters. Verify
  HTTPS `/.well-known/assetlinks.json` against the installed application ID and signing
  certificate, including store signing.
- On Apple check Associated Domains, the signed application identifier and the HTTPS
  apple-app-site-association file's allowed paths. Check both association files for redirects
  and stale caches. See [association setup](references/02-platform-association.md) for multiple
  hosts or flavors.

## Validate before routing

1. Parse a URI once. Require the expected scheme, exact host, port and path shape. Reject
   userinfo, ambiguous encodings, duplicate sensitive parameters and malformed IDs. Custom
   schemes can be claimed by other apps.
2. Map to a known destination. Never pass an arbitrary return URL into navigation. Keep secrets
   and complete callback URLs out of logs. For OAuth validate the pending transaction via the
   provider flow.
3. Wait for router and session readiness. Retain only a bounded, validated pending intent.
   Recheck resource access after login. A link alone cannot authorize a mutation.
4. Deduplicate startup deliveries without suppressing later intentional opens. Use server-side
   single-use or idempotency for consequential actions. For deferred routing see [auth and
   routing](references/03-routing-auth-security.md).

Test a real HTTPS tap on a signed install, cold and warm launches, logged-out return, invalid
host and duplicate delivery. Direct route injection tests parsing but cannot verify OS
association. See [platform diagnostics](references/04-testing-debugging.md) for delivery
failures.
