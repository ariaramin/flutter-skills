# Working Effectively with Legacy Code

Use for a risky change where existing behavior is unclear or a dependency prevents focused
testing.

## Characterize the behavior

1. Trace the requested change to the nearest observable result. Include indirect callers,
   persisted data, errors and side effects that matter.
2. Capture one representative input and outcome using the existing harness, a safe fixture or a
   boundary observation. Remove incidental timestamps and unstable ordering only when
   irrelevant.
3. Distinguish required behavior from a known bug. Preserve unaffected behavior and write the
   intended expectation for the defect.
4. If isolation is difficult, choose the narrowest point where input or output can be
   controlled. Avoid redesigning the subsystem to make a test possible.

## Choose a seam

- For time, randomness or a global lookup pass a value or callable at the nearest decision.
  Avoid a service graph for one variable.
- For an expensive constructor separate creation from use or pass an existing instance. Keep
  production defaults and disposal ownership intact.
- For a hard external call wrap the smallest operation. Prefer an existing fake, fixture or test
  server. Keep at least one check of the real contract when feasible.
- For a dangerous long routine add independent behavior in a small tested function or wrap a
  stable entry point. Preserve ordering, exceptions and cleanup.
- Use subclass overrides only when the original design supports substitution and construction
  cannot invoke uninitialized behavior.

## Change and verify

Keep mechanical moves distinct from behavior changes. Compare the same inputs and meaningful
side effects.
Check compatibility with older state and the nearest caller. Remove temporary seams once direct
tests cover the intended behavior.
When automation is unavailable, document the exact manual observation and remaining risk.
