---
name: flutter-app-hardening-reverse-engineering
description: Harden distributed Flutter binaries against client tampering and sensitive data exposure. Use for release artifact review, obfuscation limits, attestation, integrity signals and protection of diagnostic symbols.
---

# Release hardening

## Define the asset and trust boundary

Identify the asset, plausible abuse, affected build and server decision. Work on authorized
artifacts.
Assume a distributed client can be inspected and modified. Move server credentials and
privileged decisions out of app bundles, native code, assets and compile-time configuration.

- Keep authorization, entitlement, price and transaction verification on trusted systems. Bind
  sensitive actions to an authenticated principal and resource. Use server-enforced replay
  protection and idempotency where needed.
- Classify publishable identifiers separately from secrets. Restrict public keys by platform,
  signing identity, allowed API and quota where supported. Rotate exposed secrets through the
  authorized process.
- Keep sensitive local data minimal. Use platform-backed storage with a recovery policy. Check
  backup, screenshots, clipboard, logs and crash attachments. Preserve TLS verification and a
  safe failure path.

## Select additional controls

- For applicable Dart release targets pair `--obfuscate` with `--split-debug-info`. Retain the
  matching symbols privately per build and ABI. Test symbolization and any persisted or
  reflected runtime names. Obfuscation does not conceal secrets.
- On Android distinguish Dart symbols, R8 mappings and native symbols. On Apple retain matching
  dSYMs. Inspect web assets and source-map publication separately. For target-specific checks
  see [platform hardening](references/hardening-guide.md).
- Where risk warrants attestation, verify evidence server-side with freshness, audience and
  action binding. Specify unavailable-service behavior and false-positive handling. Never grant
  access solely from a local integrity flag.
- Treat root, jailbreak, debugger and capture signals as limited inputs. Check accessibility,
  support and privacy impact before restricting legitimate users.

Verify the intended signed artifact, a protected server denial, missing integrity evidence and
crash decoding. Report confirmed exposure separately from untested risks. See [vendor
sources](references/research-sources.md) for version-dependent flags.
