---
type: Playbook
id: https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/knowledge-sources
title: Knowledge sources
description: Map of the repository locations this bundle was derived from, the classes each yields, the files left out on purpose, and how to re-check each on a future refresh.
genre: how-to
resource: .
sources:
  - resource: README.md
  - resource: docs
  - resource: copier.yaml
  - resource: template
  - resource: tests
  - resource: CONTRIBUTING.md
  - resource: SECURITY.md
  - resource: pyproject.toml
  - resource: uv.lock
  - resource: .github/workflows/test.yaml
  - resource: .github/workflows/semantic-release.yml
  - resource: .github/workflows/links.yaml
  - resource: .github/workflows/codeql.yml
  - resource: .github/workflows/scorecard.yml
  - resource: .github/scripts
  - resource: .github/dependabot.yml
  - resource: .release
  - resource: .releaserc.json
  - resource: lychee.toml
  - resource: AI_COVENANT.md
  - resource: .github/ISSUE_TEMPLATE
  - resource: .github/pull_request_template.md
  - resource: .github/workflows/lint-and-docs.yaml
  - resource: .markdownlint-cli2.jsonc
exclusions:
  - resource: LICENSE
    reason: The Apache-2.0 licence text, which pyproject.toml names as the licence.
  - resource: CHANGELOG.md
    reason: Records history; concepts say what holds now, and the release concepts cite the workflow that writes it.
  - resource: llms.txt
    reason: Points agents at this bundle and states nothing about the template.
  - resource: knowledge_bundle
    reason: A link to .lokf/knowledge, the bundle itself.
  - resource: .gitignore
    reason: Configures git for this repository and describes no behaviour of the template.
  - resource: .github/workflows/knowledge-librarian.yaml
    reason: A ktl-sidecar copy that keeps this bundle, not the template.
  - resource: .github/workflows/knowledge-registrar.yaml
    reason: A ktl-sidecar copy that keeps this bundle, not the template.
  - resource: .github/workflows/knowledge-release.yaml
    reason: A ktl-sidecar copy that keeps this bundle, not the template.
  - resource: .github/workflows/knowledge-sync.yaml
    reason: A ktl-sidecar copy that keeps this bundle, not the template.
  - resource: .github/PULL_REQUEST_TEMPLATE/knowledge-sync.md
    reason: A ktl-sidecar copy that keeps this bundle, not the template.
  - resource: CODE_OF_CONDUCT.md
    reason: The Contributor Covenant's text, which CONTRIBUTING.md names as the code of conduct.
  - resource: .editorconfig
    reason: Configures editors for this repository and describes no behaviour of the template.
  - resource: .github/workflows/knowledge-website.yaml
    reason: A ktl-website copy that builds and publishes this bundle's site, not the template.
  - resource: website
    reason: The ktl-website skill's site code and this repository's values for it, which describe no behaviour of the template.
generated:
  by: process:ktl-librarian
  at: "2026-12-14T22:19:25Z"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:51:08Z"
---

# Overview

This bundle is derived from the repository's own files. Each row names a source, the classes it yields, and how to re-check it.

| Source | Yields | Re-check |
| --- | --- | --- |
| `copier.yaml`, `template/` | the template `Service`, the command line, API, browse database, forms and page assets `Service` concepts, and the `GlossaryTerm` concepts | the module docstrings under `template/{{ linkmo_dir }}/src/`, the header comments of the exposure file and count table templates, and the questions and `_skip_if_exists` in `copier.yaml` |
| `README.md`, `docs/` | the getting-started `Tutorial`, the storing, browsing and keeping-current `Playbook` concepts, and the questions `Reference` | the README's quick start, and the section headings of the install, usage, questions and architecture pages |
| `CONTRIBUTING.md`, `.github/pull_request_template.md`, `pyproject.toml`, `uv.lock`, `.github/dependabot.yml` | the contributing and releasing `Playbook` concepts | the checklist and the "Releasing" section |
| `AI_COVENANT.md`, `.github/ISSUE_TEMPLATE/` | the AI covenant `Policy` | the section headings, and the "AI Assistance" note that ends each template |
| `SECURITY.md` | the security `Policy` | the section headings and the "What executes here" table |
| `.github/workflows/`, `.github/scripts/`, `.release/`, `.releaserc.json`, `lychee.toml`, `.markdownlint-cli2.jsonc` | one `Service` per workflow | each workflow's header comment, its triggers and its job names |
| `tests/` | the pets fixture `Dataset` and the test workflow `Service` | `tests/helpers.py`'s docstring and `tests/fixtures/pets/` |
| linkml-project-copier on GitHub | the upstream `Reference` | the ref the test workflow's matrix names |

## Left out on purpose

The licence text, the changelog, `llms.txt`, the `knowledge_bundle` link, `.gitignore`, `.editorconfig`, the code of conduct, the ktl-sidecar workflow and pull request template copies, and the ktl-website workflow and `website/` folder are listed under `exclusions` with their reasons.
