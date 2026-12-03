---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/release-workflow
title: Semantic release workflow
description: "The semantic-release.yml GitHub workflow: it previews each pull request with a dry run, and on a push to main, in the release Environment, it dates the changelog's Unreleased section, tags vX.Y.Z and publishes the GitHub Release."
genre: reference
resource: .github/workflows/semantic-release.yml
sources:
  - resource: .github/workflows/semantic-release.yml
    id: semantic-release.yml
    excerpt: only on a push to main and sits behind the `release` GitHub Environment.
  - resource: .releaserc.json
  - resource: .github/scripts/changelog-release.mjs
  - resource: .release
about:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "9b73272367381282ece1a5ac61378114079b180d"
status: draft
---

# Overview

The **Semantic release** workflow computes the template's next version from the Conventional Commits on `main`. No file carries the version: copier reads it from the git tag and records it in each repository's answers file.

It has two jobs.

- `plan` previews each pull request into `main` with `--dry-run`, which writes nothing. A broken commit message or a broken script is then caught in review.
- `release` runs only on a push to `main` and sits behind the `release` GitHub Environment.[^semantic-release.yml] It promotes `CHANGELOG.md`'s Unreleased section to a dated heading with `.github/scripts/changelog-release.mjs`, commits it, tags the commit, and publishes a GitHub Release with the same text.

`.release/package-lock.json` pins the release tools, which are installed with `--ignore-scripts`. `.releaserc.json` maps a breaking change to a minor bump, which keeps the template below 1.0.0.

[^semantic-release.yml]: .github/workflows/semantic-release.yml, the header comment
