---
type: Playbook
id: https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/browsing-and-publishing
title: Browsing and publishing
description: "The recipes that publish what a linkmo project knows: just browse and build-browse for Datasette, just gen-doc for the schema's pages with example records, gen-openapi for the API's contract, gen-ui-config for a web UI's entity list, and validate-sssom for mapping files."
genre: how-to
resource: docs/usage.md
sources:
  - resource: docs/usage.md
  - resource: docs/install.md
  - resource: docs/architecture.md
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/browse-database
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:45:24Z"
  revision: "sha256:366f6fbc131a2a0fdc6d77b224fd656a74812fa86607a3bae9ecc56854d3b419"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:51:08Z"
---

# Overview

Run each recipe from the project folder, or from the root with `just --justfile <slug>-linkmo/justfile <recipe>`.

- `just browse` serves the records in Datasette, and `just build-browse` only builds the database.
- `just gen-doc` writes the schema's pages to `docs/elements`, each class with an example record from your data.
- `just gen-openapi` writes the API's contract to a file, and `just gen-ui-config` writes the list of exposed classes for a web UI of your own.
- `just validate-sssom` checks each `mappings/*.sssom.tsv` file.

The project's own tests fail when the published contract or entity list is out of date.
