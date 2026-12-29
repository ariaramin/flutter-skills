---
name: flutter-confetti-engineering
description: Add a finite Flutter celebration with the confetti package. Use for event-triggered playback, emitter positioning, duplicate celebrations, reduced motion and excessive particle load.
---

# Confetti effects

- Trigger one burst on the transition to success. Use the event ID or previous state if a
  rebuild, restored success or replayed stream could play it twice.
- Create a `ConfettiController` once with a short explicit duration. Attach it to the intended
  `ConfettiWidget` before calling `play()`. Keep the controller stable and dispose it with its
  owner.
- Place the emitter relative to the actual success surface. Align blast direction with the
  available space. Use a non-interactive, semantics-excluded overlay that cannot block dismissal
  or clip necessary controls.
- Disable looping for one-off feedback. Skip decorative motion when animations are disabled. The
  success label and next action must work without the particles.
- On route exit or preference change stop the effect. Verify that replay while already playing
  follows the intended restart or ignore policy.
- If frames drop, reduce simultaneous emitters, particle count, emission frequency and residence
  time. Check package support for `pauseEmissionOnLowFrameRate` before adding custom frame
  handling.

Verify one burst across rebuilds, a second distinct success, reduced motion and navigation
during playback. Use bounded pumps.
For particle tuning or controller replacement see [effect lifecycle and
tuning](references/production-guide.md).
Search only the relevant heading, such as `Controller Lifecycle` or `Controller Duration Mutation`.
