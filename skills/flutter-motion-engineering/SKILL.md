---
name: flutter-motion-engineering
description: Design Flutter framework motion with implicit or explicit animations, gestures, springs and interruptible transitions. Use for continuity, velocity handoff, choreography and reduced-motion behavior.
---

# Motion and interruption

## Pick a driver

- Define the entering, resting, interrupted and exiting states. Keep the actual selection or
  navigation authoritative. Remove motion with no functional or visual purpose.
- Use implicit animation for a target value, a transition widget for a shared animation, and an
  owned `AnimationController` for progress, reversal or gestures. Use `Hero` only for a real
  shared element with unique tags per route.
- Create controllers with a ticker provider in State. Reconfigure duration on input changes.
  Detach listeners and dispose owned controllers and curves. A borrowed route animation belongs
  to its route.

## Preserve continuity

1. During drag follow the pointer directly. Normalize displacement by current travel distance,
   guard zero extent and account for RTL and direction. Use the same sign and units for
   velocity.
2. On release choose a target from progress, velocity and bounds. Convert pixels per second to
   controller units per second before constructing a spring simulation. Start from the current
   value and carry velocity where appropriate.
3. On interruption cancel the old completion path and retarget from the visible state. Handle
   `TickerCanceled` for `orCancel`. Avoid resetting to zero or committing a stale dismissal.
4. Use bounded progress for opacity. Allow overshoot only where geometry and hit areas permit
   it. Use `SlideTransition` for offsets measured in child sizes and explicit transforms for
   logical pixels.
5. For nested scrolling, sheet handoff or resizing see [gesture
   protocols](references/interaction-protocols.md).

## Preserve behavior

Respect `MediaQuery.disableAnimationsOf(context)`. Settle to a coherent state without relying on
an animation callback. Muted tickers can still advance elapsed time.
Invisible children can receive taps and focus. Disable interaction and adjust semantics for
inactive content.
Keep invariant children outside per-frame builders and avoid layout work for paint-only effects.

Test intermediate values, reversal, rapid retargeting, disposal and reduced motion. Use bounded
pumps for springs.
For runnable spring examples see [motion tests](references/testing-and-examples.md). For
measured hitching see [profiling steps](references/profiling-playbook.md).
