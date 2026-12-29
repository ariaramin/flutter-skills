---
name: flutter-video-player-production-engineering
description: Add or debug Flutter video_player playback. Use for controller lifecycle, network streams, platform codec differences, buffering, fullscreen transitions and resource limits in video feeds.
---

# Video playback

## Own the player

- Choose the installed `VideoPlayerController` constructor for assets, network URIs or supported
  files. Validate untrusted sources and restrict credential forwarding. Keep file-only
  constructors off web.
- Create the controller outside build and reuse its `initialize()` future. Render a bounded
  poster until ready. Check initialization errors, mounted state and controller identity before
  using dimensions or starting playback.
- Keep the aspect ratio stable. Listen only where playback state changes the UI. Distinguish
  buffering, paused, ended and failed states. Provide accessible play, pause, seek and captions
  where available.
- On replacement detach listeners, retire the old controller and ignore stale completions.
  Dispose owned controllers including failed initialization paths. Share a single owner during
  fullscreen transitions.
- Pause when hidden or backgrounded unless background playback is explicitly supported. Resume
  only when prior user intent and audio focus allow it. Bound active players and texture count
  in lists. For recycling see [video feeds](references/04-performance-and-feeds.md).

## Diagnose playback

Check container and codec separately, platform decoder support, TLS, response type, byte ranges,
URL expiration and seeking. On web check CORS and autoplay restrictions. Avoid disabling
platform transport security.
Use [platform formats](references/02-platforms-and-formats.md) for device-only failures and
[network playback](references/03-network-and-web.md) for stalls.

Test a supported and unsupported source, interruption, seek, route exit during initialization
and repeated scrolling on affected hardware.
