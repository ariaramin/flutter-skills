# Changelog

## Unreleased

This entry covers the changes since [17d516b](https://github.com/ariaramin/flutter-skills/commit/17d516b0c3a035a37f188f5abf79d0a477715110). It starts the repository's changelog.

### Upgrade notes

- Change explicit `flutter-caching` invocations to `flutter-caching-engineering`. The folder path stays the same. The matching manifest name fixes discovery in agents that require the two names to agree.
- [Update the complete skill folder](INSTALL.md#update-an-installed-skill) to pick up corrected references and examples. The standalone rules are optional and installed separately.

### Added

- [Product intelligence and ASO](skills/product-intelligence-aso/SKILL.md) brings the published catalog from 72 to 73 skills. It covers product research, positioning, web SEO and localized Google Play and App Store listings. The included Python validator supports partial drafts.
- [16 standalone rules](INSTALL.md#optional-rules) cover project defaults, Dart and Flutter conventions, Bloc, architecture, debugging, review, refactoring and production reliability.
- [29 regression scenarios](audit/CASES.md), [per-entry measurements](audit/measurements.csv) and a [measurement script](tools/measure.py) make instruction costs and expected skill selection reviewable.

### Changed

- Rewrote all 73 skill guides and 16 rules. Compared with the pre-edit working tree, which already contained the new ASO skill and rules, skill bodies fell from 305,185 to 31,143 tokens (89.8%). Frontmatter fell by 69.1% and rule tokens by 88.3%.
- Narrowed activation for feature work, architecture, rendering, concurrency, motion, scanning and caching. Everyday changes can use local state and existing components without mandatory layers, dependencies or broad audits.
- Moved advanced reading behind task-specific links. The legacy Flutter tips bundle now points to the maintained examples and references.
- Median modeled context fell from 10,963 to 1,056 tokens across the 29 scenarios with the global rule enabled. The [optimization report](OPTIMIZATION_REPORT.md) explains the assumptions and separates these estimates from executed checks.

### Fixed

- Corrected the Android minimum SDK for CamerAwesome 2.5.0 and removed invalid const construction from flutter_doc_scanner 0.0.21 examples.
- Clarified Pinput SMS retriever disposal and the Dio cache fallback that can expose retained data on failed sensitive requests.
- Repaired local reference links and refreshed bundled integrity manifests.
