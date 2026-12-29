---
name: flutter-design-system-from-design-md
description: Translate DESIGN.md into Flutter design tokens, themes and shared components. Use when creating or migrating a reusable design system or reconciling a specification with existing UI foundations.
---

# DESIGN.md implementation

## Decide the integration surface

Read the relevant specification and inspect existing themes, component consumers, fonts, assets
and supported modes.
Keep a coherent design system in place. For a new app-local system use `lib/design_system/` when
it fits the project. Use a local package when independent consumers or an explicit distribution
boundary justify one.
Ask only if the integration choice is consequential and unresolved.

## Map design intent

- Match primitives to semantic roles and existing `ColorScheme`, `TextTheme` and component
  themes. A shared semantic value should have a single definition. Keep one-off values local.
- Add a typed immutable `ThemeExtension` for roles ThemeData cannot express. Implement complete
  `copyWith` and `lerp` and register it in every supported mode. Expose missing registration in
  tests instead of silently substituting a second theme.
- Map real font assets and weights. Derive spacing, shape, motion and responsive behavior from
  the specification. Resolve token conflicts before migrating consumers. Flag missing source
  values.
- Start with one representative component and a real call site. Prefer a themed framework
  control when it matches. For custom primitives preserve focus, hover, pressed, disabled, busy,
  error and selected behavior where applicable.
- Support keyboard activation, localized semantics, visible focus, contrast, minimum targets,
  large text, directional spacing and reduced motion. Anchor overlays to the right Navigator and
  restore focus on close.

## Check adoption

Verify a real screen in the affected modes and widths. Test the important interaction and ensure
old consumers remain compatible. Migrate in slices without maintaining two competing token
sources.
For custom controls, overlays or theme interpolation see [implementation
details](references/flutter_implementation_playbook.md).
