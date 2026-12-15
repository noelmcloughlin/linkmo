---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/page-assets
title: Page script assets
description: The pinned copies of Swagger UI, ReDoc, Scalar and json-editor that `just fetch-assets` writes to vendor/ from npm's registry or package files, kept only when each file's hash matches the pin; the API then serves /docs, /redoc, /scalar and the form page from /assets/<name> instead of the jsDelivr CDN.
genre: reference
resource: template/{{ linkmo_dir }}/src/{{ python_package }}/web_assets.py
sources:
  - resource: template/{{ linkmo_dir }}/src/{{ python_package }}/web_assets.py
  - resource: docs/usage.md
    id: pages-scripts
    excerpt: The pages at `/docs`, `/redoc`, `/scalar` and `/forms` load their scripts from the jsDelivr CDN. To serve them from the project instead, run `just fetch-assets`.
  - resource: CONTRIBUTING.md
    id: contributing-web-assets
    excerpt: "`web_assets.py` pins each script of the API pages and the form page by version and hash. Change both together. The hash is `openssl dgst -sha384 -binary <file> | openssl base64 -A` over the file in the npm package."
isPartOf:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
generated:
  by: process:ktl-librarian
  at: "2026-12-14T22:19:25Z"
  revision: "8f6b0027a24282233a529f875fa5f55e823727ea"
status: draft
---

# Overview

`web_assets.py` pins one `Asset` per script: its npm package, version, the path inside the package, and the subresource-integrity hash of the pinned file. Swagger UI, ReDoc and Scalar are pinned for every project, and json-editor is pinned too, for a writable project that answers `form_page` true.

`just fetch-assets` writes a copy of each pinned script to `vendor/`, which git ignores. It takes a registry address, `.tgz` files or a folder of them at the command line, else the registry npm is set up to use, and keeps a file only when its hash matches the pin.[^pages-scripts]

The server serves each copy at `/assets/<name>`. `/docs`, `/redoc`, `/scalar` and the form page load their script from there once a copy exists, and from the jsDelivr CDN otherwise; either way the browser checks the loaded script against the pinned hash.[^pages-scripts]

Change a script's version and its hash in `web_assets.py` together. Take the hash with `openssl dgst -sha384 -binary <file> | openssl base64 -A` over the file in the npm package.[^contributing-web-assets]

[^pages-scripts]: docs/usage.md, "The pages' scripts"
[^contributing-web-assets]: CONTRIBUTING.md, the checklist bullet on `web_assets.py`
