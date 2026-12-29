# Clean Architecture decisions

Use this rule to protect an established architecture or isolate a concrete business policy from
volatile infrastructure.

## Choose a boundary

- Trace the policy, its inputs, side effects and affected callers. Keep a simple feature local
  when the presentation and data APIs already express the requirement.
- Protect stable decisions from transport, database and widget details. Add an inward-facing
  contract when policy would otherwise depend on an external mechanism that must vary or be
  isolated.
- Keep a repository when it owns source selection, consistency, persistence or a meaningful test
  seam. Avoid creating a separate interface and implementation merely to forward calls.
- Introduce a use case for shared business rules, multi-source coordination or a transaction
  with a clear outcome. A single direct call can stay with its owner.
- Map DTOs at a boundary when wire formats, nullability, security or versioning differ from the
  internal model. Share a value type when it already represents both contracts safely.

## Wire dependencies

- Keep policy independent of concrete adapters. Assemble implementations at the application
  boundary. Constructor injection is enough for a small graph.
- Place framework lifecycle and rendering concerns with the UI. Translate external failures
  where their meaning is known and localize user messages at presentation.
- Enforce access rules on the trusted side. Preserve account scope and transaction boundaries
  when data crosses modules.
- Split packages or services only for demonstrated ownership, deployment, reuse or build
  isolation. Consider failure modes and coordination cost before introducing a process boundary.

## Evolve safely

When an existing project uses layers, follow the relevant slice. Add missing structure only for
a responsibility the change introduces.
Check dependency direction, old callers and observable outcomes. Test the policy independently
when useful and exercise the adapter contract at least once when it changes.
