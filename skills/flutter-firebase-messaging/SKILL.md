---
name: flutter-firebase-messaging
description: Receive Firebase Cloud Messaging in Flutter. Use for installation token registration, permission timing, foreground presentation, background handlers, service workers and notification tap routing.
---

# Firebase messaging delivery

## Register the installation

- Initialize the intended Firebase app. Check Android notification permission, channels and Play
  services, or Apple push capability, APNs configuration, background modes and token readiness.
  Request permission in context before token operations that could prompt.
- Associate the current registration token with the authenticated installation on a trusted
  backend. Reconcile rotations and account changes idempotently. Remove the old association on
  logout. Never log tokens or ship send credentials.
- For web check HTTPS, service-worker registration and scope, matching Firebase configuration,
  browser support and VAPID key. For Apple setup or web workers see the corresponding section of
  [the FCM guide](references/production-guide.md).
  Search only the relevant heading, such as `Apple Token Readiness` or `Web Token Reconciliation`.

## Separate delivery from interaction

- Subscribe to `onMessage` once for foreground messages. Choose one presentation owner. Avoid
  showing a second local notification when the system already presents one.
- Register a top-level native `onBackgroundMessage` handler with `@pragma('vm:entry-point')`
  where required. Keep it short, idempotent and free of UI work. Initialize dependent services
  in the executing isolate.
- Handle `getInitialMessage()` and `onMessageOpenedApp` for native notification interactions.
  Queue a validated destination until auth and navigation are ready. Check server access and
  expiration. Deduplicate taps separately from receipt.
- Treat delivery as a hint. Reconcile authoritative state on resume and tolerate delays,
  duplicates and loss. Subscriptions to topics cannot enforce authorization.

Verify foreground, background and terminated launch, permission refusal, token rotation and a
repeated tap on an actual target. Separate payload tests from confirmed push delivery.
