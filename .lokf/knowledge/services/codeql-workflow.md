---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/codeql-workflow
title: CodeQL workflow
description: "The codeql.yml GitHub workflow: it scans the repository's Python, JavaScript and workflows with GitHub's CodeQL on each pull request, each push to main and weekly, and adds each finding to the code scanning alerts."
genre: reference
resource: .github/workflows/codeql.yml
sources:
  - resource: .github/workflows/codeql.yml
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "9b73272367381282ece1a5ac61378114079b180d"
status: draft
---

# Overview

The **CodeQL** workflow scans this repository's Python, its JavaScript and its workflows with GitHub's CodeQL. Each finding becomes a code scanning alert. It reads each language without building or running it, under a read-only token beside the `security-events: write` permission its upload needs.

It runs on each pull request, on each push to `main`, every Wednesday, and by hand.
