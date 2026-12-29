---
name: flutter-package-plugin-selection
description: Decide whether to add, replace or remove a Dart package or Flutter plugin. Use for dependency comparisons, compatibility checks, maintenance risk and evaluating SDK or existing alternatives.
---

# Dependency selection

## Define the missing capability

Identify the required behavior, supported targets and constraints from the project.
Check the SDK, native platform, existing dependencies and a small local implementation. Keep the
current solution when it meets the requirement safely.
Compare only viable candidates for the uncovered need.

## Screen for blockers

- Check actual SDK constraints, target implementations and transitive dependencies against the
  current graph. Verify native deployment floors, build tools, permissions, web limitations and
  release behavior.
- Confirm critical APIs in the relevant source or documentation. Check license, publisher,
  recent maintenance, security advisories and unresolved issues affecting the required path.
  Treat unavailable evidence as unknown.
- Consider data access, background behavior, native footprint, code generation and migration
  cost. A high popularity score cannot compensate for a missing target or unsafe behavior.
- Compare the smallest integration and its exit path. Add an adapter only if it isolates a
  meaningful volatile contract. Avoid a dependency override as a permanent compatibility
  strategy.

For close choices see [evaluation criteria](references/package_evaluation_matrix.md). For a
high-risk adoption see [integration checks](references/package_selection_checklist.md).
Give a recommendation, decisive constraint and remaining uncertainty. For a decision-only
request leave dependencies unchanged. For implementation verify the riskiest path on the
affected target and inspect resolution changes.
