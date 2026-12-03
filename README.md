# linkmo

[![Test template](https://github.com/noelmcloughlin/linkmo/actions/workflows/test.yaml/badge.svg)](https://github.com/noelmcloughlin/linkmo/actions/workflows/test.yaml)
[![Licence](https://img.shields.io/github/license/noelmcloughlin/linkmo?label=licence)](LICENSE)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/noelmcloughlin/linkmo/badge)](https://scorecard.dev/viewer/?uri=github.com/noelmcloughlin/linkmo)

linkmo is a [copier](https://copier.readthedocs.io) template for a repository that holds a [LinkML](https://linkml.io) schema. It adds one folder to the repository, with a command line, an HTTP API, a browse database, schema pages and tests over the schema and its data. If you ask for it, the project also stores new records, validated against the schema, through a command, the API or a web form.

The command line and the API are built from the schema each time they start, so a slot added to the schema is a filter at the next start.

This page follows one repository from start to finish. Its schema is called `pets` and is kept in `model/pets.yaml`.

## What you need

- A repository with a LinkML schema in it. Any layout works: a single schema file in a folder of your own, or a project that [linkml-project-copier](https://github.com/linkml/linkml-project-copier) made.

- [copier](https://copier.readthedocs.io) 9.4 or later, [uv](https://docs.astral.sh/uv/) and [just](https://just.systems).

Records are optional. A project with no data yet answers every question with no records.

## 1. Apply the template

From the root of your repository, name the schema:

```bash
copier copy --trust -d schema_path=model/pets.yaml gh:noelmcloughlin/linkmo .
```

Copier asks [the other questions](#the-questions) and offers a default for each. Add `--defaults` to take them all. In a repository that linkml-project-copier made, leave `schema_path` out, as [that section](#in-a-linkml-project-copier-repository) describes.

Copier takes the latest release, and `--vcs-ref v0.3.1` pins one. It needs `--trust` for one step, which writes the Python datamodel when it is missing.

The copy writes three things. Commit them:

- `pets-linkmo/`, the project. The schema file's name gives the folder its name.

- `.copier-answers.linkmo.yml`, your answers, which a later update reads.

- `pets-linkmo/src/pets_linkmo/pets_pydantic.py`, the datamodel that gen-pydantic makes from the schema. The copy writes it when it finds gen-pydantic. Otherwise it says so, and the next step writes it.

## 2. Install and run

The project's recipes run with just, inside its folder:

```bash
cd pets-linkmo
just install          # uv sync, once
just gen-datamodel    # only when the copy found no gen-pydantic: uv fetches linkml
just test
just cli --help       # the command line
just serve            # the API, on http://localhost:8000/docs
```

From the root of the repository the same recipes run as `just --justfile pets-linkmo/justfile <recipe>`. `just --list` shows them all.

## 3. Add records

The project reads the YAML files under `data/` at the root of the repository, and a `data_path` answer names another folder. Each file is one of two kinds:

- A file named after a class, a dash and anything, such as `Dog-rex.yaml`, holds one record of that class, or a list of them.

- Any other file holds an instance of the schema's `tree_root` class: the container whose multivalued slots list the records, such as `animals:` and `people:`.

Two records with one identifier are one record when one's class is the other's or above it, so a second file can add to a record. A record the datamodel rejects is left out, and each listing reports it under `validation_errors`.

The records can come from code instead. Answer `data_source` with `python` and `data_object` with `module:attribute`, an object that has `query(class_name, **filters)`.

## 4. Ask questions

```bash
just cli animal                          # every animal
just cli animal rex                      # one record, by its identifier
just cli animal --species dog --count    # a filter, and the number only
just cli animal --mode api               # ask the running server
curl 'localhost:8000/animal?species=dog'
```

- Each exposed class is one command and one endpoint. Each slot is one option and one query parameter, named as a record holds the slot: by its alias when it has one. An enum slot offers its values, and a boolean slot is `--name` or `--no-name`.

- Both answer with the same JSON: `{"items", "count", "validation_errors"}` for a listing and `{"item"}` for one record. On a terminal the command line indents it.

- The API publishes its OpenAPI 3.1 contract at `/openapi.json`, with pages to read it at `/docs`, `/redoc` and `/scalar`.

After `just install`, `uv run pets animal` runs the command by its own name.

## 5. Choose what is exposed

Until you say otherwise, the exposed classes are the ones the `tree_root` class lists, or every concrete class when the schema has no such class. `just exposure` prints them in the format of `exposure.yaml`. Copy the list into that file to choose the classes, their paths and their labels.

`exposure.yaml` also binds your own operations to paths. Each is a function in `src/pets_linkmo/hand.py`, and the project starts with one, `summary`, which counts the records of each class.

`tests/expected_counts.yaml` lists questions and the number of records each must return. Fill it in as your data settles, and `just test` holds the data to it.

## 6. Store new records

Answer `writable` with `true`: at the first copy with `-d writable=true`, or later by adding that to the `copier update` of [step 8](#8-keep-it-current). Each exposed class that has an identifier then stores new records through a command and a POST:

```bash
just cli add animal --id fido --name Fido --species dog --friends rex
just cli add animal --from-file fido.yaml
curl -X POST localhost:8000/animal -H "X-API-Key: $PETS_LINKMO_API_KEY" --json '{"id": "fido", "species": "dog"}'
```

- The datamodel validates the record as it validates one read from a file. A missing required slot, a value outside an enum, a broken pattern and an unknown key are refused. A record whose designator names a class below the command's is stored as that class.

- A record is refused when a record of its class has its identifier already. A reference is refused when it names no record the data holds, if the class it refers to is exposed.

- The record goes to the data folder as `<Class>-<identifier>.yaml`, a new file every time, so git keeps the history. A Python data source stores it through its own `create(class_name, record)`.

- The answer is `{"item", "stored"}`: the record as the datamodel read it, and where it went.

- A POST needs the key in `<PREFIX>_API_KEY`, given in the `X-API-Key` header. The prefix is the package's name in capitals, here `PETS_LINKMO`. While no key is set every POST is refused, unless `<PREFIX>_ALLOW_UNAUTHENTICATED_WRITES=1`, which is for a trusted network. The command line writes the file itself and needs no key. With `--mode api` it sends the key.

- A running server shows a record it stored at once. A file another process wrote shows after a restart.

### A web form

`/forms/index.json` lists the classes that store records, and `/forms/<command>.json` is a form for one of them. It is plain JSON Schema that any form library can draw, with the slots in the order a person fills them in. Each reference offers the identifiers the data holds.

Answer `form_page` with `true`, and `http://localhost:8000/forms` is a page that draws those forms, lists each class's records and stores what you enter. It is one HTML file with no build step. It loads [json-editor](https://github.com/json-editor/json-editor) from the jsDelivr CDN, so the page needs the network.

## 7. Browse and publish

- `just browse` builds a SQLite database of the records with LinkML's gen-sqltables and serves it with [Datasette](https://datasette.io) on `http://127.0.0.1:8001`, with full-text search. `just build-browse` builds it without serving.

- `just gen-doc` writes the schema's pages to `docs/elements` with LinkML's gen-doc. Each class page shows an example record from your data.

- `just gen-openapi` writes the API's contract to a file, and `just gen-ui-config` writes the list of exposed classes that a web UI of your own can read.

- `just validate-sssom` checks each `mappings/*.sssom.tsv` file with sssom-py.

## 8. Keep it current

When the schema changes, run `just gen-datamodel` and `just test`, and commit the datamodel. The new slots are filters at the next start.

When linkmo has a new release, update from the root of the repository, with everything committed:

```bash
copier update -a .copier-answers.linkmo.yml --trust
```

The update leaves the files that are yours as they are:

- `exposure.yaml`. Beside the classes and your operations, it can add parameters that a Python data source understands. An added parameter asks a question of its own, so with the identifier the answer is a listing, unless its definition says `x-linkmo-filter: true`. A parameter of your own operation marked `x-linkmo-argument: true` is its command's argument.

- `src/<package>/hand.py` and `tests/test_hand.py`, your operations and their tests.

- `tests/expected_counts.yaml`, `project.justfile` for recipes of your own, and the project's `README.md`.

## In a linkml-project-copier repository

linkml-project-copier is the LinkML community's project template. It keeps the schema in `src/<name>/schema/<name>.yaml` and records its answers in `.copier-answers.yml`. In such a repository, run the copy with no `schema_path`:

```bash
copier copy --trust gh:noelmcloughlin/linkmo .
```

- linkmo finds the answers file at the root of the repository, or in `.linkml/` for a repository that keeps its LinkML project in that folder. It takes the project's name, its schema and its datamodel from there. `-d sidecar_answers_file=<path>` names an answers file anywhere else.

- The project imports the LinkML project's own datamodel, `src/<name>/datamodel/<name>_pydantic.py`. When it is missing, the copy writes it and the dataclasses module beside it, as that project's own `just gen-python` does, and writes nothing else there.

- Each template is updated on its own and runs only its own migrations. `copier update` with `-a .copier-answers.linkmo.yml` updates linkmo. Without `-a`, copier reads `.copier-answers.yml` at the root, which is the LinkML project's.

## The questions

- `sidecar_answers_file`: the answers file of a linkml-project-copier project, when the repository has one. The default finds it in `.linkml/` or at the root.

- `schema_path`: the schema, as a path from the root of the repository. A schema inside an installed package is written `pkg:<package>/<path>`.

- `project_slug`: the LinkML project's name, else the schema file's name. It names the folder, the package and the command.

- `linkmo_dir`: `<slug>-linkmo`, the project's folder.

- `python_package`: `<slug>_linkmo`.

- `datamodel_module`: `<package>.<slug>_pydantic`, inside the project. In a linkml-project-copier repository it is that project's `<slug>.datamodel.<slug>_pydantic`. Any installed module can be named instead.

- `root_class`: empty, which means the class the schema marks `tree_root`.

- `exposure_file`: `exposure.yaml`.

- `data_source`: `yaml`, a folder of YAML files read through the datamodel, or `python`, an object with `query(class_name, **filters)`.

- `data_path` for `yaml`: `data`, from the root of the repository, or `pkg:<package>/<path>`.

- `data_object` for `python`: `module:attribute`. A class or function found there is called once. The root of the repository is on the path last, so the object may live in your own code.

- `writable`: `false`. Answer `true` to [store new records](#6-store-new-records). It is not asked for a `pkg:` data folder, which the project cannot write to.

- `form_page` for a writable project: `false`. Answer `true` to serve the [web form](#a-web-form).

- `requirements` when a path starts with `pkg:`: the package's name with dashes, such as `[ai-atlas-nexus]`. The list joins the project's dependencies. Answer `[]` to run the project on an environment that has the package already, with `LINKMO_PYTHON` set to its Python.

- `cli_framework`: `click`, the only choice in this version.

- `api`: `fastapi`, the only choice in this version.

- `command_name`: the slug with dashes.

- `env_prefix`: the package's name in capitals, which starts each setting's environment variable, as in `PETS_LINKMO_DATA`. Choose another when the repository already has variables that start with it.

- `openapi_file` and `entities_file`: `<slug>-linkmo/docs/openapi.json` and `<slug>-linkmo/ui/entities.json`, from the root of the repository, where `gen-openapi` and `gen-ui-config` write and the tests look.

## What the tests hold

The command line and the API have the same parameters and give the same answers. Every slot is a parameter. The count table holds. The published files are current. The browse database and the examples follow the data. A writable project stores a record through both the command line and the API.

## Not in this version

- typer for the command line and connexion for the API. Each question keeps one choice until another exists.

- A linkml-store database as a data source.

- Publishing the contract with LinkML's gen-openapi, which has no console script yet. Until it has one, the `gen-openapi` recipe publishes FastAPI's document.

- Path parameters in hand-written operations, and paging in listings.

- Replacing or deleting a stored record, and storing a record of a class with no identifier. Edit the file.

[CONTRIBUTING.md](CONTRIBUTING.md) covers work on the template itself, and [SECURITY.md](SECURITY.md) how to report a vulnerability.
