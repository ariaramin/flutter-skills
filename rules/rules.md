# Flutter project defaults

## Scope the change

- Identify the requested outcome and existing project constraints. Start at the affected entry
  point, its direct callers and the nearest test or sibling implementation.
- Keep unrelated edits intact. Resolve routine choices from project evidence. Ask when a
  decision materially changes the public contract, data safety or scope and the answer is
  unavailable.
- Use the simplest change that addresses the actual cause. Avoid speculative abstractions, broad
  rewrites and new tooling for a local fix.

## Choose the implementation

- Follow the existing package layout, supported SDKs, analyzer options and generation workflow.
  In a new app organize code by feature and add shared infrastructure when consumers need it.
- Prefer existing widgets, theme roles, dependencies and platform capabilities. Add a package
  only when its benefit justifies platform setup, maintenance and privacy cost.
- Keep transient interaction in the widget. Use the existing state mechanism for shared
  decisions, async transitions or durable behavior. Separate data access when it coordinates
  sources or protects a useful contract.
- Make ownership explicit. Dispose owned resources, detach from replaced dependencies and cancel
  obsolete work. Check both UI lifetime and result freshness after awaits.
- Keep build methods free of requests and side effects. Use available constraints, localized
  text, directional layout, scalable typography and accessible actions. Preserve focus, keyboard
  use and reduced motion.
- Handle recoverable failures without losing valid data or edits. Prevent duplicate writes.
  Distinguish empty, loading, offline and failure states when the user can encounter them.

## Protect boundaries

Validate external data, file paths, links and platform results before use. Keep authorization on
trusted systems.
Protect credentials and personal data in storage, logs and diagnostics. Isolate users and
environments, including cached and pending work.
Preserve public APIs, persisted formats and release configuration unless changing them is part
of the task. Provide a migration and recovery path where needed.
Do not publish, deploy or perform destructive actions without authorization.

## Verify in proportion to risk

Format touched Dart code using the project toolchain. Run the smallest check that could expose
the failure.
For a visual adjustment inspect affected states. For behavior use a focused interaction or logic
test. Expand checks for shared contracts, migrations and native integrations.
Investigate performance from a reproducible symptom and compare under equivalent conditions.

Report the result, relevant checks and remaining uncertainty. Explain a trade-off when it
affects the user's decision.
