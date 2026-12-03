---
type: Playbook
id: https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/keeping-a-project-current
title: Keeping a project current
description: "How to keep a linkmo project in step: regenerate the datamodel when the schema changes, update to a new linkmo release with copier update -a .copier-answers.linkmo.yml, and which files the update leaves alone."
genre: how-to
resource: README.md
sources:
  - resource: README.md
  - resource: copier.yaml
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/exposure-file
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/hand-written-operation
  - https://noelmcloughlin.github.io/linkmo/knowledge/glossary/count-table
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "sha256:ab633579249d2c327cae10e959a2fd644be7352b211ca8581defe5a181d161d7"
status: draft
---

# Overview

When the schema changes, run `just gen-datamodel` and `just test`, and commit the datamodel.

For a new linkmo release, commit everything, then run from the root:

```bash
copier update -a .copier-answers.linkmo.yml --trust
```

Without `-a`, copier would update the LinkML project instead.

The update keeps the files that are the project's own: `exposure.yaml`, `src/<package>/hand.py`, `tests/test_hand.py`, `tests/expected_counts.yaml`, `project.justfile` for your own recipes, and the project's `README.md`. `copier.yaml` lists the same files under `_skip_if_exists`.
