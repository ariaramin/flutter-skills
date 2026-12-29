---
description: Refactor mobile code or UI while preserving observable behavior. Use for a scoped cleanup, component extraction or migration of existing logic and visual conventions.
# applyTo: '**/*.{swift,kt,dart,tsx,ts}', '**/UI/**', '**/Views/**'
---

# Mobile refactoring

## Protect behavior

Identify the concrete source of change cost and one user path affected by it.
Check the direct callers, current output and tests. Characterize uncertain behavior before
moving it.
Keep intentional product changes separate from structural edits.

## Improve one boundary

- Rename misleading concepts or simplify a branch before extracting a new type. Extract a
  coherent calculation, recurring policy or owned resource when it gives the caller a simpler
  contract.
- Preserve evaluation order, error propagation and threading. Keep expensive work off the
  interaction path. Avoid moving ownership to a longer-lived object that retains a screen.
- For asynchronous code preserve cancellation, stale-result checks and ordering. Keep cleanup
  paired with creation. Check closures for unintended retention.
- For UI preserve keys, navigation, focus, scroll position, semantics and test identifiers. Use
  the existing spacing and typography scales. Keep labels when units or accessible meaning
  depend on them.
- Change hierarchy, contrast or layout only when visual changes are requested. Check small
  screens, text scaling and RTL before accepting a shared component change.

## Check the result

Compare the same behavior before and after the coherent edit. Test an affected caller and a
significant failure path.
For a larger move migrate one consumer at a time and remove the old path only once remaining
uses are accounted for.
