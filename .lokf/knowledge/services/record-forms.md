---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/record-forms
title: Record forms and form page
description: The JSON Schema form a writable linkmo project serves for each class that stores records, at /forms/<command>.json, and the optional /forms page that draws them with json-editor, loaded from the project's vendor copy or the jsDelivr CDN, when the form_page answer is true.
genre: reference
resource: template/{{ linkmo_dir }}/src/{{ python_package }}/forms.py
sources:
  - resource: template/{{ linkmo_dir }}/src/{{ python_package }}/forms.py
  - resource: docs/usage.md
    id: pages-scripts
    excerpt: The pages at `/docs`, `/redoc`, `/scalar` and `/forms` load their scripts from the jsDelivr CDN. To serve them from the project instead, run `just fetch-assets`.
isPartOf:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
generated:
  by: process:ktl-librarian
  at: "2026-12-14T22:19:25Z"
  revision: "8f6b0027a24282233a529f875fa5f55e823727ea"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:51:08Z"
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/page-assets
---

# Overview

A web form needs more of a class than its datamodel's JSON Schema gives: the slots in the order a person fills them in, and the records a reference may name. `forms.py` builds that as plain JSON Schema from the LinkML schema, so any form library that draws JSON Schema can draw it.

A writable project serves one form schema per class that stores records, at `/forms/<command>.json`, and lists them at `/forms/index.json`. A reference offers the identifiers the data holds now, and the handler checks them again when the record arrives.

When the `form_page` answer is `true`, `/forms` is a one-file page that draws those forms, lists the records and stores what a person enters. The page loads json-editor from the project's vendor copy once `just fetch-assets` has made one, and from the jsDelivr CDN otherwise; either way the browser checks it against the pinned hash.[^pages-scripts] `web_assets.py` pins that script, and every script the API's reference pages load, by version and hash.

[^pages-scripts]: docs/usage.md, "The pages' scripts"
