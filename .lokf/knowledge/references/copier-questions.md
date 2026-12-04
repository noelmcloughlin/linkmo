---
type: Reference
id: https://noelmcloughlin.github.io/linkmo/knowledge/references/copier-questions
title: The template's questions
description: "Each question the linkmo template asks and its default: the schema path, the project slug and folder, the datamodel module, the root class, the exposure file, the data source, writable and form_page, requirements for pkg: paths, the framework choices, the command name, the environment prefix and the published files."
genre: reference
resource: docs/questions.md
sources:
  - resource: docs/questions.md
  - resource: copier.yaml
about:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:45:24Z"
  revision: "sha256:f5a11d38e64ea40d0b0d694e0020d0af15f636a4254463ceda67a527ad03b990"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:51:08Z"
---

# Overview

`copier.yaml` asks these questions, and `--defaults` takes every default. Answer one at the command line with `-d <question>=<value>`.

- `sidecar_answers_file`: the LinkML project's answers file, found in `.linkml/` or at the root.
- `schema_path`: the schema, from the root, or `pkg:<package>/<path>` inside an installed package.
- `project_slug`: the LinkML project's name, else the schema file's. It names the folder, the package and the command.
- `linkmo_dir` and `python_package`: `<slug>-linkmo` and `<slug>_linkmo`.
- `datamodel_module`: the LinkML project's `<slug>.datamodel.<slug>_pydantic`, else `<package>.<slug>_pydantic`, or any installed module.
- `root_class`: empty for the class the schema marks `tree_root`.
- `exposure_file`: `exposure.yaml`.
- `data_source`: `yaml` or `python`. With `yaml`, `data_path` is `data` or `pkg:<package>/<path>`. With `python`, `data_object` is `module:attribute`.
- `writable` and `form_page`: `false`. `writable` is not asked for a `pkg:` data folder, which the project cannot write to.
- `requirements`, asked only when a path starts with `pkg:`: the distributions that install those packages.
- `cli_framework` and `api`: `click` and `fastapi`, the only choices for now.
- `command_name`: the slug with dashes.
- `env_prefix`: the package's name in capitals, as in `PETS_LINKMO_DATA`.
- `openapi_file` and `entities_file`: `<slug>-linkmo/docs/openapi.json` and `<slug>-linkmo/ui/entities.json`, where `gen-openapi` and `gen-ui-config` write.
