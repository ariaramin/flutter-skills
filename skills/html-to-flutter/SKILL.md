---
name: html-to-flutter
description: Rebuild an HTML, CSS or JavaScript page as native Flutter widgets. Use for translating DOM structure, CSS layout, responsive rules, forms and browser interactions into Flutter behavior.
---

# HTML and CSS migration

## Establish parity

Inspect the requested route, markup, computed styles, breakpoints, fonts, assets and relevant
scripts. Capture the visible states and interaction contract before rewriting.
Identify browser-specific dependencies, form destinations, validation, keyboard order and error
paths. Preserve source files and use one representative slice.

## Translate layout by intent

- Map document flow to constrained rows and columns. Use Wrap for wrapping flow, lazy grids for
  repeated cells and Stack only for true overlap. Assign one scroll owner per region.
- CSS flex growth, intrinsic sizing, box sizing and collapsing margins do not map mechanically.
  Resolve available space first. Use LayoutBuilder for parent constraints. See [layout
  mapping](references/layout-responsive.md) for grid and breakpoint edge cases.
- Map semantic colors, typography and states to existing components. Check actual font metrics
  and asset density. Preserve directionality, zoom or text scaling, focus indicators and
  alternatives to hover.
- Replace clickable containers with accessible controls. Keep interaction state local and
  dispose controllers. For forms or responsive navigation see [behavior
  mapping](references/ui-behavior.md).
- Preserve request semantics and server validation. Treat imported content and URLs as
  untrusted. Avoid running embedded scripts or rendering arbitrary HTML. Use a web surface only
  when a required browser capability cannot be rebuilt safely.

Compare matching viewports, long content, keyboard traversal, validation, loading, success and
failure. Document any browser-only behavior that remains unmatched. For systematic visual
differences see [parity checks](references/validation-debugging.md).
