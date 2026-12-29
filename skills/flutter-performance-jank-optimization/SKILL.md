---
name: flutter-performance-jank-optimization
description: Diagnose unexplained Flutter jank, slow startup or a performance regression. Use to reproduce a hitch, classify the bottleneck and compare a targeted fix with a baseline.
---

# Diagnose a performance regression

## Reproduce the symptom

- Define one action and its observable delay. Separate cold launch, first use and repeated
  steady-state work. Record device, refresh rate, build mode, renderer and data size.
- Use representative hardware in profile mode for tracing and release-like artifacts for startup
  claims. Debug timing, emulators and a single frame cannot establish production performance. On
  web use the relevant browser timeline.
- Capture a short trace around the action. For frame delivery the interval is `1000 / Hz` ms.
  Compare UI and raster stages separately because they pipeline. Look at missed frames and tail
  durations, not only average FPS.

## Follow the evidence

| Observation | Next check |
| --- | --- |
| UI spikes | Inspect CPU samples, synchronous parsing, builds, layout and excessive listener work |
| Raster spikes | Isolate image upload, shader or pipeline setup, filters, large repaint regions and platform views |
| Timely stages but slow response | Check frame queuing, event loop, plugin boundary, network and time to first useful content |
| Periodic pauses | Correlate allocation bursts and GC with the trace before looking for retained objects |
| First use only | Separate lazy initialization, storage, decoding and graphics warm-up from repeated costs |

- Change one cause at a time. Defer nonessential startup work without moving the same stall to
  first input. Never defer required session or security checks.
- For an animation compare first and repeated playback, then isolate the animating subtree. Keep
  duration and visual requirements fixed. Avoid changing state management or adding a cache to
  treat an unidentified spike.
- For scroll-specific work see [list and layout
  profiling](references/02-build-layout-scroll-images.md). For cold start see [startup and
  CPU](references/03-rendering-cpu-memory-startup.md). For browser differences see [web
  measurement](references/04-web-desktop-efficiency-testing.md).

Repeat the same scenario and compare like-for-like samples. Check responsiveness, memory and
visible behavior for trade-offs. If profiling is unavailable identify the hypothesis and the
trace needed to confirm it.
