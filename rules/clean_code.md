# Readable code

## Make intent visible

- Name a function for its observable result or action. Give variables domain meaning and units.
  Replace a misleading name before adding a comment to explain it.
- Keep a function at one level of abstraction when that helps the reader. Extract a cohesive
  decision, repeated invariant or independently tested calculation. Leave an obvious single-use
  expression inline.
- Make inputs and side effects visible. Avoid hidden writes in getters, validation or
  formatting. Use guard clauses when they clarify error paths without changing cleanup or
  evaluation order.
- Replace a flag when it selects unrelated responsibilities. For a genuine binary option prefer
  a descriptive named argument.

## Manage change

- Share code when the same policy must evolve together. Similar-looking UI or data with
  different owners can remain independent.
- Add a type when values travel together under a common invariant. Avoid a wrapper that only
  forwards every member.
- Prefer composition for independently changing behavior. Use inheritance when callers can
  substitute every implementation without special cases.
- Keep external data conversion near the boundary. Preserve error context and make recovery
  explicit. Avoid returning a valid-looking placeholder after an unexpected failure.

## Maintain the contract

Use comments for constraints, trade-offs and unusual edge cases. Remove obsolete explanations
when behavior changes.
Preserve public semantics, serialized values and resource ownership. Exercise the changed
decision through its caller. A test should fail if the old bug returns.
