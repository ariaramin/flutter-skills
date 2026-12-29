---
name: figma-to-flutter-expert
description: Translate a Figma frame, node export or measured mockup into responsive Flutter UI. Use for layout mapping, asset extraction, typography matching and visual regression against a supplied design.
---

# Figma to Flutter

## Establish the target

- Identify the requested frame, variants, viewport and interaction states. Inspect relevant
  nodes, Auto Layout, constraints, variables and actual assets when available. Mark screenshot
  estimates and missing fonts or states.
- Find the closest screen, component, theme and localization resources. Reuse their behavior and
  tokens. Resolve discrepancies with the design before changing shared defaults. For nested
  variants see [node inspection](references/figma-inspection.md).
- A logical Figma unit normally maps to one Flutter logical pixel at the reference viewport.
  Flutter handles device pixel ratio. An exported bitmap at 3× needs the intended layout size,
  not three times the padding.

## Map constraints

| Design intent | Flutter decision |
| --- | --- |
| Hug contents | Natural child size or minimum main axis |
| Fill remaining space | Flexible or Expanded inside bounded Flex |
| Auto Layout gap | Existing spacing token, padding or explicit gap |
| Wrapping chips | Wrap with separate run spacing |
| Overlay tied to an edge | Stack with directional alignment and a bounded parent |
| Repeated scroll content | Lazy list or slivers with one scroll owner |

- Use parent constraints for component adaptation and window size for page-level choices. Avoid
  scaling all measurements by screen width. For unknown breakpoints see [adaptive
  layouts](references/responsive-cross-platform.md).
- Match font file, weight, line wrapping and baseline before compensating with offsets. Convert
  explicit line height to `lineHeight / fontSize` and percentage tracking to a logical distance.
  Leave natural metrics when the design uses automatic leading.
- Check gradients, clipping, shadow spread, icon optical bounds and image fit. Preserve
  intrinsic aspect ratios. For difficult layer mappings see [widget
  mapping](references/design-to-widget-mapping.md).
- Use real controls with focus, semantics and sufficient tap targets. Preserve text scaling,
  safe areas, keyboard avoidance and RTL order. Mirror directional artwork only when
  appropriate.

## Compare

Capture at the same logical size, pixel ratio, fonts, locale, data and animation state.
Compare geometry first, then line breaks, color and raster details. Check narrow and wide
layouts and a long translation.
For repeatable diffs see [the screenshot workflow](examples/visual-regression-workflow.md).
State which views were actually compared.
