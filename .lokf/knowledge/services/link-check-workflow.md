---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/link-check-workflow
title: Check links workflow
description: "The links.yaml GitHub workflow: lychee checks every link in the repository's Markdown on each pull request, each push to main and weekly, as lychee.toml configures, and GitHub issue and pull request links are checked through GitHub's API."
genre: reference
resource: .github/workflows/links.yaml
sources:
  - resource: .github/workflows/links.yaml
  - resource: lychee.toml
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "9b73272367381282ece1a5ac61378114079b180d"
status: draft
---

# Overview

The **Check links** workflow runs lychee over every Markdown file in the repository, so link rot is caught between pull requests. It runs on each pull request, on each push to `main`, every week, and by hand.

`lychee.toml` says how lychee handles github.com. It skips GitHub issue and pull request pages, which can answer a CI runner with an error while the page works elsewhere, and a later step checks each such link through GitHub's API instead. It also skips the virtual environment, the ruff cache and the `knowledge_bundle` link, which holds the same files as `.lokf/knowledge/`.
