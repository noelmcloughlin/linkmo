---
type: Tutorial
id: https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/getting-started
title: Getting started with linkmo
description: "The walk-through from start to a first answer: what you need (copier 9.4 or later, uv, just), applying the template with copier copy, installing and running the project, adding YAML records under data/, asking questions through the command line and the API, and choosing the exposed classes."
genre: tutorial
resource: README.md
sources:
  - resource: README.md
  - resource: docs/install.md
  - resource: docs/usage.md
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/command-line
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/exposure-file
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/count-table
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:45:24Z"
  revision: "sha256:0e77c5a2809b899ea7773cbba428e698633a8d21cf5535ca4fd0f09255351fe6"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:51:08Z"
---

# Overview

This walk-through follows the README's worked example: a repository whose `pets` schema is a linkml-project-copier project in `.linkml/`, so the schema is `.linkml/src/pets/schema/pets.yaml`.

## What you need

A repository with a LinkML schema, copier 9.4 or later, uv and just. Records are optional.

## Apply the template

From the root of the repository, run `copier copy --trust gh:noelmcloughlin/linkmo .`. linkmo takes the project's name, schema and datamodel from the LinkML project's answers file. With a schema file anywhere else, name it with `-d schema_path=model/pets.yaml`. `--vcs-ref` pins one release.

Commit what the copy writes: the `pets-linkmo/` project, the `.copier-answers.linkmo.yml` answers file, and the datamodel if it was missing.

## Install and run

In `pets-linkmo/`, run `just install` once, then `just test`, `just cli --help` and `just serve`. The API's pages are then at `http://localhost:8000/docs`.

## Add records

The project reads the YAML files under `data/` at the root. A class-named file, such as `Dog-rex.yaml`, holds one record of that class or a list of them. Any other file holds the schema's `tree_root` class.

## Ask questions

`just cli animal` lists every animal, `just cli animal rex` shows one, and `just cli animal --species dog --count` filters and counts. `curl 'localhost:8000/animal?species=dog'` asks the API the same question.

## Choose what is exposed

`just exposure` prints the exposed classes. Copy that list into `exposure.yaml` to choose classes, paths and labels, and fill in `tests/expected_counts.yaml` as the data settles.
