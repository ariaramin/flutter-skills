---
name: flutter-secure-storage-security-engineering
description: Store, rotate or remove app credentials and encryption keys with flutter_secure_storage. Use for Keychain, Android Keystore, backup failures, account isolation and secure storage migrations.
---

# Credential storage

## Minimize retained secrets

- Keep short-lived access tokens in memory when possible. Persist only credentials needed after
  restart. Server-only secrets cannot be protected by shipping them in the app.
- Check the resolved plugin major, platform options and existing key names before reading or
  changing data. Reuse the same namespace and options for `FlutterSecureStorage` read, write and
  delete.
- Scope keys by environment and opaque account ID. Avoid bulk reads, secret-bearing diagnostics
  and storage calls from build. A missing key, protected device, user cancellation and corrupt
  storage need different recovery.
- Await writes before declaring a durable session. Serialize rotation against logout. A late
  refresh must never repopulate a previous user's credentials. Revoke server sessions as
  supported, clear memory and delete only affected keys.

## Platform constraints

- Android backup can restore encrypted preferences without the Keystore key. Check backup and
  device-transfer exclusions for the actual files. Check biometric availability, fallback and
  invalidation on enrollment changes. Avoid disabling unrelated backups.
- On Apple verify signing entitlements, Keychain access group and accessibility in the actual
  build. Choose locked-device access and synchronization only when required. Reinstall cannot be
  assumed to clear credentials.
- Web requires a secure context. Browser storage remains exposed to same-origin script
  compromise. Reconsider long-lived browser secrets and evaluate secure server-managed sessions
  with CSRF protection.
- For Linux verify secret service availability and packaging. For desktop upgrades check backend
  compatibility. See [platform backends](references/02-platform-backends.md) for target options.

## Migrate without loss

For a namespace, algorithm or major version change check automatic migration and reset settings
first.
Where manual migration is needed, read the old value, write and verify the new value, then
retire the old one. Handle interrupted migration idempotently.
Do not silently regenerate a lost database key over encrypted records. Define recovery or
reauthentication. See [migration and key recovery](references/03-credentials-keys-migrations.md)
for multi-key changes.

Test restart, logout during refresh, account switch and unavailable storage. Verify upgrades on
a real prior install for backend changes. Use only disposable credentials.
