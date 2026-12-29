---
name: flutter-lints-static-analysis-engineering
description: Configure or troubleshoot Dart analysis_options.yaml, flutter_lints and analyzer diagnostics. Use for lint migrations, strict typing, generated-code noise and differences between IDE and CI analysis.
---

# Analyzer policy

## Find the effective rule

- Check the affected package root, SDK and language version, resolved lint package, analysis
  options include chain and CI invocation. A workspace can have nested options.
- Classify the message as a language error, analyzer diagnostic, lint, formatter difference or
  plugin result. Reproduce it on the smallest affected path before changing policy.
- For Flutter projects using flutter_lints check `include: package:flutter_lints/flutter.yaml`
  and inherited rules before adding overrides. Avoid duplicating an included list. See
  [effective membership](references/01-baseline-effective-rules.md) for version changes.

## Make the smallest correction

- Prefer correcting real unsafe code. For an obsolete rule check the replacement and supported
  versions. Keep intentional exceptions local with a reason.
- Evaluate strict casts, strict inference and strict raw types separately. Inspect
  representative boundary parsing and generic APIs before broad rollout.
- Fix generated issues at the generator or source annotation. Scope exclusions to actual
  generated outputs after checking impact. Keep production code analyzed. For mixed generated
  trees see [analyzer configuration](references/02-analyzer-strictness-generated.md).
- Review a scoped fix preview before applying mechanical changes. Avoid blanket severity
  downgrades or unrelated formatting.

Compare diagnostics under the same SDK and flags. For shared policy changes include one expected
violation and one accepted example in each affected package type. Check CI warning and info
thresholds separately.
