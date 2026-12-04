---
type: Playbook
id: https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/contributing
title: Contributing to the template
description: "The checklist for work on the linkmo template: run the tests with LINKMO_TEST_PYTHON, keep _skip_if_exists and the architecture page's list of owned files in agreement, read the schema through exposure.py and schema.py, commit uv.lock with pyproject.toml, pin actions and json-editor, and write one signed-off conventional commit per change."
genre: how-to
resource: CONTRIBUTING.md
sources:
  - resource: CONTRIBUTING.md
  - resource: pyproject.toml
  - resource: uv.lock
  - resource: .github/dependabot.yml
  - resource: .github/pull_request_template.md
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/test-workflow
  - https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/releasing
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/lint-and-docs-workflow
  - https://noelmcloughlin.github.io/linkmo/knowledge/policies/ai-covenant
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:49:17Z"
  revision: "sha256:31ba7210ab39bc234120538a1ac1f6215ec308963546e48911c5c27b5eafc1d4"
status: draft
---

# Overview

1. Run the tests before a pull request, with `uv sync --all-groups` and then `LINKMO_TEST_PYTHON="$PWD/.venv/bin/python" uv run pytest`. Without `LINKMO_TEST_PYTHON` the tests that run the project are skipped. `LINKML_PROJECT_COPIER_REF` chooses the linkml-project-copier ref, `main` by default.
2. Keep `_skip_if_exists` in `copier.yaml` and the "Files you own" list in `docs/architecture.md` in agreement.
3. End a file that needs answers in `.jinja`.
4. Read the schema through `exposure.py` and `schema.py` in generated code, never by class or slot name.
5. Change the `project` group in `pyproject.toml` with any change to the generated project's dependencies, and commit `uv.lock` with any change to `pyproject.toml`, because CI installs with `uv sync --locked`.
6. Pin actions to commit SHAs, with the version in a trailing comment. Dependabot bumps them.
7. Change json-editor's version and hash in `server.py` together.
8. Write comments, docs and messages in plain prose.
9. Make one commit per change, with a one-line conventional subject under 80 characters, signed off with `git commit -s`, and add a line to the changelog under Unreleased.
