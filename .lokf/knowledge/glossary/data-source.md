---
type: GlossaryTerm
id: https://noelmcloughlin.github.io/linkmo/knowledge/glossary/data-source
title: Data source
description: "Where a linkmo project's records come from, as the data_source answer chooses: a directory of YAML instance files read through the datamodel, or a Python object with query(class_name, **filters); how files map to classes and how records that share an identifier merge."
definition: "The object that answers query(class_name, **filters) for a linkmo project: a directory of YAML instance files, or a Python object the data_object answer names."
genre: reference
resource: template/{{ linkmo_dir }}/src/{{ python_package }}/sources.py
sources:
  - resource: template/{{ linkmo_dir }}/src/{{ python_package }}/sources.py
  - resource: docs/usage.md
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

A data source answers one question, `query(class_name, **filters)`: the records of a class and of its subclasses whose slots hold the given values. A record matches a filter when the slot equals the value or, for a multivalued slot, when its list holds the value.

The `data_source` answer chooses one of two kinds.

- `yaml` reads every `.yaml`, `.yml` and `.json` file under the data directory once. A file whose name starts with a class name and a dash, as in `Person-001.yaml`, holds records of that class. Any other file holds an instance of the root class, or a list of them. A directory that does not exist holds no records, and a warning says so.
- `python` uses the object the `data_object` answer names, as `module:attribute`. A writable project stores a record through the object's own `create(class_name, record)`.

Two records that share an identifier are one record when one's class is the other's or an ancestor of it. They are merged before they are validated. A record the datamodel rejects is left out and reported under `validation_errors`.
