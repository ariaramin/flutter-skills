# Delivery and quality assurance

## Artifact layout

For a complete job, use one coherent report or files grouped by audience and destination. Use these sections as copyable templates. Preserve the same claim IDs and exact copy across Markdown and JSON.

| Section | Contents |
| --- | --- |
| Product profile | Identity, overview, audience/JTBD, features and outcomes, positioning, business and trust, release conditions, evidence IDs, gaps. |
| Market and search | Date, market and storefront, alternatives, observations and sources, intent-cluster-to-field matrix, proposed opportunities, evidence limits. |
| Brand and messaging | Audience, promise, proof, objections, voice, critical terminology, channel adaptation. |
| Paste-ready listing | Platform, locale and market, release stage, text by exact console field, suitable categories/tags, asset order, version notes if applicable. Give each store its own listing. |
| Creative and marketing | Capture cards, video beats, web/landing/SEO/OG copy, launch and press assets, CTAs, FAQ, and channel-specific material. |
| Localization and variants | Locale and territory assumptions, storefront support and fallback, local intent, transcreation decisions, treatment dimensions/KPI, requested market variants. |
| Validation and release | Per-field result, policy/asset/evidence readiness, blockers with owner and next step, prioritized optimization ideas, sources and actual review dates. |

Use [product-profile.schema.json](../schemas/product-profile.schema.json) for the claim register. Verify claim and source IDs are unique in their lists and resolve evidence references before handoff. Use [store-metadata.schema.json](../schemas/store-metadata.schema.json) for the storefront text or URL package the validator reads. For a full engagement, include the report sections as structured JSON objects or arrays and link them to the product profile claim IDs. Keep analysis, example copy with placeholders, and confirmed publishable assets visibly distinct. JSON should preserve plain UTF-8 text and actual line breaks as JSON escapes.

## Check the exact release artifact

1. **Rules:** For each material rule record platform, field/surface, mandatory policy or platform requirement / official recommendation / practitioner heuristic, authoritative URL, review date, and any locale, account, device, or version condition. Reopen current official sources before claiming verification. If the rule changes, use a reviewed copy of [metadata-rules.json](metadata-rules.json) passed as `--rules`. If sources are offline or conflict materially, identify the fallback rule and mark live confirmation as pending.
2. **Mechanics:** Run `python3 scripts/validate-metadata.py listings.json`. It returns JSON and exits 0 when its text checks pass, 1 for field issues, or 2 for invalid input/rules. Include actual measured length, count unit, min/max when applicable, rule source/date, status, issue, and correction. The script counts Unicode code points for character limits and UTF-8 bytes for byte limits, including commas and whitespace in submitted strings. Where exact platform counting is undocumented or the copy is near a limit, paste it in the console preview to resolve grapheme, combining mark, or emoji behavior. Omit unused optional fields. Use `--partial` for field-only review. It checks lengths, formatting, and eligibility for supplied values and labels required-field completeness unchecked.
3. **Content:** Read the exact version for product accuracy, evidence, consistent positioning, actual user outcomes, readable hierarchy, keyword relevance and natural distribution, duplicate/redundant content, unsupported claims, conversion potential, and locale conventions. Verify creative rights and assets against the applicable specifications. Check claims and policy restrictions in graphics, icons, trailers, and release notes as well as text.
4. **Publishing readiness:** Check applicable fields, supported metadata locales, target territories, category, asset sizes and counts, version state, entitlement disclosures, support/privacy links, data disclosures and other submission requirements, and account-specific workflows. A passing script establishes only the checks reported. Track factual, policy, console, localization, and creative status separately. Mark missing confirmations and unsupported locales as pending or unavailable. A qualitative score is editorial judgment and carries no ranking, approval, install, or conversion guarantee.

Before handing off, fix any issue resolvable by editing or evidence, re-run the relevant checks on the final strings, and identify what exactly remains for the operator. Store approval and actual distribution remain console outcomes.
