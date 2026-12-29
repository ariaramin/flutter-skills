# Refactoring.Guru decision guide

Use a [refactoring technique](https://refactoring.guru/refactoring) for an observed maintenance
problem.
A smell is a prompt to inspect the surrounding behavior. Avoid converting every occurrence into
a new class.

## Match the pressure

| Observation | Try first | Escalate only when |
| --- | --- | --- |
| Long method with several purposes | Name a decision and extract one cohesive step | The step owns a distinct invariant or lifetime |
| Long argument list | Remove unused or derivable inputs | Values travel together and need validation as a group |
| Large class | Group related behavior and identify actual clients | Responsibilities change independently |
| Repeated primitive checks | Validate at entry | A unit or identifier needs the same rules across consumers |
| Deep conditionals | Use guards or an exhaustive switch | Independently changing policies justify a Strategy |
| Repeated conditional construction | Use a named constructor or function | Multiple call sites must select compatible products |
| Feature envy | Move the calculation near the data | Moving it reduces coupling without violating ownership |
| Divergent change | Separate unrelated decisions | Different clients require independent contracts |
| Shotgun surgery | Centralize the shared invariant | Edits stem from one rule rather than similar syntax |
| Delegation chains | Expose the actual operation | A facade can hide real coordination |
| Refused inheritance | Delegate the needed behavior | Substitution would otherwise violate caller expectations |
| Speculative abstraction | Inline the unused indirection | Verify external consumers before removing a public seam |

## Keep transformations safe

- When extracting or inlining, preserve call count, evaluation order, captured variables, early
  exits, cleanup and exception timing.
- When moving members, check visibility, dependency direction, object identity and overrides.
  Keep compatibility for external callers.
- When replacing conditionals, test every relevant combination, default and short-circuit
  behavior. A stable two-way choice rarely needs polymorphism.
- For data changes distinguish renaming an internal property from changing serialized keys,
  schema IDs or public fields. Migrate persisted contracts deliberately.
- Before removing code check indirect consumers such as generated registration, reflection,
  routing and serializers.

Exercise the affected behavior before and after the change. Stop when the maintenance problem is
resolved.
