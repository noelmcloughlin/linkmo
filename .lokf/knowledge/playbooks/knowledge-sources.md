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
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:45:24Z"
status: draft
---

# Overview

This bundle is derived from the repository's own files. Each row names a source, the classes it yields, and how to re-check it.

| Source | Yields | Re-check |
| --- | --- | --- |
| `copier.yaml`, `template/` | the template `Service`, the command line, API, browse database and forms `Service` concepts, and the `GlossaryTerm` concepts | the module docstrings under `template/{{ linkmo_dir }}/src/`, the header comments of the exposure file and count table templates, and the questions and `_skip_if_exists` in `copier.yaml` |
| `README.md`, `docs/` | the getting-started `Tutorial`, the storing, browsing and keeping-current `Playbook` concepts, and the questions `Reference` | the README's quick start, and the section headings of the install, usage, questions and architecture pages |
| `CONTRIBUTING.md`, `pyproject.toml`, `uv.lock`, `.github/dependabot.yml` | the contributing and releasing `Playbook` concepts | the checklist and the "Releasing" section |
| `SECURITY.md` | the security `Policy` | the section headings and the "What executes here" table |
| `.github/workflows/`, `.github/scripts/`, `.release/`, `.releaserc.json`, `lychee.toml` | one `Service` per workflow | each workflow's header comment, its triggers and its job names |
| `tests/` | the pets fixture `Dataset` and the test workflow `Service` | `tests/helpers.py`'s docstring and `tests/fixtures/pets/` |
| linkml-project-copier on GitHub | the upstream `Reference` | the ref the test workflow's matrix names |

## Left out on purpose

The licence text, the changelog, `llms.txt`, the `knowledge_bundle` link, `.gitignore`, and the ktl-sidecar workflow and pull request template copies are listed under `exclusions` with their reasons.
