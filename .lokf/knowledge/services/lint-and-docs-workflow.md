---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/lint-and-docs-workflow
title: Lint and docs workflow
description: "The lint-and-docs.yaml GitHub workflow: ShellCheck, actionlint, markdownlint and codespell run on each pull request and each push to main, and a word count holds CONTRIBUTING.md to 1000 words and SECURITY.md to 900."
genre: reference
resource: .github/workflows/lint-and-docs.yaml
sources:
  - resource: .github/workflows/lint-and-docs.yaml
    id: lint-and-docs.yaml
    excerpt: for pair in CONTRIBUTING.md:1000 SECURITY.md:900; do
  - resource: .markdownlint-cli2.jsonc
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/test-workflow
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/link-check-workflow
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:49:17Z"
  revision: "064ec9eee75628d92da4084342ce91050492ef40"
status: draft
---

# Overview

The **Lint & docs** workflow runs static checks on the repository's shell scripts, its workflows and its Markdown. It runs on each pull request, on each push to `main`, and by hand. Each job checks the repository out under a read-only token.

It has four jobs.

- **Lint shell scripts** runs ShellCheck on each tracked shell script, and on each executable with no extension whose first line names a shell.
- **Lint GitHub Actions workflows** runs actionlint.
- **Hold the governance files to their word budgets** fails when `CONTRIBUTING.md` has more than 1000 words, or `SECURITY.md` more than 900.[^lint-and-docs.yaml]
- **Lint Markdown and spelling** runs markdownlint on every Markdown file, as `.markdownlint-cli2.jsonc` configures it, and then codespell.

The template's tests belong to `test.yaml`, and the links to `links.yaml`.

[^lint-and-docs.yaml]: .github/workflows/lint-and-docs.yaml, the `word-budgets` job
