---
name: flutter-svg-engineering
description: Render, theme or troubleshoot SVGs with flutter_svg. Use for SvgPicture assets, tinting, semantics, missing paths, unsupported vector features or repeated SVG parsing costs.
---

# Flutter SVG rendering

- Inspect the source's viewBox, dimensions, paths, masks, fonts and external references. For
  missing features compare with a trusted renderer. Simplify the export or use an appropriate
  raster when fidelity requires it.
- Use `SvgPicture.asset` for registered assets, `.memory` or `.string` for controlled content
  and `.network` only with a trusted source and failure behavior. Keep file IO off web.
- Reserve dimensions and choose a fit before loading. Check clipping and alignment. Avoid
  enabling overflow to hide an incorrect viewBox.
- For a monochrome icon use `ColorFilter.mode(color, BlendMode.srcIn)` where supported. Preserve
  multicolor artwork. For selective replacement see [color mapping and
  layout](references/01-api-layout-theming-accessibility.md).
- Give informative artwork a localized semantics label and exclude decoration. Mirror only
  directional icons. Keep the parent's hit area usable.
- Bound untrusted input size and complexity before parsing. Restrict remote destinations and
  external resource references. Avoid embedding raw user text in SVG XML. Provide a stable
  placeholder and accessible fallback.
- Keep provider identity stable. Network loading does not promise offline retention. For
  expensive repeated graphics compare a simplified asset, supported precompiled vector format
  and raster strategy on target hardware. See [rendering and
  caching](references/02-caching-rendering-performance-security-platforms.md) before changing
  formats.

Check the actual asset at the intended sizes in light, dark and RTL states. For dynamic sources
include malformed input and failure recovery.
