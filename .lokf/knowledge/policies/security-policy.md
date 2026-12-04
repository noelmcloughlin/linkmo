---
type: Policy
id: https://noelmcloughlin.github.io/linkmo/knowledge/policies/security-policy
title: Security policy
description: "linkmo's security policy: report a vulnerability through GitHub's private vulnerability reporting, only the latest release receives fixes, what runs when the template is applied, what a generated project exposes, what holds each workflow, and the repository settings that guard `main`, the release tags and the release."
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
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/lint-and-docs-workflow
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/scorecard-workflow
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/codeql-workflow
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:49:17Z"
  revision: "064ec9eee75628d92da4084342ce91050492ef40"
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

Every workflow declares `permissions: {}` at the top, pins its actions to commit SHAs that Dependabot keeps current, and runs harden-runner in audit mode. The test, link, lint and registrar workflows run under read-only tokens. The librarian's agent never holds a write token, and its patch reaches the bundle only through a pull request the maintainer merges. Only the `attach` job of `knowledge-release.yaml` can write, only `publish` and `push-workflows` hold the sync's token, and only `deploy` holds the website's Pages scopes. The release job runs only on a push to `main`, in the `release` Environment, which waits for the maintainer's approval.

Repository settings add these guards:

- GitHub runs no action that is not pinned to a commit.
- A ruleset on `main` blocks deletion and force-pushes and requires linear history.
- A ruleset on `v*` tags stops a release tag from being moved or deleted.
- Private vulnerability reporting, secret scanning with push protection, and Dependabot security updates are on.

linkml-project-copier, copier, LinkML, FastAPI and Datasette are reported to their own projects. The files a generated project owns once they exist are their owner's.

[^security.md]: SECURITY.md, the section "Supported versions"
