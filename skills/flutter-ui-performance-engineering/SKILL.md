---
name: flutter-ui-performance-engineering
description: Optimize Flutter's rendering pipeline when frame evidence or a focused UI review implicates rebuilds, layout, painting, compositing, scrolling, raster cost or input-to-display latency.
---

# Flutter rendering work

## Isolate the expensive stage

Use a profile trace of the affected interaction on the target renderer and refresh rate.
Compare UI and raster durations independently against the frame interval. Inspect
`FrameTiming.totalSpan` for queuing when both fit. It does not measure the entire path from
physical input to display.

## Reduce work where it occurs

- **Build**. Trace invalidation to the listener. Narrow dependencies to fields actually
  rendered. Reuse a stable child in builders and avoid starting I/O on rebuild. A rebuild count
  alone is insufficient evidence of a slow frame.
- **Layout**. Inspect intrinsic passes, shrink-wrapped lists and nested scrolling. Prefer lazy
  children with a single scroll owner. Use known extents only when text scaling and actual item
  heights permit.
- **Paint**. Limit a painter's invalidation to its drawing inputs. Use a repaint listenable for
  paint-only changes. Keep semantics updates correct. Add a repaint boundary only when expensive
  neighbors repaint at different rates and layer memory is acceptable.
- **Raster**. Isolate offscreen layers, repeated clips, opacity groups, blur area, shadows and
  texture uploads. Compare a smaller filter region or a right-sized decode. Preserve blend
  ordering and clipping where visible.
- **Composition**. For platform views, keyboard animation or window resizing, check native
  composition and changing constraints. Test real device input, scrolling and focus. A transform
  can change hit testing or clipping.

Use [the rendering guide](references/production-guide.md) for renderer-specific diagnostics,
frame instrumentation or platform-view experiments.
Search only the relevant heading, such as `iOS Platform Views` or `Web Performance`.
Compare the same trace after one change. Verify visual parity, semantics, latency and frame
tails at the affected refresh rate.
