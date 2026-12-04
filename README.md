# linkmo

[![Test template](https://github.com/noelmcloughlin/linkmo/actions/workflows/test.yaml/badge.svg)](https://github.com/noelmcloughlin/linkmo/actions/workflows/test.yaml)
[![Licence](https://img.shields.io/github/license/noelmcloughlin/linkmo?label=licence)](LICENSE)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/noelmcloughlin/linkmo/badge)](https://scorecard.dev/viewer/?uri=github.com/noelmcloughlin/linkmo)

linkmo is a [copier](https://copier.readthedocs.io) template for a repository with a [LinkML](https://linkml.io) schema. It adds one folder with a command line, an HTTP API, a browse database, schema pages and tests over the schema and its data. It can also store new records, checked against the schema, through the command line, the API or a web form.

The command line and the API are built from the schema at each start, so a new slot is a filter at the next run.

This page follows one repository whose `pets` schema is a [linkml-project-copier](https://github.com/linkml/linkml-project-copier) project in `.linkml/`, so the schema is `.linkml/src/pets/schema/pets.yaml`.

> **Only want to ask?** Install `ktl-docent` into any agent you use, by a route from [the install page](https://w3id.org/ktl/docs/install/), and ask it about this federation. It answers from the bundle and says how far each answer has been checked.
>
> **Agents:** if `.lokf/knowledge/index.md` exists, read it first. `llms.txt` says how to weigh it.

## 1. Apply the template

You need [copier](https://copier.readthedocs.io) 9.4 or later, [uv](https://docs.astral.sh/uv/) and [just](https://just.systems). From the root of the repository:

```bash
copier copy --trust gh:noelmcloughlin/linkmo .
```

linkmo finds a linkml-project-copier project in `.linkml/` or at the root, and copier asks [the other questions](#the-questions). [Install](docs/install.md) covers a schema elsewhere, pinning a release, a missing datamodel and a schema inside an installed package. Commit whatever the copy writes.

## 2. Install and run

```bash
cd pets-linkmo
just install          # uv sync, once
just gen-datamodel    # optional if datamodel is missing
just test
just cli --help       # the command line
just serve            # the API, on http://localhost:8000/docs
```

From the root, run `just --justfile pets-linkmo/justfile <recipe>`. `just --list` shows them all.

## 3. Add records

The project reads the YAML files under `data/` at the root, or the folder the `data_path` answer names. A class-named file, such as `Dog-rex.yaml`, holds one record of that class or a list of them. Any other file holds an instance of the schema's `tree_root` class, whose multivalued slots list the records, such as `animals:` and `people:`.

Two records with the same identifier are merged when one record's class is the other's class or an ancestor of it, so a second file can add to a record. A record the datamodel rejects is left out and reported under `validation_errors`.

To read records from code, answer `data_source` with `python`, and `data_object` with `module:attribute`, which names an object that has `query(class_name, **filters)`.

## 4. Ask questions

```bash
just cli animal                          # every animal
just cli animal rex                      # one record, by its identifier
just cli animal --species dog --count    # a filter, and the number only
just cli animal --mode api               # ask the running server
curl 'localhost:8000/animal?species=dog'
```

- Each exposed class is a command and an endpoint. Each slot is an option and a query parameter, under its alias if it has one. An enum slot offers its values, and a boolean slot is `--name` or `--no-name`.

- The command line and the API answer with the same JSON: `{"items", "count", "validation_errors"}` for a listing and `{"item"}` for one record.

- The API publishes its OpenAPI 3.1 contract at `/openapi.json`, with pages at `/docs`, `/redoc` and `/scalar`.

After `just install`, `uv run pets animal` runs the command by its own name.

## 5. Choose what is exposed

By default the exposed classes are the ones the `tree_root` class lists, or every concrete class if there is none. `just exposure` prints them. Copy the list into `exposure.yaml` to choose classes, paths and labels.

`exposure.yaml` also binds your own operations to paths. Each is a function in `src/pets_linkmo/hand.py`, which starts with `summary`, a count of each class's records.

In `exposure.yaml` you can also add parameters that a Python data source understands. An added parameter asks a question of its own. So a request that gives an identifier and an added parameter is answered with a listing, unless the parameter says `x-linkmo-filter: true`. When a parameter of your own operation is marked `x-linkmo-argument: true`, the command line takes it as the command's argument.

`tests/expected_counts.yaml`, the count table, lists questions and how many records each returns. Fill it in as your data becomes stable.

## 6. Store new records

Answer `writable` with `true`, with `-d writable=true` at the copy or at an [update](#8-keep-it-current). Each exposed class with an identifier then stores records:

```bash
just cli add animal --id fido --name Fido --species dog --friends rex
just cli add animal --from-file fido.yaml
curl -X POST localhost:8000/animal -H "X-API-Key: $PETS_LINKMO_API_KEY" --json '{"id": "fido", "species": "dog"}'
```

- The datamodel checks the record as it checks one read from a file. A record is refused when its identifier is taken, or when a reference names no record of an exposed class.

- The record is written to the data folder as a new file, `<Class>-<identifier>.yaml`, so git keeps the history. A Python data source stores it through its own `create(class_name, record)`. The answer is `{"item", "stored"}`.

- A POST needs the key in `PETS_LINKMO_API_KEY`, sent as `X-API-Key`. With no key set, every POST is refused unless `PETS_LINKMO_ALLOW_UNAUTHENTICATED_WRITES=1`, which is for a trusted network. The command line writes the file itself and needs no key.

- A running server shows a record it stored straight away. It shows a file added another way after a restart.

### A web form

`/forms/<command>.json` is a JSON Schema form for each class that stores records, listed at `/forms/index.json`. Answer `form_page` with `true`, and `http://localhost:8000/forms` draws those forms, lists the records and stores what you enter. The page loads [json-editor](https://github.com/json-editor/json-editor) from the jsDelivr CDN, so it needs the network.

## 7. Browse and publish

- `just browse` serves the records in [Datasette](https://datasette.io) on `http://127.0.0.1:8001`, with full-text search. `just build-browse` only builds the database.

- `just gen-doc` writes the schema's pages to `docs/elements`, each class with an example record from your data.

- `just gen-openapi` writes the API's contract to a file, and `just gen-ui-config` writes the list of exposed classes for a web UI of your own.

- `just validate-sssom` checks each `mappings/*.sssom.tsv` file.

## 8. Keep it current

When the schema changes, run `just gen-datamodel` and `just test`, and commit the datamodel. For a new linkmo release, update from the root, with everything committed:

```bash
copier update -a .copier-answers.linkmo.yml --trust
```

Without `-a`, copier would update the LinkML project instead. The update keeps the files that are yours: `exposure.yaml`, `src/pets_linkmo/hand.py`, `tests/test_hand.py`, `tests/expected_counts.yaml`, `project.justfile` for your own recipes, and the project's `README.md`.

## The questions

Each item names a question, then gives its default or what the answer holds.

- `sidecar_answers_file`: the LinkML project's answers file, found in `.linkml/` or at the root. Give `-d sidecar_answers_file=<path>` for one elsewhere.

- `schema_path`: the schema, from the root, or `pkg:<package>/<path>` inside an installed package.

- `project_slug`: the LinkML project's name, else the schema file's. It names the folder, the package and the command.

- `linkmo_dir`, `python_package`: `<slug>-linkmo` and `<slug>_linkmo`.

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

## What the tests hold

The command line and the API have the same parameters and answers. Every slot is a parameter, the count table holds, the published files are current, and the browse database and examples follow the data. A writable project stores a record through both.

## Not in this version

- typer for the command line and connexion for the API.

- A linkml-store database as a data source.

- Publishing the contract with LinkML's gen-openapi, which has no console script yet. The `gen-openapi` recipe publishes FastAPI's document.

- Path parameters in your own operations, and paging in listings.

- Replacing or deleting a stored record, or storing one with no identifier. Edit the file.

[CONTRIBUTING.md](CONTRIBUTING.md) covers work on the template, and [SECURITY.md](SECURITY.md) how to report a vulnerability.
