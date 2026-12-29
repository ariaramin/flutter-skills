# The Pragmatic Programmer

Apply these decisions when requirements are uncertain or change would be expensive to reverse.

## Reduce uncertainty

- Translate a vague request into an observable outcome using an existing caller or example. Ask
  about conflicting product decisions when project evidence cannot resolve them.
- For uncertain integration, build a thin working path through the real boundary. Verify the
  riskiest assumption before expanding coverage.
- For a throwaway experiment, isolate disposable inputs and record what it proved. Reassess
  correctness, failure handling and security before reusing prototype code.

## Keep choices reversible

- Give a business fact one authoritative representation. Derive secondary forms where practical.
  Avoid coupling separate policies simply because they currently look alike.
- Isolate volatile decisions where replacement would otherwise affect several consumers. Prefer
  a small function or existing adapter until multiple implementations actually matter.
- Choose vocabulary from the problem domain. Keep configuration explicit and validated. Never
  hide secrets in public configuration.
- Automate a repeating error-prone procedure when the saved effort and reliability justify
  maintenance. Prefer an existing command over a new wrapper.

## Close the feedback loop

Check assumptions at the boundary. Use assertions for programmer invariants and runtime checks
for external values.
Handle failures near the owner that can recover. Preserve useful error context and release
resources after partial work.
Verify the actual outcome with a focused example. State what remains uncertain when a dependency
or environment cannot be exercised.
