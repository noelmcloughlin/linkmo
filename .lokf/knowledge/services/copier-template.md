---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
title: linkmo copier template
description: "The copier template itself, copier.yaml and the template/ folder: applied at the root of a repository with copier copy, it asks its questions, records the answers in .copier-answers.linkmo.yml, and writes a <slug>-linkmo project with a command line, an HTTP API, a browse database and tests over a LinkML schema."
genre: reference
resource: copier.yaml
sources:
  - resource: copier.yaml
    id: copier.yaml
    excerpt: "_answers_file: .copier-answers.linkmo.yml"
  - resource: README.md
  - resource: template
hasPart:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/command-line
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/browse-database
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/references/copier-questions
  - https://noelmcloughlin.github.io/linkmo/knowledge/references/linkml-project-copier
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "c7507afa656d33eae8d049c75610daa34045cc4f"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:45:24Z"
---

# Overview

linkmo is a [copier](https://copier.readthedocs.io) template for a repository that holds a LinkML schema. `copier.yaml` holds its questions and settings, and the `template/` folder holds the files it renders.

A person applies it from the root of the repository with `copier copy --trust gh:noelmcloughlin/linkmo .`. The copy writes one folder, `<slug>-linkmo/`, named after the schema. That folder holds the generated command line, the HTTP API, the browse database, the schema pages and the project's own tests.

The template records its answers in `.copier-answers.linkmo.yml`, a file of its own.[^copier.yaml] A repository that also uses linkml-project-copier therefore keeps two answers files, and each template is updated on its own.

Copier needs `--trust` for one task. On the first copy only, the task runs `scripts/gen_datamodel.py --if-missing`, which writes the Python datamodel when it is missing and installs nothing. The template writes nothing inside a linkml-project-copier project's `.linkml/` folder.

[^copier.yaml]: copier.yaml, the `_answers_file` setting; the `_tasks` setting holds the first-copy task
