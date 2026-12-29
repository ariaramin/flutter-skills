# Flutter Skills optimization

All 73 installable skills and 16 standalone rules were revised in place. The baseline is the pre-edit working tree, including the untracked ASO package, untracked rules and five existing documentation or catalog edits. A Git revision alone cannot recreate those inputs.

## Results

| Metric | Before | After | Reduction |
| --- | ---: | ---: | ---: |
| Installable skills | 73 | 73 | — |
| Rules | 16 | 16 | — |
| Skill body lines | 30,995 | 2,767 | 91.1% |
| Skill body tokens | 305,185 | 31,143 | 89.8% |
| Discovery proxy, all skill frontmatter | 11,889 | 3,671 | 69.1% |
| All rules, tokens | 50,456 | 5,903 | 88.3% |
| Global rules.md alone | 7,076 | 510 | 92.8% |
| Optional skill Markdown and Dart | 1,115,471 | 1,085,295 | 2.7% |
| All skill and rule files | 1,495,859 | 1,138,849 | 23.9% |
| Repository text including audit files | 1,523,684 | 1,178,960 | 22.6% |
| Median modeled task, no global rule | 3,887 | 546 | 86.0% |
| Median modeled task with global rule | 10,963 | 1,056 | 90.4% |
| Largest modeled task with global rule | 22,454 | 5,991 | 73.3% |

[All 89 entries](audit/measurements.csv) · [29 scenarios](audit/CASES.md) · [Per-task costs](audit/context.csv)

The largest skill body savings were Lottie (14,577 tokens), document_scan (13,580), CamerAwesome (12,375), Pinput (9,516) and Figma (8,884). The Refactoring.Guru rule saved 11,519. The framework error rule grew by 29 tokens to distinguish unbounded flex, shared controllers and post-disposal errors. CamerAwesome remains the largest body at 836 tokens because capture, permission, recording and frame lifetimes interact. The patterns index keeps its 22 conditional chapter links for independent lookup.

## What changed

| Start with | Use a different guide when |
| --- | --- |
| Flutter mobile development for a screen or local state | Production engineering for cross-layer repairs, expert tips for idioms, senior Flutter architecture for structural decisions |
| Senior mobile architecture for decisions shared by clients | Plugin-style architecture for compiled-in host extensions, package engineering for published plugins |
| Jank diagnosis for unexplained delays | UI performance for a rendering stage, concurrency for CPU or backpressure, memory leaks for retained owners, image performance for decoding |
| Framework motion for gestures and springs | Material animations for named transitions, Lottie or Rive for their own assets |
| Mobile API caching for HTTP | Flutter caching for derived objects, Dio cache interceptor for package behavior, Drift for durable relational records |
| Native scanner for platform UI | document_scan for headless processing, document_camera_frame for guided framing, CamerAwesome for camera control |

Removed automatic stack selection, layer and file quotas, routine global installs, mandatory planning and unrelated profiling. The [rule scope table](INSTALL.md#optional-rules) keeps specialist book guidance opt-in. Four cross-skill name mentions became zero. No guide requires another skill. The old tips bundle now points to the maintained originals. Large optional guides still account for most storage. Read the relevant section only.

**Compatibility change.** The former manifest name `flutter-caching` now matches the existing folder and catalog slug `flutter-caching-engineering`. Update explicit invocations. No installation path changed. The ignored plugin architecture workspace contains local validation material and has no manifest. It was left untouched.

## Checks and evidence

- Checked package-sensitive decisions against selected local package sources and the official Rive 0.14.11 archive. Examples include CamerAwesome 2.5.0's Android minimum of 24, the non-const FlutterDocScanner constructor in 0.0.21, Pinput retriever ownership and Dio cache fallback on failure. The guides retain cancellation, permission recovery, accessible and RTL layouts, account isolation, migration and release checks.
- Compared the four-skill pilot against the original decisions, then refined it during the broader review. The pilot finished at 3,207 body tokens from 53,255. Reviewed the 12 existing package, production, API caching and shrinking prompts against the revised guidance. This was a static review.
- **One executed paired agent exercise.** Two fresh agents with inherited defaults received the same Lottie 3.6.1 task and the respective skill explicitly. Both used one tool call and one file, returned a one-shot 96-pixel widget above the supplied text, kept semantics and provided reduced-motion and load-error fallbacks. Neither added dependencies, files or controllers. The revised answer also checked rebuild behavior in its proposed verification. No widget was run. This exercise does not measure automatic selection.
- **Fixed-route simulation.** All 29 modeled totals decreased. The largest original case was Lottie. The largest revised case combines go_router and incoming links with a 4,650-token routing reference. These are file costs under specified routes, not observed context windows, selection rates, latency or provider bills.
- **Execution.** The workflow's Bash checks passed on the publishable file set. Copied all 73 folders and checked their YAML, names, local Markdown links and anchors, bundled JSON and integrity manifests. Verified eight website groups, card counts, catalog paths, JavaScript syntax and four generated install command formats. Six ASO tests passed. Direct Dart assertions passed for mixed digits, Persian grouping and stale or disposed search results. No live installer, hosted CI, physical device, publication or full Flutter suite was run. Version-specific notes outside the sampled sources remain subject to project verification.

## Reproduce

Use Python with `tiktoken==0.14.0`. The first use may fetch the o200k_base vocabulary. Run from this checkout and direct output outside the measured tree.

```sh
python3 tools/measure.py --cases /tmp/tasks.csv > /tmp/entries.csv
python3 tools/measure.py /path/to/pre-edit-snapshot --cases /tmp/old-tasks.csv > /tmp/old-entries.csv
```

Counts use UTF-8 text from tracked and nonignored untracked files, or all text in a clean exported snapshot. Each file and component is encoded separately, so boundary rounding can differ. Lines use splitlines, words use whitespace and characters count Unicode code points. Fenced code is a subset. Repeated words count overlapping coverage of previously seen lowercased 12-word sequences across entry bodies in path order (1,754 to 0). This detects literal reuse only. Name mentions do not imply dependencies.

Task totals add one global rule, selected skill bodies and the listed optional files. All other references stay unloaded. Discovery is separate because agents expose different metadata. For a host showing all frontmatter, add the discovery row once. Prompts, project code, tool output and system instructions are excluded.
