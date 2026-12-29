# Publishing Flutter Skills on GitHub 🚀

This checklist prepares the repository for a clean, trustworthy public launch and keeps later releases consistent.

## Before the first push

### 1. Confirm the license

This repository uses the MIT License. Keep `LICENSE` at the repository root and update its copyright year only when appropriate.

If the licensing goals change, obtain legal guidance before replacing it; a public repository is not automatically open source without an explicit license.

### 2. Review the published files 🔍

Confirm that every skill folder contains only material intended for public distribution. In particular, remove or redact:

- API keys, tokens, passwords, certificates, and private URLs.
- Customer, employer, or personal data.
- Proprietary source code, screenshots, or internal documentation.

Run the [local validation checks](README.md#validation) against the files intended for publication. Include new skills and rules in the review. Exclude ignored validation workspaces, virtual environments and local credentials.

### 3. Publish the repository

Push the prepared repository to its GitHub remote:

```sh
git push -u origin main
```

If the remote has not been configured yet, add it before pushing:

```sh
git remote add origin https://github.com/ariaramin/flutter-skills.git
```

### 4. Configure the GitHub repository ⚙️

- Add a concise description, for example: **“Production-focused AI skills for Flutter and Dart development.”**
- Add relevant topics: `flutter`, `dart`, `ai`, `skills`, and `developer-tools`.
- Verify that the README renders correctly and that every skill link opens its `SKILL.md`.
- Enable branch protection for `main` and require the **Validate skills** workflow before merging changes.

## Create the first release

Choose the first release tag when the release is approved. Create the release from GitHub and include short notes covering:

- The initial set of available skills.
- The intended AI tools or environments, if known.
- Any important compatibility baselines or limitations.

The skill folders stay in the repository. A release can point readers at those folders.

## Release workflow

1. Review the candidate diff and run the [manifest checks](README.md#validation). Run the ASO tests for validator changes and check the affected [routing cases](audit/CASES.md) for instruction changes.
2. Match each manifest name to its directory. Check the [README catalog](README.md#skill-catalog), `script.js` entries, `index.html` fallback counts and [install guide](INSTALL.md). Verify that a copied skill resolves its own links and scripts.
3. Check user-visible changes against [Unreleased](CHANGELOG.md#unreleased). Include renamed invocations, migrations and compatibility limits. For optimization claims link the [report](OPTIMIZATION_REPORT.md) and identify the baseline.
4. Check for private data, credentials and local-only paths. Verify changed version-sensitive guidance against the relevant package source or official documentation.
5. After pushing, check **Validate skills** on the pushed commit. For an approved tagged release, move the applicable notes under the version and date, then publish those notes with the matching tag.

Use semantic versioning for repository releases:

- **Major** — breaking instruction changes or compatibility shifts.
- **Minor** — new skills or substantial new guidance.
- **Patch** — corrections, clarifications, and non-breaking maintenance.

## GitHub Pages

The [public catalog](https://ariaramin.github.io/flutter-skills/) deploys from the repository root on `main`. After a catalog update, check the Pages deployment and confirm that the published card links to its skill and generates an install command with the correct folder name.
