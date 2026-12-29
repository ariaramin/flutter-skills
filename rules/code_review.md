# Code review

## Establish the diff

Use the requested base or the actual merge target. Include added and deleted paths and relevant
working-tree changes.
For a branch review distinguish new behavior from preexisting defects. Check divergence when it
affects the conclusion. Avoid changing branches or updating refs as a side effect of review.

## Trace consequences

- Compare the proposed behavior with its requirement. Follow affected callers, state transitions
  and external contracts. Check generated output against its source when relevant.
- Prioritize reproducible failures, security, data integrity, compatibility and user-visible
  regressions. Check input validation, authorization and sensitive output at changed trust
  boundaries.
- For async changes examine cancellation, stale results, teardown and partial writes. For UI
  include accessibility and relevant layout states. For migrations examine old data and
  recovery.
- Verify that the nearest test exercises production behavior and would fail on the regression.
  Distinguish CI evidence from local checks and unrun scenarios.
- Raise style, complexity or performance concerns when they have a concrete consequence. Confirm
  disputed APIs against the resolved source.

## Report findings

Lead with actionable issues, ordered by impact. Give the affected location, triggering scenario,
consequence and smallest useful correction or test.
Separate uncertain assumptions from confirmed defects. If no actionable issue is found, say so
and identify material gaps. Skip file-by-file recaps unless requested.
