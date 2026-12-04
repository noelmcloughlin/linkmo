---
type: Playbook
id: https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/browsing-and-publishing
title: Browsing and publishing
description: "The recipes that publish what a linkmo project knows: just browse and build-browse for Datasette, just gen-doc for the schema's pages with example records, gen-openapi for the API's contract, gen-ui-config for a web UI's entity list, and validate-sssom for mapping files."
genre: how-to
resource: README.md
sources:
  - resource: README.md
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/browse-database
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "sha256:ab633579249d2c327cae10e959a2fd644be7352b211ca8581defe5a181d161d7"
status: draft
---

# Overview

Run each recipe from the project folder, or from the root with `just --justfile <slug>-linkmo/justfile <recipe>`.

- `just browse` serves the records in Datasette, and `just build-browse` only builds the database.
- `just gen-doc` writes the schema's pages to `docs/elements`, each class with an example record from your data.
- `just gen-openapi` writes the API's contract to a file, and `just gen-ui-config` writes the list of exposed classes for a web UI of your own.
- `just validate-sssom` checks each `mappings/*.sssom.tsv` file.

The project's own tests fail when the published contract or entity list is out of date.
