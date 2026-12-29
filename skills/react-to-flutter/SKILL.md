---
name: react-to-flutter
description: Migrate a React or TypeScript web component, route or application slice into Flutter. Use for mapping hooks, context, stores, effects, browser routing and client data contracts.
---

# React to Flutter

## Follow one source journey

Trace the selected route through components, props, hooks, store selectors, request types and
tests. Check actual CSS, assets and supported widths. Preserve the source and capture expected
loading, empty, success, error and back behavior.
Work in independently verifiable slices. Flag missing contracts instead of inventing APIs.

## Translate ownership

- Props become explicit inputs and callbacks. Keep derived values computed from the current
  inputs. Use local State for transient interaction. Reuse the target's existing shared state
  mechanism only for genuinely shared state.
- Translate effects by lifetime. Initialize once in `initState`, respond to changed inputs in
  `didUpdateWidget` and inherited dependencies in `didChangeDependencies`. Detach old sources
  and release owned subscriptions in `dispose`.
- Preserve cancellation, deduplication and stale-result handling from the source. Never start a
  request in build. Recheck mounted and request identity before UI updates.
- Check TypeScript optional fields, nullability, enums and API failure shapes against actual
  payloads. Validate external data at runtime. Avoid copying browser token storage into a native
  app without reviewing security.
- Preserve URL parameters, redirects, refresh and history. Handle unavailable browser APIs
  explicitly. Map layout constraints instead of copying every DOM node or pixel coordinate.
- Keep semantic controls, keyboard shortcuts, focus order, localization, RTL and large text. Use
  existing theme roles before creating tokens.

Compare the same fixture and interactions in both versions. Test route reentry, a failed request
and unmount during work. Use target-specific checks for native dialogs and platform views. State
any missing parity.
