# Code Complete

Use these construction checks for a routine with tricky control flow, data handling or failure
cases.

## Before coding

- Identify inputs, output, side effects and invariants from a real caller. For a non-obvious
  algorithm try one normal example and one boundary case.
- Resolve uncertainty about units, valid ranges, nullability and ownership at the edge. Use a
  small sketch only if sequencing is difficult to reason about.

## Construct the routine

- Keep related operations together. Define variables close to use and initialize them on every
  reachable path. Use separate names for different meanings.
- Choose a representation that prevents invalid combinations. Give quantities explicit units and
  check rounding, overflow and precision where conversion occurs.
- Prefer clear positive conditions. Keep expensive or effectful predicates in the intended
  order. Use guard clauses when exits share no remaining obligations.
- Define loop progress and termination. Check empty, single and last elements. Avoid changing a
  collection during iteration unless the API explicitly supports it.
- Validate external data at runtime. Reserve assertions for internal assumptions. Translate
  failures at a boundary with enough context to recover.
- Acquire and release resources in matching scopes. Ensure errors and early returns cannot
  bypass cleanup.

## Verify

Choose inputs that exercise independent branches and boundary values. Compare results and side
effects, including partial failure.
Optimize only measured costs. Preserve a readable implementation or equivalent regression
fixtures when replacing a simple algorithm.
