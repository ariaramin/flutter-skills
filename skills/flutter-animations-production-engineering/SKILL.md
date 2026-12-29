---
name: flutter-animations-production-engineering
description: Choose or repair Material transitions from Flutter's animations package. Use for OpenContainer, SharedAxisTransition, FadeThroughTransition, FadeScaleTransition and PageTransitionSwitcher when replacing related content, switching destinations or opening a container.
---

# Material transitions

## Match the relationship

- For one property change use the existing implicit animation. For an ordinary crossfade try
  `AnimatedSwitcher`. Add the package only when the interaction needs its transition semantics.
- Use `OpenContainer` for an expanding surface that becomes a destination. It pushes a route.
  Avoid a second navigation on the same tap. If a declarative router must own URLs, restoration
  or history, wrap its page transition instead.
- Use shared axis for a meaningful sequence or hierarchy. Derive forward and reverse from actual
  navigation. Check horizontal movement in RTL.
- Use fade through for peer destinations with no sequential relationship. Use fade scale for a
  small transient surface. Preserve modal dismissal and focus return.

## Wire identity and state

- `PageTransitionSwitcher` uses child type and key to distinguish replacement from an update.
  Key by stable content identity. Pass both primary and secondary animations to the transition
  and choose `reverse` deliberately.
- Incoming and outgoing subtrees may coexist. Avoid duplicate global keys, focus owners and
  subscriptions. Keep outgoing actions inaccessible and avoid duplicate semantics.
- Keep transition builders pure. With `OpenContainer` choose the correct Navigator, handle
  nullable close results once and check mounted after awaiting. See [navigation
  patterns](references/02-patterns-navigation.md) for nested routes and custom triggers.
- Respect reduced motion while preserving the destination and state change. For clipping or
  contrast during overlap see [accessible rendering](references/03-accessibility-rendering.md).

Pump through start, midpoint and completion. Exercise rapid reversal, Back, reduced motion and
focus transfer. Verify one route and one result.
