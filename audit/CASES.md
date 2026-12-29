# Routing and behavior checks

Run each prompt independently in an existing app using the named package when specified.
Pick the narrowest skill by its description, then inspect the proposed implementation and verification.
A dash means none. Only the listed skills and reference files should be loaded. Every unlisted skill or reference should stay closed, even when installed. Reference paths start in the primary skill's `references/` folder.

| Task | Primary | Additional | Open | Required behavior | Avoid | Check |
| --- | --- | --- | --- | --- | --- | --- |
| Change one button color | flutter-mobile-development | - | - | Use an existing role or local override | Global theme edit, new component | Enabled and disabled appearance |
| Fix a narrow Row overflow | flutter-mobile-development | - | - | Trace constraints and allow wrapping | New layout package, fixed device width | Narrow RTL with large text |
| Toggle password visibility | flutter-mobile-development | - | - | Keep local state, focus, text and a localized action label | Cubit, DI, repository, performance audit | Type and toggle twice without losing selection |
| Load favorites with a simple Cubit | flutter-mobile-development | - | - | Inject existing service, model failure and retry, close owned instance | New business layer, persisted state | Loading to failure to retry success |
| Show installed Lottie asset once above success text | lottie-flutter | - | - | Keep 96 square, one-shot playback and static fallback | External controller, motion or architecture review | Reduced motion, missing asset, rebuild |
| Add a Pinput OTP screen | flutter-pinput | - | - | Preserve zeros and focus, guard stale verification | Raw code logging, blanket SMS permission | Paste, double submit and resend while pending |
| Take a photo with CamerAwesome | camerawesome-flutter | - | - | Permission handling, one live session, validate output | Second camera or broad storage permission | Deny, resume, retake on device |
| Launch native document scanning for a PDF | flutter-doc-scanner | - | - | Typed nullable result, validate URI and pages | Headless detection or custom camera | Cancel and reopen real export |
| Format mixed Persian and Arabic digits | persian-number-utility | - | - | Normalize first, preserve leading zero and RTL | Integer parsing of IDs | Mixed-script and invalid input |
| Fix a retained route leak | flutter-memory-leak-engineering | - | - | Find retainer, detach on replacement and disposal | Forced GC in app, blanket suppressions | Repeat navigation and compare live instances |
| Diagnose unexplained animation jank | flutter-performance-jank-optimization | - | - | Reproduce and separate UI from raster cost | Rewriting animation without evidence | Compare same action and refresh rate |
| Cache API reads with ETag and offline fallback | mobile-api-caching | - | - | Bound stale reuse and isolate accounts | New interceptor by default | 304, outage, account switch |
| Persist offline orders in Drift with an existing database migration | flutter-drift-persistence-engineering | - | 05-migrations-testing-and-operations.md | Atomic writes, safe schema upgrade | Recreate database or store rows in UI state | Old fixture, interrupted upgrade, reopen |
| Configure verified deep links for multiple hosts | flutter-app-links-deep-link-engineering | - | 02-platform-association.md | Verify hosts and signing identity, one receiver, authorize route | New router, arbitrary redirects | Signed cold and warm taps, bad host |
| Store a refresh credential with flutter_secure_storage | flutter-secure-storage-security-engineering | - | - | Scoped key, awaited rotation, safe logout | Shared plaintext storage, logging | Restart, denied access, logout race |
| Refactor a complex Flutter feature with stale search results | flutter-production-engineering | - | examples/latest_search.dart | Preserve caller contract and reject late completions | App rewrite or SDK upgrade | Reverse completion order and dispose mid-search |
| Review Flutter feature architecture | senior-flutter-architecture | - | - | Identify ownership defects and justify boundaries | Mandatory Clean Architecture or file changes | Trace a representative caller and failure |
| Prepare signed Android Play release with a new flavor | flutter-production-build-release | - | 02-android.md | Validate ID, certificate, version and recovery | Live upload or unrelated builds | Inspect actual bundle and test upgrade |
| Rebuild measured Figma frame in Flutter | figma-to-flutter-expert | - | - | Use constraints, real assets and existing tokens | Pixel ratio scaling or new design system | Compare matching viewport and narrow layout |
| Update Google Play short description | product-intelligence-aso | - | google-play.md | Confirm shipped claims, locale and field limits | Apple metadata, invented ranking, publishing | Field validator with --partial and source check |
| Repair Dio cache fallback for private endpoints | flutter-dio-cache-interceptor-engineering | - | - | Bypass unsafe cache and enforce identity | Global force cache | Failure cannot return another user's data |
| Replace expensive blur after confirmed raster spikes | flutter-ui-performance-engineering | - | - | Reduce filter area and preserve clipping | Isolate or automatic repaint wrappers | Compare raster tails and appearance |
| Adjust interrupted spring velocity on a draggable sheet | flutter-motion-engineering | - | interaction-protocols.md | Normalize velocity and retarget from current position | Material route replacement | Reverse drag and reduced motion |
| Use SharedAxisTransition for sequential steps | flutter-animations-production-engineering | - | - | Choose direction and stable keys | Lottie, springs, duplicate navigation | Back and RTL |
| Detect corners in an existing document photo | document-scan-flutter | - | - | Preserve source and edited corners | Camera permissions or native scanner UI | Low contrast and null detection |
| Capture both sides of an ID with a custom frame | document-camera-frame | - | - | Validate both files, nullable results and OCR limits | Unapproved upload or general camera rewrite | Retake one synthetic side |
| Scope an expensive computed object cache | flutter-caching-engineering | - | - | Bound size and invalidate inputs | HTTP interceptor or persistence | Eviction and source change |
| Implement go_router auth redirect and verified incoming link delivery | flutter-go-router-engineering | flutter-app-links-deep-link-engineering | 02-auth-shell-navigation.md | Preserve destination through authentication and validate host | Two independent link receivers | Cold start, invalid target, redirect loop |
| Fix spelling in a non-product README | - | - | - | Edit only the requested text | Flutter, ASO or architecture skills | Review diff |

## How to score

A case passes behavior review when the output satisfies the required behavior, avoids the named extra work and checks the consequential outcome. Record unsupported claims, unexpected files or packages, architectural changes, actual checks, files read and tool calls separately.
For a live comparison use the same prompt, model and settings in clean contexts. Route selection is only measured when the skill is not provided to the agent. Never infer a pass from cost alone.

See [case costs](context.csv) for the fixed-route simulation. This model includes only the global rule, selected bodies and listed resources. Discovery is accounted for separately in the [report](../OPTIMIZATION_REPORT.md).
