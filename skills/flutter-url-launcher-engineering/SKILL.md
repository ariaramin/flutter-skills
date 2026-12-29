---
name: flutter-url-launcher-engineering
description: Open external web, phone, email, SMS or custom-scheme destinations with url_launcher. Use for safe URI construction, launch modes, capability checks and fallback when no handler exists.
---

# Outbound URI launch

- Use `launchUrl` with a `Uri`. Keep internal destinations in the router. A browser or platform
  authorization session is usually preferable for external sign-in.
- Construct HTTPS links with `Uri.https` and structured parameters. For non-HTTP schemes check
  the handler's syntax. Percent-encode query keys and values individually when a plus would be
  interpreted literally. Reject unexpected header delimiters.
- For dynamic destinations allow only required schemes, exact trusted hosts, ports and paths.
  Reject credentials, untrusted redirects, executable schemes and malformed input. Never forward
  tokens or private data in a URL.
- Choose `LaunchMode` based on whether a real external app or an in-app browser is required.
  Check support when fallback would violate the contract. On web launch directly from a user
  gesture to avoid popup blocking.
- `canLaunchUrl` can return false because discovery is restricted. Prefer attempting launch with
  a failure path when appropriate. For required probing check Android package visibility queries
  and Apple's LSApplicationQueriesSchemes. See [platform
  schemes](references/02-schemes-platforms.md) for configuration.
- Handle false and exceptions. Offer an accessible retry or safe alternative. Check mounted
  before feedback. Launch success does not establish delivery, payment or completion.

Verify a valid target, an absent handler, Unicode and reserved characters, and an invalid
destination. Use a real device for phone and app handlers.
