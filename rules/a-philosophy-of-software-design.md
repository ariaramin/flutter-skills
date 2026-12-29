# A Philosophy of Software Design

Use these decisions when a change is hard to understand or spreads across unrelated modules.

## Find the complexity

- Trace a representative change. Identify knowledge repeated across callers, implicit ordering
  constraints and surprising dependencies.
- Distinguish essential domain complexity from incidental setup. A short method can still force
  every caller to understand its internals.
- Treat comments explaining how to call a fragile sequence as evidence that the interface may
  expose too much.

## Reduce knowledge at the boundary

- Hide a volatile decision behind the module that understands it. For example, let a storage
  owner handle key format and migration together when every caller needs the same policy.
- Prefer a simple interface that performs substantial coherent work. Inline forwarding layers
  when they add no policy, isolation or compatibility.
- Move setup and recovery into the owner when it can resolve them correctly. Leave decisions
  visible when callers must choose between materially different outcomes.
- Define normal absence as an ordinary result when appropriate. Keep authorization denial,
  unexpected corruption and failed writes distinguishable.
- Use a general interface when actual variants share the same invariant. Avoid configurable
  machinery for hypothetical variation.

## Check the improvement

Compare two candidate interfaces only when the trade-off matters. Count the decisions a real
caller must now make.
Document non-obvious guarantees, lifetime and failure behavior at the interface. Test that a
caller can change independently without relying on hidden details.
