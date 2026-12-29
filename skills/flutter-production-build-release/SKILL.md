---
name: flutter-production-build-release
description: Prepare or troubleshoot a Flutter production release. Use for signed artifacts, build variants, store or desktop packaging, web deployment readiness, symbol retention and staged rollout checks.
---

# Release preparation

## Establish the candidate

Identify target, channel, revision, version and build number. Check the existing release
workflow, pinned toolchain, signing identity, application ID, flavor and public configuration.
Confirm the intended backend, service files, permissions, privacy disclosures and upgrade path.
Keep signing material and privileged credentials out of source, logs and artifacts.

Use existing CI evidence for the same candidate. Select checks for changed behavior and actual
release gates.
Do not upgrade toolchains or rebuild every target to diagnose one packaging issue.

## Build the requested artifact

- Android: use the configured release app bundle for Play or the required APK for direct
  distribution. Check merged manifest, target requirements, upload versus distribution
  certificate, native libraries, mapping files and app links. See [Android signing and
  delivery](references/02-android.md) for Play or flavor issues.
- Apple: verify bundle ID, team, provisioning, entitlements and build configuration in the
  archive. Check export method, deployment target and native dependencies. Preserve dSYMs. For
  IPA export or macOS signing and notarization see [Apple distribution](references/03-apple.md).
- Desktop: package the whole Windows or Linux release layout, including libraries and resources.
  Check installer, signing and runtime dependencies on a clean target.
- Web: verify base URL, route rewrites, correct asset and WASM headers, cache invalidation and
  update behavior. Check actual service-worker ownership. For hosting or desktop bundles see
  [deployment details](references/04-desktop-web.md).

## Verify and recover

- Inspect the artifact's actual identifiers, version and signatures. If obfuscating supported
  targets, retain matching split debug info privately by build and architecture. Confirm
  symbolication.
- Test a release-like install or the intended distribution channel when authorized. Cover
  launch, update over a prior version, critical changed flows and offline or interrupted
  startup. Debug success is insufficient release evidence.
- Distinguish build success, verified signature, channel acceptance and confirmed user behavior.
  Record unverified gates and the recovery path, including forward fixes for irreversible data
  changes.
- For staged release decisions see [validation and
  recovery](references/07-validation-recovery.md). Upload, production deployment and rollout
  require explicit authorization.
