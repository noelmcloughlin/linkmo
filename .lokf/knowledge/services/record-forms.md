---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/record-forms
title: Record forms and form page
description: The JSON Schema form a writable linkmo project serves for each class that stores records, at /forms/<command>.json, and the optional /forms page that draws them with json-editor from the jsDelivr CDN when the form_page answer is true.
genre: reference
resource: template/{{ linkmo_dir }}/src/{{ python_package }}/forms.py
sources:
  - resource: template/{{ linkmo_dir }}/src/{{ python_package }}/forms.py
  - resource: docs/usage.md
isPartOf:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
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

A web form needs more of a class than its datamodel's JSON Schema gives: the slots in the order a person fills them in, and the records a reference may name. `forms.py` builds that as plain JSON Schema from the LinkML schema, so any form library that draws JSON Schema can draw it.

A writable project serves one form schema per class that stores records, at `/forms/<command>.json`, and lists them at `/forms/index.json`. A reference offers the identifiers the data holds now, and the handler checks them again when the record arrives.

When the `form_page` answer is `true`, `/forms` is a one-file page that draws those forms, lists the records and stores what a person enters. The page loads json-editor from the jsDelivr CDN, so it needs the network. `server.py` pins that script by version and hash.
