---
type: Dataset
id: https://noelmcloughlin.github.io/linkmo/knowledge/datasets/pets-fixture
title: Pets fixture
description: The pets schema, records, SSSOM mappings, Python data source and count table under tests/fixtures/pets, which the template's tests render a project from and run it on.
genre: reference
resource: tests/fixtures/pets
sources:
  - resource: tests/fixtures/pets/pets.yaml
    id: pets.yaml
    excerpt: "description: A small schema of animals, the people who adopt them and the shelters that house them."
  - resource: tests/fixtures/pets/expected_counts.yaml
    id: expected_counts.yaml
    excerpt: in the Species enum, so the datamodel rejects that record and every Animal listing
  - resource: tests/helpers.py
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/count-table
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:45:15Z"
status: draft
---

# Overview

The pets fixture is the data the template's tests run on. Its schema, `pets.yaml`, describes animals, the people who adopt them and the shelters that house them.[^pets.yaml]

The folder holds:

- `pets.yaml`, the LinkML schema;
- `data/`, three YAML record files;
- `mappings/pets.sssom.tsv`, an SSSOM mapping file for the `validate-sssom` recipe;
- `pets_source.py`, a Python data source;
- `expected_counts.yaml`, the count table a project would fill in.

One record is rejected on purpose. Smaug's species is not in the `Species` enum, so the datamodel rejects that record, and every `Animal` listing reports one validation error.[^expected_counts.yaml]

[^pets.yaml]: tests/fixtures/pets/pets.yaml, the schema's `description`
[^expected_counts.yaml]: tests/fixtures/pets/expected_counts.yaml, the header comment
