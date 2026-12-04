---
type: Reference
id: https://noelmcloughlin.github.io/linkmo/knowledge/references/linkml-project-copier
title: linkml-project-copier
description: The LinkML community's copier template for a schema project, whose answers file linkmo reads for its defaults, in .linkml/ or at the repository's root; linkmo's CI tests against its v0.5.0 release and its main branch.
genre: reference
resource: https://github.com/linkml/linkml-project-copier
sources:
  - resource: .github/workflows/test.yaml
    id: test.yaml
    excerpt: "sidecar-ref: [v0.5.0, main]"
  - resource: CONTRIBUTING.md
  - resource: docs/install.md
  - resource: SECURITY.md
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:45:24Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:51:08Z"
---

# Overview

[linkml-project-copier](https://github.com/linkml/linkml-project-copier) is the LinkML community's copier template for a schema project. linkmo works beside it and is no part of it.

When a repository holds a linkml-project-copier project, linkmo reads that project's answers in `.linkml/.copier-answers.yml`, or in `.copier-answers.yml` at the root. It takes the project's name, schema and datamodel from them as its defaults.

linkmo's tests render a linkml-project-copier project first and linkmo beside it. CI tests v0.5.0, the release the linkml-sidecar skill installs, and `main`.[^test.yaml] A vulnerability in linkml-project-copier is reported to that project.

[^test.yaml]: .github/workflows/test.yaml, the job's `matrix`
