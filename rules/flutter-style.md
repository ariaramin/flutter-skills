---
name: flutter-architecture-standards
description: Apply Flutter UI and app integration conventions when editing widgets, themes, navigation, bootstrap or feature composition. Adapt to the project's existing architecture and supported platforms.
---

# Flutter integration conventions

## Compose the application

- Initialize bindings before services that require platform channels. Await only prerequisites
  to the first usable screen. Give failures a recoverable path.
- Keep app-scoped services at the composition root and feature resources near their owner. Use a
  bootstrap class or DI container when it simplifies a real initialization graph.
- Reuse the current router and state mechanism. Reconstruct public destinations from validated
  route data. Preserve Back, restoration and authenticated navigation.

## Build the UI

- Start with the closest existing component and theme role. Change a shared default only when
  the intended change is shared. Use a theme extension for custom roles spanning multiple
  components.
- Derive layout from parent constraints. Reserve Stack for actual overlap. Give long scrollable
  regions one owner and construct repeated children lazily.
- Extract a widget for a coherent visual responsibility, local lifetime or reuse. Use stable
  keys when identity matters. Avoid introducing a class for every conditional or gap.
- Keep build deterministic. Trigger requests and navigation at lifecycle or action boundaries.
  Keep password visibility and similar presentation flags local.
- Use the project's localization resources. Check pluralization, number formatting, RTL order,
  long labels, text scaling, focus, tap targets and semantics where affected.
- Preserve disabled, busy and error states. Avoid losing text selection, focus or unsaved edits
  on rebuild.

## Integrate safely

Detach listeners when sources change. Release only owned controllers, subscriptions and timers.
Handle interruption, cancellation and stale results. Check the relevant context after an await.
Avoid credentials in build defines, diagnostic payloads and logs. Use a safe fallback for
unavailable platform capabilities.

Verify the changed user path. For shared UI include a second consumer and a constrained layout.
For performance changes check the affected stage in profile mode.
