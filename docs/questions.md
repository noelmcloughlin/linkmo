# The questions

Copier asks these questions at the copy. `--defaults` takes every default, and `-d <question>=<answer>` gives one answer. Each item names a question, then gives its default or what the answer holds.

- `sidecar_answers_file`: the LinkML project's answers file, found in `.linkml/` or at the root. Give `-d sidecar_answers_file=<path>` for one elsewhere.
- `schema_path`: the schema, from the root, or `pkg:<package>/<path>` inside an installed package.
- `project_slug`: the LinkML project's name, else the schema file's. It names the folder, the package and the command.
- `linkmo_dir` and `python_package`: `<slug>-linkmo` and `<slug>_linkmo`.
- `datamodel_module`: the LinkML project's `<slug>.datamodel.<slug>_pydantic`, else `<package>.<slug>_pydantic`, or any installed module.
- `root_class`: empty for the class the schema marks `tree_root`.
- `exposure_file`: `exposure.yaml`.
- `data_source`: `yaml` or `python`. With `yaml`, `data_path` is `data` or `pkg:<package>/<path>`. With `python`, `data_object` is `module:attribute`, and a class or function found there is called once.
- `writable` and `form_page`: `false`. `writable` is not asked for a `pkg:` data folder, which the project cannot write to.
- `requirements`, when a path starts with `pkg:`: the package's name with dashes, such as `[ai-atlas-nexus]`. Answer `[]` to use an environment that has it, with `LINKMO_PYTHON` set to its Python.
- `cli_framework` and `api`: `click` and `fastapi`, the only choices for now.
- `command_name`: the slug with dashes.
- `env_prefix`: the package's name in capitals, as in `PETS_LINKMO_DATA`.
- `openapi_file` and `entities_file`: `<slug>-linkmo/docs/openapi.json` and `<slug>-linkmo/ui/entities.json`, where `gen-openapi` and `gen-ui-config` write.
