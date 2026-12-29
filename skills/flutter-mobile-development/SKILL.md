---
name: flutter-mobile-development
description: Implement a Flutter screen, small widget change, form interaction or feature in an existing mobile app. Use for everyday layout, local state, Cubit wiring and user-visible behavior.
---

# Flutter feature changes

## Start at the interaction

Find the target widget, its direct owner and one nearby example. Identify the visible change,
affected states and existing test.
For a color change use the existing theme role or local component override. Change a shared
token only if all consumers should change.
For layout problems trace the incoming constraints before adding wrappers or fixed sizes.

## Keep state close

- Keep focus, expanded state and password visibility local. For a password toggle preserve the
  text controller, selection and focus, switch `obscureText` and localize the action label.
  Never log the value.
- Use an existing Cubit or equivalent for shared decisions, asynchronous feature state or
  behavior that needs independent tests. A simple Cubit can expose one intent and immutable
  state. Add events only when they solve a coordination problem.
- Give state creation and cleanup to the same owner. A provider creating a Cubit can close it. A
  borrowed instance remains with its original owner. Keep one-shot navigation and messages out
  of build.
- Reuse existing services and data boundaries. For a new app start with a small feature folder
  and explicit dependencies. Add a repository when coordinating data sources or isolating an
  external contract.

## Preserve the surrounding experience

- Follow the existing component, spacing, typography and localization conventions. Use
  directional padding, visible focus and accessible targets. Check available width, large text
  and keyboard insets where relevant.
- Start requests at an action or lifecycle boundary. Prevent duplicate submits and ignore
  canceled or superseded results. Check mounted before using context after awaits. Dispose owned
  controllers and subscriptions.
- Distinguish loading, no results, stale data and retryable errors when the feature can
  encounter them. Preserve input during retries. Keep permissions contextual and support denial.

Verify the changed interaction at its smallest boundary. For a style edit inspect affected
states. For a form exercise typing and focus. For a Cubit test the relevant transition and its
rendered result.
