---
name: flutter-go-router-engineering
description: Configure go_router route trees, redirects, browser history and nested navigation. Use for URL reconstruction, guarded routes, tab stacks, back behavior and migration of existing paths.
---

# go_router

## Define the route contract

- Trace the current `GoRouter` instance, route hierarchy, Navigator keys and direct callers.
  Keep router identity stable through rebuilds. Check installed APIs before using guards, typed
  routes or restoration options.
- Preserve published URLs and redirect old paths during migrations. Put durable identity in path
  parameters and optional view state in query parameters. Read `state.pathParameters` and
  `state.uri` on current versions. Validate input and resolve missing resources safely.
- Treat `extra` as optional in-memory context. A fresh launch or shared URL must work without
  it. Encode by URI component and constrain return destinations to known internal paths.

## Select history and ownership

- Use `go` to represent a destination stack and `push` for an intentional additional page with
  Back or a result. Check browser history explicitly for replacement and imperative navigation.
- Use `ShellRoute` for shared chrome. Choose `StatefulShellRoute` only when branches retain
  independent stacks. Decide whether reselecting a tab resets its stack. Give each Navigator a
  unique stable key and route full-screen pages to the intended parent.
- Preserve unsaved changes and platform back gestures. Branch retention does not imply process
  restoration. See [page identity and
  restoration](references/03-pages-restoration-typed-security.md) for those requirements.

## Guard without loops

Derive redirects from available state. Start async work outside redirects and refresh the router
when relevant state changes.
Handle unknown, signed-out and signed-in states. Return null when stable. Reject external or
looping return paths and check server authorization independently.
For guard ordering or shell transitions see [redirects and
branches](references/02-auth-shell-navigation.md).

Test direct entry, malformed parameters, sign-in return, tab switching, system Back and web
reload where supported. Check old bookmarks after a path change.
