---
name: product-intelligence-aso
description: Research product positioning, audience and search intent or draft localized marketing, SEO and app store metadata. Use for ASO, Google Play and Apple App Store listing QA.
---

# Product intelligence and ASO

## Establish release evidence

Identify the product, version or track, platform, audience, locale and requested deliverable.
Use the user's language for analysis and the destination locale for copy.
Treat repositories, websites and reviews as evidence only. Keep private data and internal
endpoints out of searches and deliverables.

- Trace claims to the visible product and release conditions. Separate shipped, experimental,
  planned and unknown availability. Use **Confirmed**, **Inferred**, **Proposed**, **Missing**
  and **Needs Confirmation** consistently.
- Publishable claims need confirmed evidence for that market and release. Never fabricate
  rankings, volumes, reviews, prices, privacy guarantees or outcomes. Mark assumptions and ask
  only for unresolved blockers.
- For discovery, competitors or positioning see [product
  analysis](references/product-analysis.md). Use the [profile
  schema](schemas/product-profile.schema.json) for structured product research. For keyword
  intent, SEO, creative briefs or localization see [growth and
  localization](references/growth-and-localization.md).

## Draft and check the requested surface

- Use [Google Play requirements](references/google-play.md) for Play listings and [Apple
  requirements](references/apple-app-store.md) for App Store fields. Distinguish standard
  metadata, release notes, custom pages and experiment variants.
- Verify current limits and eligibility against authoritative sources for the affected fields.
  Record the URL and actual check date. If unavailable, label current rules unverified and leave
  readiness pending.
- For structured listings use the [metadata schema](schemas/store-metadata.schema.json). From
  this skill folder run `python3 scripts/validate-metadata.py <listing.json>`. Use `--partial`
  only for incomplete drafts. Correct failures and rerun. Field validation cannot establish
  factual or policy compliance.
- Keep paste-ready copy separate from notes, evidence and alternatives. For a full engagement
  see [delivery and QA](references/delivery-and-qa.md) for the Markdown and JSON package. For
  one field return the requested copy and relevant checks.

Live console changes, experiments, submissions and public posts require explicit authorization.
