---
name: flutter-local-notifications-production-engineering
description: Schedule or display device-local notifications with flutter_local_notifications. Use for channel behavior, timezone recurrence, exact alarm access, reboot recovery, tap actions and pending request reconciliation.
---

# Local notification scheduling

## Set up the target

- Inspect the installed API, application entry points and existing channel and ID conventions.
  Initialize the plugin once before scheduling. Keep permission prompts contextual and handle
  revoked access.
- On Android check notification permission, actual channel settings, small icon resources and
  release shrinking. Existing channel importance is user-controlled. Use a new ID only for an
  intentionally different channel.
- Check receivers, reboot permissions and exact-alarm eligibility only for features that need
  them. Prefer inexact scheduling when allowed. Notification permission and exact-alarm access
  are independent.
- On Apple check permission categories, foreground presentation, actions and pending request
  limits. For target capabilities and manifest details see [platform
  integration](references/02-platform-integrations.md).

## Persist intent and reconcile

1. Give each reminder a stable unique ID and persist its business intent separately from OS
   state. Updating the same ID may replace a request.
2. Distinguish an absolute instant from a recurring local clock time. For `zonedSchedule`
   initialize time zone data and resolve the intended IANA zone. Define behavior for DST gaps,
   repeated times and travel. Avoid fixed 24-hour additions for wall-clock recurrence.
3. Reconcile pending requests after edits, cancellation, restart, timezone change or permission
   recovery. Cancel account-specific reminders on logout. Keep lock-screen content minimal.
4. Route taps from launch details and response callbacks through one validated path after app
   readiness. Use a top-level retained entry point for native background actions where required.
   Recheck authentication and resource access. See [scheduling and
   actions](references/03-scheduling-routing-security.md) for recurrence or background work.

Test a near-term delivery, cancellation and tap from terminated state on device. For recurrence
test a DST boundary and replayed scheduling. Delivery timing cannot enforce business deadlines.
