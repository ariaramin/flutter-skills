# Contributing

Thanks for helping improve Flutter Skills. Contributions should make the guidance more accurate, practical, and safe for production Flutter and Dart work.

## Before you contribute

- Search existing issues and discussions before opening a new one.
- Keep each change focused on one skill or one documentation concern.
- Do not include secrets, private URLs, customer data, proprietary code, or unpublished source material.
- Verify package and API guidance against the relevant primary documentation when it is version-sensitive.

## Updating a skill

Each skill folder must retain this layout:

```text
skill-name/
  SKILL.md
  references/  # optional
```

`SKILL.md` is the skill manifest. Include only the files the skill needs, and keep references narrowly focused.

### Keep a skill independently usable

- Match the manifest name to the folder. Describe the decision the skill owns and distinguish the closest alternative.
- Keep common tasks in the manifest. Link to an optional file only where the reader can tell when to open it. Keep examples and tools inside the installed folder.
- Preserve meaningful constraints such as resource ownership, permissions, migration safety and failure recovery. Remove repeated setup and unrelated workflows before cutting technical details.
- For overlapping skills, check a positive and a negative prompt from the [routing cases](audit/CASES.md). Add a case when a new decision is missing.
- For a task-specific rule, describe its scope in the [installation guide](INSTALL.md#optional-rules). Keep global guidance small.

### Before opening a pull request

Run the [local checks](README.md#validation) relevant to the change. Check links from the copied folder and update any bundled integrity manifest for changed files. If the catalog changes, sync the README, website and installation instructions. Record user-visible changes and migration steps under [Unreleased](CHANGELOG.md#unreleased).

Use the [measurement tool](OPTIMIZATION_REPORT.md#reproduce) for claims about context cost. Preserve the baseline and distinguish file counts, modeled loads and executed agent trials.

## Pull requests

Explain what changed, why it is needed, and which skill folders were updated. The **Validate skills** check must pass before merge.

By contributing, you agree that your contribution may be distributed under the [MIT License](LICENSE).
