---
type: GlossaryTerm
id: https://noelmcloughlin.github.io/linkmo/knowledge/glossary/hand-written-operation
title: Hand-written operation
description: A function in a linkmo project's hand.py that the exposure file's overlay binds to a path, which the API serves and the command line offers as a command; the template creates hand.py once, starting with summary.
definition: A function in the project's hand.py that becomes an API operation and a command when the exposure file's overlay binds a path to it through its operationId.
genre: reference
resource: template/{{ linkmo_dir }}/src/{{ python_package }}/hand.py.jinja
sources:
  - resource: template/{{ linkmo_dir }}/src/{{ python_package }}/hand.py.jinja
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/exposure-file
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "19d87a0d28292277292894e9fdea6c0d73bb1464"
status: draft
---

# Overview

A function in `hand.py` becomes an operation when the exposure file's overlay binds a path to it, with `operationId: hand.<function name>`. The API registers it with the parameters the overlay declares, and the command line offers it as a command with the same parameters.

The function may return any JSON-like value, pydantic models included, and may raise `QueryError` to answer with an HTTP status. It is the place for the project's own logic, such as lookups across classes that the schema cannot express.

The template creates `hand.py` once, with `summary`, a count of each class's records, and never overwrites it.
