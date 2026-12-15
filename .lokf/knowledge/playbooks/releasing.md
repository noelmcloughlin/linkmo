---
type: Playbook
id: https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/releasing
title: Releasing the template
description: "How a linkmo release is cut: which commit types release, why a pull request title needs its type, what the release workflow does on a merge to main, the release Environment's reviewers, and the rule that keeps the template below 1.0.0."
genre: how-to
resource: CONTRIBUTING.md
sources:
  - resource: CONTRIBUTING.md
    id: contributing.md
    excerpt: "`feat:`, `fix:`, `perf:` and `security:` commits, reverts made with `git revert`, and breaking changes cut a release."
  - resource: .releaserc.json
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/release-workflow
generated:
  by: process:ktl-librarian
  at: "2026-12-15T07:57:52Z"
  revision: "sha256:74036f3912664302617b6ad986819a7ff76fcbc232d6cde5c53f754cb3443ee5"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-14T22:19:25Z"
---

# Overview

`feat:`, `fix:`, `perf:` and `security:` commits, reverts made with `git revert`, and breaking changes cut a release.[^contributing.md] A pull request that would release needs a releasing type in its title too, because a squash merge can take its subject from the title.

On a merge to `main`, the release workflow dates the Unreleased section of `CHANGELOG.md`, commits it, tags `vX.Y.Z` and publishes the GitHub Release with the same text. It refuses an empty section. No file carries the version: copier reads the tag. While `KNOWLEDGE_RELEASE_ENABLED` is `true`, the workflow then dispatches `knowledge-release.yaml`, which attaches the knowledge bundle to the release as a zip.

The release job starts only when a commit since the last tag would release. It runs in the `release` Environment, which waits for a maintainer's approval. Keep a required reviewer there, or such a merge releases with no person's step.

Below 1.0.0 a breaking change bumps the minor version, by a rule in `.releaserc.json`. Reaching 1.0.0 means removing that rule in a pull request of its own.

[^contributing.md]: CONTRIBUTING.md, the section "Releasing"
