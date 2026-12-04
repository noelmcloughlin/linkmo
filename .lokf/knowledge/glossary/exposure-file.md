---
type: GlossaryTerm
id: https://noelmcloughlin.github.io/linkmo/knowledge/glossary/exposure-file
title: Exposure file
description: The YAML file in a linkmo project, exposure.yaml by default, that names which schema classes the command line and the API expose, under which paths, which parameters they add, and which hand-written operations exist beside them.
definition: The file, exposure.yaml by default, that says which classes of the schema the command line and the API expose, under which path, and which operations written by hand exist beside them.
genre: reference
resource: template/{{ linkmo_dir }}/src/{{ python_package }}/exposure.py
sources:
  - resource: template/{{ linkmo_dir }}/src/{{ python_package }}/exposure.py
  - resource: template/{{ linkmo_dir }}/{{ exposure_file }}.jinja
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

The exposure file says which classes of the schema the command line and the API expose, under which path, and which operations written by hand exist beside them. Everything else about a class, such as its filters, comes from the schema. The command line and the API both read it through `exposure.py`.

When the exposure file names no classes, they are derived from the schema: every class that a collection slot of the root class holds, or every concrete class when there is no root, less the classes the file excludes. `just exposure` prints that list in the file's own format, ready to copy in and edit.

The file has three parts under `generator_args.openapi`: `expose` names the classes and any added parameters, `exclude` leaves classes out, and `overlay` is merged into the generated OpenAPI document. Its shape follows the configuration proposed for LinkML's gen-openapi in linkml/linkml#3871. The template creates the file once and never overwrites it.
