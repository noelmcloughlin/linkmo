---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/test-workflow
title: Test template workflow
description: "The test.yaml GitHub workflow: on each pull request, each push to main and weekly, it renders the template beside a linkml-project-copier project at v0.5.0 and at main, then runs the generated project's tests with Python 3.11."
genre: reference
resource: .github/workflows/test.yaml
sources:
  - resource: .github/workflows/test.yaml
    id: test.yaml
    excerpt: "sidecar-ref: [v0.5.0, main]"
  - resource: tests
about:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
dependsOn:
  - https://noelmcloughlin.github.io/linkmo/knowledge/references/linkml-project-copier
  - https://noelmcloughlin.github.io/linkmo/knowledge/datasets/pets-fixture
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "9b73272367381282ece1a5ac61378114079b180d"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-14T22:19:25Z"
---

# Overview

The **Test template** workflow checks that the template renders and that the project it generates runs. It runs on each pull request, on each push to `main`, every week, and by hand.

Each run tests two linkml-project-copier refs, `v0.5.0` and `main`.[^test.yaml] `v0.5.0` is the release the linkml-sidecar skill installs, so it is what repositories have. `main` is upstream's next release as it takes shape. A failure on `main` alone means upstream changed, not this template.

The tests under `tests/` build a git repository with a linkml-project-copier project in `.linkml/`, the pets fixture schema and its records, and render linkmo into its root. `uv sync --locked --all-groups` installs the generated project's packages beside copier and pytest, so the same Python runs the project and no test is skipped. The job uses Python 3.11, the oldest the generated project supports, and a read-only token.

[^test.yaml]: .github/workflows/test.yaml, the job's `matrix`
