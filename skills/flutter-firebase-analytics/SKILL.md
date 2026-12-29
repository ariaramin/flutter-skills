---
name: flutter-firebase-analytics
description: Instrument Firebase Analytics in Flutter. Use for GA4 events, screen reporting, consent, account identity, ecommerce deduplication and missing or duplicate events in DebugView.
---

# Firebase Analytics

## Define the event

- Start from the reporting question and existing event schema. Prefer a matching recommended
  event and its typed parameters. For custom events keep names stable, values bounded and units
  explicit. Check current GA4 limits before publishing a schema.
- Emit at one authoritative transition. Avoid build methods, repeated state emissions and
  duplicate automatic plus manual screen tracking. With nested navigators identify the visible
  destination and use a stable route label without parameters.
- For purchases verify the transaction before reporting. Keep transaction IDs stable across
  retries and reconcile currency, value, items and refunds. Analytics is unsuitable as a payment
  ledger.
- Exclude personal data, raw URLs, form input and secrets. Set an approved opaque user ID only
  when permitted and reset identity and user-specific properties on logout.

## Respect collection boundaries

Check native collection defaults before initialization when consent is required. Distinguish SDK
collection, consent categories and OS tracking authorization. Propagate withdrawal and verify
restart behavior.
Keep test activity out of production reporting. Guard unsupported APIs by platform and resolved
FlutterFire version.

For ecommerce parameters, consent defaults or platform differences search [the analytics
guide](references/production-guide.md) for that topic.
For example, look for `Pre-Consent Collection` or `Ecommerce Analytics`.
Test mapping and one emission per action. Use DebugView on the intended project for delivery
evidence and check denied consent separately.
