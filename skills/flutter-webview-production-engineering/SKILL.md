---
name: flutter-webview-production-engineering
description: Embed web content with webview_flutter. Use for WebViewController lifecycle, navigation restrictions, JavaScript bridges, session isolation, native permissions and embedded browser behavior in an existing Flutter application.
---

# Embedded web content

## Minimize the surface

Use a system browser for ordinary external pages and the provider-supported system flow for
authentication.
For embedded content check the resolved platform implementations, required origins and exact
native capabilities.
Create a stable `WebViewController`, configure restrictions and `NavigationDelegate` before
loading, and render via `WebViewWidget` on the modern API.

## Enforce the trust boundary

- Parse and allowlist the initial URL and subsequent navigations by HTTPS scheme, exact host,
  port and permitted path. Reject credentials, unexpected schemes, unsafe redirects and
  arbitrary file access. Never bypass certificate errors.
- A navigation delegate cannot enforce all subresources or iframe security. Apply server-side
  content policy, restrict mixed content and isolate untrusted pages from privileged sessions.
- Leave JavaScript disabled unless needed. Expose a narrow channel only to controlled content.
  Validate operation, payload size, types and authorization. If sender origin cannot be
  established avoid privileged bridges. Never evaluate untrusted strings as code.
- For HTML construction use contextual escaping and sanitize permitted markup. Keep secrets out
  of URLs, injected scripts, messages, logs and crash reports.
- Deny unexpected camera, microphone, file and location requests. Require both app permission
  and trusted origin with explicit user intent. For platform permission flows see [browser
  capabilities](references/03-browser-ux-platform-capabilities.md).
- Define cookie and site-storage ownership. Clearing cache alone does not log out. Invalidate
  server sessions and remove account data without disrupting unrelated web views. For isolation
  see [sessions and bridges](references/02-web-security-session-bridge.md).

## Manage navigation and teardown

Check web history before popping the app route. Distinguish main-frame errors from subresource
errors and avoid infinite reloads.
Page completion is not proof of transaction success. Verify consequential outcomes with the
server.
Remove owned listeners and channels, ignore stale callbacks and release platform views through
their documented lifecycle.

Test allowed content, blocked navigation, offline recovery, malformed messages, logout and Back
on the supported engines.
