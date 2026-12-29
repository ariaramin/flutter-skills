---
name: flutter-permission-handler-engineering
description: Handle runtime permission requests and settings recovery with permission_handler. Use for platform declarations, limited access, permanently denied states, revocation and permission checks after resume.
---

# Runtime permissions

## Decide whether to request

Start from the actual capability and supported OS versions. Prefer system pickers, delegated
capture and scoped access when they satisfy the feature.
Check the resolved plugin and native implementation. A declaration, a runtime grant and an
enabled device service are separate conditions.

- Android requires the relevant merged manifest entries and OS-specific runtime permissions.
  Check target SDK, scoped storage, selected media, notification changes and foreground before
  background location. For API differences see [Android permission
  mapping](references/02-android-permissions.md).
- Apple requires accurate usage strings and applicable capabilities. Match CocoaPods macros or
  Swift Package Manager setup to the installed version. Check restricted and limited access. For
  Apple, browser or desktop differences see [platform
  capabilities](references/03-apple-web-desktop-and-capabilities.md).

## Request at the action

1. Read current status when the feature is requested. Explain the need in context. Serialize
   prompts and request only the permissions needed now.
2. For granted access try the operation and handle OS failure. For limited or provisional
   results offer supported functionality and explain the constraint. Avoid treating every
   non-granted status identically.
3. For denial preserve the user's work and offer an alternative. For permanent denial offer
   Settings when appropriate. For restrictions avoid repeated prompts that cannot succeed.
4. Opening Settings does not prove a grant. Recheck on resume and after the dialog or picker
   flow returns. Guard duplicate callbacks and stale actions. Detach observers and check mounted
   before feedback.
5. Handle revocation while active. Release restricted resources and avoid retaining data beyond
   the accepted purpose.

Exercise fresh grant, denial, repeated denial, Settings return and revocation on affected OS
versions. Mock state transitions separately from native prompt verification.
