---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/browse-database
title: Browse database
description: The SQLite database and Datasette metadata a linkmo project builds from the schema and its records with `just build-browse`, served by `just browse` on `http://127.0.0.1:8001` with table pages, foreign-key links and full-text search.
genre: reference
resource: template/{{ linkmo_dir }}/src/{{ python_package }}/browse.py
sources:
  - resource: template/{{ linkmo_dir }}/src/{{ python_package }}/browse.py
  - resource: docs/usage.md
isPartOf:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
dependsOn:
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/data-source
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

The browse database lets a person look through the records in [Datasette](https://datasette.io). `browse.py` builds a SQLite database whose tables and foreign keys follow the schema, and names no class or slot of its own.

The tables come from LinkML's `SQLTableGenerator`, the Python side of `gen-sqltables`. It makes one table per class, abstract classes and mixins included with their inherited columns. Each single-valued reference becomes a foreign key, and each multivalued slot a link table. A record is written to its class table and to the table of every ancestor that shares its identifier, so a reference resolves whichever class its range names.

`just build-browse` builds the database under `browse/`. `just browse` serves it on `http://127.0.0.1:8001`, with full-text search, and builds it first when it is missing. Both steps install the project's browse dependency group on first use.
