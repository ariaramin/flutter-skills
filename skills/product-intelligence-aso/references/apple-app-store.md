# Apple App Store product pages

## Default product page

Give the app name identity, the subtitle a concise benefit or job, the description a user-facing explanation, and promotional text a timely message. Build original Apple copy and verify required fields for the app version and platform. Check [App Review Guidelines §2.3](https://developer.apple.com/app-store/review/guidelines/#accurate-metadata) and any relevant category-specific sections. Match the real experience, qualify capabilities that require purchases or subscriptions, and avoid misleading price, ranking, or affiliation language.

| Field | Requirement | Official source |
| --- | --- | --- |
| App name | 2–30 characters | [App information](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information/) |
| Subtitle | 30 characters maximum | [App information](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information/) |
| Promotional text | 170 characters maximum | [Platform version information](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/) |
| Description | 4,000 characters maximum, plain text | [Platform version information](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/) |
| Keywords | 100 bytes maximum using the App Store Connect reference | [Platform version information](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/) |
| What's New | 4,000 characters maximum, required for updates and unavailable for an initial version | [Platform version information](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/) |
| Support URL and marketing URL | Support URL required and must lead to actual contact info. Marketing URL optional. Supply full URLs. | [Platform version information](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/) |

Rules reviewed 2026-12-05. Apple's [product page guide](https://developer.apple.com/app-store/product-page/) describes a 100-character keyword budget. Apply the more specific App Store Connect 100-byte limit to the final UTF-8 string and record both counts when helpful. Separate terms with ASCII commas, allow spaces within multiword phrases, and remove spaces around separators. The Connect reference calls for terms longer than two characters. Confirm any locale-specific exceptions in Connect. Avoid duplicate terms, redundant app/developer names, irrelevant popular queries, and protected or competitor names. Consult [Apple search guidance](https://developer.apple.com/app-store/search/) for discovery. Use no assumptions about ranking weights.

Choose the closest primary category and suggest a secondary category only if useful and available. Map category-specific constraints separately. Check the actual release screenshot set against [screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/) and [App Review Guidelines §2.3](https://developer.apple.com/app-store/review/guidelines/#accurate-metadata). Build preview scripts around in-app capture and current [app preview specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/). Match platform, devices, orientation, real use, required size/count, duration, and overlay rules. Keep release notes grounded in actual changes.

## Localizations and page variants

- Use [Localize app information](https://developer.apple.com/help/app-store-connect/manage-app-information/localize-app-information/) and [App Store localizations](https://developer.apple.com/help/app-store-connect/reference/app-information/app-store-localizations/) for locale codes, per-storefront display, and fallback. Store metadata availability, territory availability, and in-app UI languages can differ.
- Use [Custom Product Pages](https://developer.apple.com/app-store/custom-product-pages/) for audience-specific screenshots, promotional text, app previews, eligible keyword assignments, and supported deep links. Treat keyword assignments as selections tied to existing eligible keywords, not a second free-text keywords field. Verify assignments, targeting, links, OS support, and review requirements in Connect.
- Use [Product Page Optimization](https://developer.apple.com/help/app-store-connect/create-product-page-optimization-tests/overview-of-product-page-optimization/) for eligible icon, screenshot, and preview treatments on the default product page. Keep alternate name, subtitle, and copy recommendations outside a PPO treatment. Check app state, supported platforms, eligible locales, review requirements, and impacts of concurrent releases.

These editorial and console references were reviewed 2026-12-05. For a full package, include a distinct Apple metadata draft, category selections, search terms and rationale, creative and preview script, eligible release notes, variant plan, localization guidance, and setup/approval items such as support, privacy, and rights.
