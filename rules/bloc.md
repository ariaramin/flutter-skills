# Bloc and Cubit

## Choose the smallest owner

- Keep ephemeral widget concerns such as focus, expansion and password visibility local.
- Use a Cubit for a feature with direct intents and observable state. Choose Bloc when events
  and their ordering or transformation need explicit modeling. Follow existing naming
  conventions for subjects, states and past-tense events.
- Inject the data or policy dependency the feature actually uses. Keep Flutter context and
  presentation effects outside business decisions. Share a data source or move coordination up
  when two blocs would depend on each other.

## Model transitions

- Use a value with fields for independent dimensions and mutually exclusive variants for
  incompatible states. Preserve previous data during recoverable refresh when useful.
- Keep snapshots immutable, including collections. Include observable properties in equality.
  For nullable copies distinguish clearing a value from leaving it unchanged.
- Define concurrency per action. Latest-result behavior suits search, serialization suits
  dependent writes and ignoring repeated taps can protect an in-flight submit.
- Bloc event handlers can overlap, including across event types. A transformer on one event type
  cannot serialize a whole workflow. Cancel obsolete work and guard stale successes and
  failures. Await work that emits within a handler.

## Wire the view

- `BlocProvider(create: ...)` owns the created instance. `BlocProvider.value` exposes an
  existing instance whose original owner closes it.
- Use `context.read` for callbacks and a builder or watch for rendered state. Select stable
  immutable slices when a consumer only needs one part.
- Keep builders pure. Use a listener for navigation, dialogs and messages. Check the transition
  so an unrelated state update cannot replay an effect. Handle initial state separately where
  needed.
- Cancel owned timers and subscriptions in close. Prevent callbacks after teardown and release
  dependent services in the right order.

Test the initial value and the meaningful success or failure sequence with the project's test
tools.
Include an out-of-order result for competing requests and one widget interaction when effects or
provider scope changed.
