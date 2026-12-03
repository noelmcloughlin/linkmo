---
type: Policy
id: https://noelmcloughlin.github.io/linkmo/knowledge/policies/security-policy
title: Security policy
description: "linkmo's security policy: report a vulnerability through GitHub's private vulnerability reporting, only the latest release receives fixes, what runs when the template is applied, what a generated project exposes, what holds each workflow, and three repository settings not yet in force."
genre: reference
resource: SECURITY.md
sources:
  - resource: SECURITY.md
    id: security.md
    excerpt: Only the latest release receives fixes.
about:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/test-workflow
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/link-check-workflow
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/release-workflow
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "c7507afa656d33eae8d049c75610daa34045cc4f"
status: draft
---

# Overview

Report a vulnerability through GitHub's private vulnerability reporting, not a public issue or a pull request. One person maintains the template: expect a first reply in days, and no bounty.

Only the latest release receives fixes.[^security.md] A security fix ships as a patch release and reaches a repository through `copier update`.

## What runs when the template is applied

Copier needs `--trust` for one task, which runs only on the first copy. It runs `scripts/gen_datamodel.py --if-missing` over the schema when the datamodel is missing, and installs nothing.

## What a generated project exposes

- The API's GETs have no authentication. `just serve` binds to 127.0.0.1, and CORS admits only local development origins until `<PACKAGE>_CORS_ORIGINS` widens it.
- The class endpoints only read unless `writable` is `true`. Then a POST needs the key in `<PACKAGE>_API_KEY`, sent in the `X-API-Key` header and compared in constant time.
- The `/scalar` page loads Scalar's script from jsDelivr at its latest version, without subresource integrity. The `/forms` page loads json-editor at a pinned version with an integrity hash.

## What holds the automation

Every workflow declares `permissions: {}` at the top, pins its actions to commit SHAs, and runs harden-runner in audit mode. Three repository settings are not yet in force: required reviewers on the `release` Environment, private vulnerability reporting, and a rule blocking deletion and force-pushes on `main`.

linkml-project-copier, copier, LinkML, FastAPI and Datasette are reported to their own projects.

[^security.md]: SECURITY.md, the section "Supported versions"
