---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/command-line
title: Generated command line
description: "The click command line a linkmo project generates from the schema and the exposure file: one command per exposed class with one option per slot, one command per hand-written operation, an add command in a writable project, and a local or an API mode."
genre: reference
resource: template/{{ linkmo_dir }}/src/{{ python_package }}/cli.py
sources:
  - resource: template/{{ linkmo_dir }}/src/{{ python_package }}/cli.py
  - resource: docs/usage.md
isPartOf:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
dependsOn:
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/exposure-file
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/data-source
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/hand-written-operation
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:45:24Z"
  revision: "c7507afa656d33eae8d049c75610daa34045cc4f"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:51:08Z"
---

# Overview

The generated command line is built from data, not code. `exposure.py` joins the exposure file and the schema, and `cli.py` turns the result into one click command per exposed class. Each slot of the class becomes one option. Each hand-written operation in the exposure file's overlay becomes one command too.

Every command runs in one of two modes.

- Local mode, the default, reads the data in the same process.
- API mode sends the same question to a running server and prints its answer.

`<PREFIX>_MODE` sets the default mode, and `<PREFIX>_API_URL` names the server.

A writable project also has `add`, with one command per exposed class that has an identifier. Each slot is an option that gives the slot's value, and `--from-file` reads the record from a YAML or JSON file. In API mode the record goes to the class's POST with the key from `<PREFIX>_API_KEY`.

From the project folder, `just cli` runs the command line.
