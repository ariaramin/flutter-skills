# Diagnose Flutter framework errors

Start with the first exception and the nearest relevant application frame. Later layout errors
often cascade.

## Constraints

- **RenderFlex overflow**. Locate the child exceeding the available main axis. Allow text to
  wrap or flex inside a bounded Row. Use scrolling only when the content should genuinely exceed
  the viewport.
- **Unbounded viewport**. Give a list the remaining height of a bounded Column with Expanded.
  Inside another scrollable prefer one sliver tree or an explicitly bounded child. Avoid
  shrink-wrapping a large list by default.
- **Non-zero flex with unbounded constraints**. Identify which ancestor removes the limit.
  Remove the conflicting flex or restore a finite extent before allocating remaining space.
- **Unbounded InputDecorator width**. Constrain the field within its Row or supply a finite
  width from the parent.
- **RenderBox was not laid out**. Find the earlier failed layout pass. Check incoming
  constraints and parent data with the inspector when the source is unclear.

## Lifecycle and scrolling

- **State changed during build**. Move mutation to the initiating event or lifecycle. Use a
  guarded post-frame action only when rendered geometry or a mounted overlay is required.
- **setState after dispose**. Cancel the producer and detach listeners. Guard async completion
  with mounted and request identity.
- **Controller attached to multiple scroll views**. Check inherited primary controllers and any
  API that expects exactly one position. Use independent controllers for independent offsets.

Reproduce the original failure under the same constraints or event timing. Check narrow width or
large text for layout fixes and route removal for lifecycle fixes.
