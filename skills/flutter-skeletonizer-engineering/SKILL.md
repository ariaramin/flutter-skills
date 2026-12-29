---
name: flutter-skeletonizer-engineering
description: Implement loading placeholders with Skeletonizer in Flutter. Use for matching final layout, annotation selection, fake data isolation, inaccessible loading states or expensive hidden descendants.
---

# Skeletonizer loading states

Use a skeleton when the final geometry is predictable. For a short operation prefer existing
feedback. During refresh keep usable content visible. Give empty, error and offline results
their own states.

## Build the placeholder

- Skeletonizer transforms painting of a laid-out tree. Supply enough presentation-only sample
  rows to establish realistic dimensions. Never insert fake data into models, analytics,
  navigation, accessibility labels or persistence.
- Reserve the same image ratio, spacing and text lines as the result. Use lazy children for long
  lists. Avoid placeholders that create network requests or invalid URLs.
- Use `Skeleton.keep` for content that remains visible, `Skeleton.ignore` to hide paint,
  `Skeleton.leaf` for one compound shape and `Skeleton.unite` for nearby shapes.
- Use `Skeleton.replace` or conditional construction for images, video, charts and platform
  views. Hiding paint alone leaves build work and side effects active. For custom painters see
  [annotation choices](references/02-annotations-components-lists.md).

## Control interaction

Disable placeholder taps and focus, suppress fake semantics and announce loading once. Preserve
a real cancel action outside the disabled subtree.
Use a static effect under reduced motion. Check contrast in supported themes. For expensive
shimmer see [effect profiling](references/03-effects-accessibility-performance.md).

Verify loading to success, failure and empty, plus refresh with existing data. Check that no
fake value triggers I/O and the transition preserves scroll position.
