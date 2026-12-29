---
name: flutter-get-it-injectable-dependency-injection
description: Configure or repair get_it and injectable registrations. Use for dependency lifetimes, asynchronous readiness, generated composition, named bindings, session scopes and cleanup in Flutter.
---

# Dependency lifetimes

Use direct constructor parameters for a small graph. Keep existing locator access at the
composition boundary where possible. Resolve a dependency once and pass it to the consumer.

## Pick the owner

| Lifetime | Typical choice |
| --- | --- |
| One per screen or operation | Factory, with disposal by the consumer that creates it |
| Shared app resource | Singleton or lazy singleton with registered teardown |
| Signed-in account | Scoped registration released during account change |
| Runtime value such as record ID | Constructor argument or supported factory parameter |

- Trace the actual registration, generated initialization call and resolution. Avoid registering
  the same binding manually and through injectable. Check environment filters and names for
  missing or ambiguous implementations.
- Use eager or pre-resolved initialization only for prerequisites. Express real readiness
  dependencies. Await the needed async registrations before synchronous resolution. Bound waits
  and diagnose cycles or a missing ready signal instead of adding delays.
- Break dependency cycles by moving orchestration to the caller. Lazy lookup can postpone the
  same cycle until runtime. For async setup see [readiness and
  scopes](references/02-async-scopes-disposal.md).
- When a provider owns a fresh Cubit it closes it. Borrow shared instances without transferring
  disposal. For logout stop work, dispose consumers before services, await scope removal and
  prevent old responses entering the new session.
- Regenerate after annotation changes using existing tooling. Inspect changed bindings without
  editing generated output. For startup or test overrides see [composition
  examples](references/03-integrations-startup-testing.md).

Resolve the affected graph in its real environment. Check expected identity, readiness failure,
exactly-once cleanup and fresh state after resetting the test scope.
