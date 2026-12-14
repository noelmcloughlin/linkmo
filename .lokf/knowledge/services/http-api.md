---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
title: Generated HTTP API
description: "The FastAPI application a linkmo project generates: a GET listing per exposed class with one query parameter per slot, hand-written operations, a key-protected POST per class in a writable project, the OpenAPI 3.1 contract at /openapi.json, and the /health and /ready probes."
genre: reference
resource: template/{{ linkmo_dir }}/src/{{ python_package }}/api_kernel.py
sources:
  - resource: template/{{ linkmo_dir }}/src/{{ python_package }}/api_kernel.py
  - resource: template/{{ linkmo_dir }}/src/{{ python_package }}/server.py
  - resource: docs/usage.md
    id: usage.md
    excerpt: The API publishes its OpenAPI 3.1 contract at `/openapi.json`, with pages at `/docs`, `/redoc` and `/scalar`.
  - resource: docs/usage.md
    id: pages-scripts
    excerpt: The pages at `/docs`, `/redoc`, `/scalar` and `/forms` load their scripts from the jsDelivr CDN. To serve them from the project instead, run `just fetch-assets`.
isPartOf:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
dependsOn:
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/exposure-file
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/data-source
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/hand-written-operation
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/page-assets
generated:
  by: process:ktl-librarian
  at: "2026-12-14T22:19:25Z"
  revision: "8f6b0027a24282233a529f875fa5f55e823727ea"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:51:08Z"
---

# Overview

The generated API is a FastAPI application. `api_kernel.py` registers its endpoints from the exposure file and the schema, and `server.py` adds CORS, caching and the probes.

The API has three kinds of endpoint.

- A class listing, such as `GET /dog`, is one GET per exposed class. Its query parameters are the slots of the class, so a slot added to the schema becomes a filter without a code change.
- A hand-written operation, such as `GET /summary`, is bound to a function in `hand.py` through the exposure file's overlay.
- In a writable project, a class with an identifier also has a POST, such as `POST /dog`, whose body is one new record.

A POST needs a key. When `<PREFIX>_API_KEY` is set, the caller sends it in the `X-API-Key` header. When it is not set, every POST is refused with a 503, unless `<PREFIX>_ALLOW_UNAUTHENTICATED_WRITES` is `1`, which is for a trusted network only.

The records are read once at startup, so `/ready` answers 200 only when the data source has loaded. The API publishes its OpenAPI 3.1 contract at `/openapi.json`, with pages at `/docs`, `/redoc` and `/scalar`, which load their scripts from the project's vendor copy at `/assets/<name>` once `just fetch-assets` has made one, and from the jsDelivr CDN otherwise.[^usage.md][^pages-scripts] A listing answers with `{"items", "count", "validation_errors"}`, and one record with `{"item"}`, the same JSON the command line prints.

`just serve` runs the API on port 8000 by default, and `just gen-openapi` writes its contract to a file without starting a server.

[^usage.md]: docs/usage.md, "Ask questions", which also gives the port

[^pages-scripts]: docs/usage.md, "The pages' scripts"
