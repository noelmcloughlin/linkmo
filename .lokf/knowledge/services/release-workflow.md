---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/release-workflow
title: Semantic release workflow
description: "The semantic-release.yml GitHub workflow: it checks each pull request whose commits would release, and on a push to main that would release, in the release Environment, it dates the changelog's Unreleased section, tags vX.Y.Z and publishes the GitHub Release."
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
  at: "2026-12-15T07:57:52Z"
  revision: "sha256:7ddbc518c25a5bd4e3d3053feda05600f5eab5f3a9fc085dc5e36f4f4075c4d1"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2027-01-01T13:48:57Z"
---

# Overview

The **Semantic release** workflow computes the template's next version from the Conventional Commits on `main`. No file carries the version: copier reads it from the git tag and records it in each repository's answers file.

It has three jobs.

- `plan` checks each pull request into `main`. When its commits would release, the changelog needs an entry and the title a releasing type.
- `due` reads whether a commit since the last tag would release, and `release` starts only if one would. A push that would release nothing asks for no approval.
- `release` runs only on a push to `main` and sits behind the `release` GitHub Environment.[^semantic-release.yml] It promotes `CHANGELOG.md`'s Unreleased section to a dated heading with `.github/scripts/changelog-release.mjs`, commits it, tags the commit, and publishes a GitHub Release with the same text.

`.release/package-lock.json` pins the release tools, which are installed with `--ignore-scripts`. `.releaserc.json` maps a breaking change to a minor bump, which keeps the template below 1.0.0.

[^semantic-release.yml]: .github/workflows/semantic-release.yml, the header comment
