---
type: Playbook
id: https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/keeping-a-project-current
title: Keeping a project current
description: "How to keep a linkmo project in step: regenerate the datamodel when the schema changes, update to a new linkmo release with copier update -a .copier-answers.linkmo.yml, and which files the update leaves alone."
genre: how-to
resource: docs/install.md
sources:
  - resource: docs/install.md
  - resource: docs/architecture.md
  - resource: copier.yaml
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/exposure-file
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/hand-written-operation
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/count-table
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:45:24Z"
  revision: "sha256:4fb289011929d7e71eb8914e83a4da29d92c8912a6033ad468d6e16ca76fd608"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:51:08Z"
---

# Overview

When the schema changes, run `just gen-datamodel` and `just test`, and commit the datamodel.

For a new linkmo release, commit everything, then run from the root:

```bash
copier update -a .copier-answers.linkmo.yml --trust
```

Without `-a`, copier would update the LinkML project instead.

The update keeps the files that are the project's own: `exposure.yaml`, `src/<package>/hand.py`, `tests/test_hand.py`, `tests/expected_counts.yaml`, `project.justfile` for your own recipes, and the project's `README.md`. `copier.yaml` lists the same files under `_skip_if_exists`.
