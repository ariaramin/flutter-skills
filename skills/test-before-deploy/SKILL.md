---
name: test-before-deploy
description: Plan risk-based verification before deployment. Use for release gates, regression selection, CI coverage gaps and mapping a change to the 34 Test Before Deploy taxonomy.
---

# Release evidence

## Select checks by failure impact

- Identify the changed user journey, affected clients, data and integrations. Check existing
  tests, incidents, release criteria and the exact candidate. Include rollback feasibility when
  data or public contracts change.
- For local logic start with a focused deterministic test. For UI include the affected
  interaction and relevant accessibility state. For cross-service contracts check compatible
  success and failure responses.
- For migrations exercise historical data and interrupted upgrade. For privileged flows verify
  denial and account isolation. For dependency failures check timeouts and recovery. Add load,
  device or security testing when the change exposes that risk.
- Distinguish fast change checks, release-candidate checks and production monitoring. Avoid
  running every category for a small change. Live probes or destructive tests require
  authorization and a safe target.

## Make the decision auditable

For each significant risk name the scenario, expected observable outcome, evidence and remaining
gap.
Reuse applicable results for the same revision and environment. Distinguish passed, failed,
blocked and unrun. Never infer thresholds from the taxonomy.
Tie blockers to explicit gates or material consequences. State residual risk and the smallest
check that would resolve uncertainty.

## Optional taxonomy

- For named categories use [the 34-test catalog](references/34-test-catalog.md). Its five groups
  are main, quality and performance, UI and UX, security, and production.
- For prioritizing a complex change see [selection
  criteria](references/test-selection-framework.md). For a formal go/no-go review see [release
  gate checklist](references/release-gate-checklist.md).
- For source attribution see [source notes](references/source-traceability.md). Distinguish PDF
  entries, operational inference, project evidence and external requirements. Do not invent
  definitions absent from the source.
