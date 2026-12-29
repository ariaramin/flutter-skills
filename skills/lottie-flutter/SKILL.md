---
name: lottie-flutter
description: Add or troubleshoot Lottie JSON animations in Flutter. Use for asset and network loading, playback control, composition reuse, reduced motion, rendering defects or a measured Lottie bottleneck.
---

# Lottie playback

## Show a bundled animation

- Check the resolved `lottie` API and the exact asset path, including case and image
  dependencies. Register missing assets under Flutter's assets in `pubspec.yaml`.
- For a simple loop or one-shot, let the widget own playback. Give it stable bounds, fit and
  identity. A one-shot repeats on remount, so keep completion state outside the widget if the
  event must play only once per transaction.
- Keep the outcome understandable without motion. Respect
  `MediaQuery.disableAnimationsOf(context)` and provide an equivalent still. Exclude decoration
  from semantics when the adjacent label already announces the result.

```dart
const still = Icon(Icons.check, size: 96);
return SizedBox.square(
  dimension: 96,
  child: MediaQuery.disableAnimationsOf(context)
      ? still
      : Lottie.asset(
          'assets/done.json',
          repeat: false,
          errorBuilder: (_, error, stack) => still,
        ),
);
```

## Control playback only when necessary

- For scrubbing, sequences or event-driven playback, create an `AnimationController` with a
  ticker in State. Pass it to Lottie. Set its duration from `composition.duration` in `onLoaded`
  before calling `forward`, unless timing is deliberately overridden.
- With an external controller, drive repeats, reversal and stopping yourself. Map progress to
  0…1 and clamp segment bounds using the actual composition frames. Avoid restarting on every
  parent rebuild.
- Handle an event arriving before load. Ignore old loads after a source change, check mounted
  before updating UI and stop hidden loops. Ticker muting can still advance elapsed time.
- Remove listeners when replacing a borrowed controller. Dispose only controllers you own. Never
  make a network mutation or business success depend on an animation finishing.

For named segments in 3.6.1, use `composition.getMarker(name)`. Its nullable result exposes
normalized `start` and `end`. Handle missing or empty markers and validate duration before
driving the controller. Use stable item keys and a per-item playback decision in a scrolling
feed. Avoid keeping offscreen controllers active just to remember completion.

## Sources and rendering

- Use `Lottie.network` for trusted URLs with an error fallback. For untrusted downloads enforce
  size and time limits before passing bytes to `Lottie.memory`. Keep file APIs off web.
- For ZIP bundles check included JSON and relative images. With multiple animations select the
  intended entry via the installed `LottieComposition.decodeZip` decoder API. Check gzip support
  separately. A .lottie extension alone cannot guarantee theme or state-machine support.
- For missing layers or text, check export features, fonts, image paths, masks and merge paths
  against the player. Use `LottieDelegates` with exact layer key paths for dynamic values.
  Prefer a corrected export to per-frame workarounds.
- Reuse a provider or a loaded composition for repeated assets. Keep explicit loads outside
  build. Bound preloading, avoid global cache clears and distinguish parsed composition reuse
  from rendered frame caching.
- If first play stalls, measure parsing separately from paint. Check `backgroundLoading` and
  decoder transferability on the target runtime. For expensive repeats, try the composition
  frame rate and simpler artwork first.
- Compare `RenderCache.drawingCommands` or `RenderCache.raster` only for stable repeats. Raster
  memory grows with physical area and frame count. Dynamic delegates or scaling can invalidate
  cached output.

## Verify

Pump through load and the intended end state. Use bounded pumps for loops.
Check a rebuild, reduced motion and missing assets. For controlled playback also leave mid-load
and replay.
Profile cold and warm playback on the affected device only for performance claims.
