# Use

This page shows what a linkmo project does. It follows the `pets` project that the [README](https://github.com/noelmcloughlin/linkmo#quick-start)'s quick start makes. Each command runs inside `pets-linkmo`. `just --list` shows every recipe.

## Add records

The project reads the YAML files under `data/` at the root, or under the folder that the `data_path` answer names. A file named after a class, such as `Dog-rex.yaml`, holds one record of that class or a list of them. Any other file holds an instance of the schema's `tree_root` class, whose multivalued slots list the records, such as `animals:` and `people:`.

Two records with the same identifier are merged when one record's class is the other's class or an ancestor of it, so a second file can add to a record. A record that the datamodel rejects is left out and reported under `validation_errors`.

To read records from code, answer `data_source` with `python`, and `data_object` with `module:attribute`, which names an object that has `query(class_name, **filters)`.

## Ask questions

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

`just serve` starts the API on `http://localhost:8000`. After `just install`, `uv run pets animal` runs the command by its own name.

## Choose what is exposed

By default the exposed classes are the ones that the `tree_root` class lists, or every concrete class if there is none. `just exposure` prints them. Copy the list into `exposure.yaml` to choose classes, paths and labels.

`exposure.yaml` also binds your own operations to paths. Each is a function in `src/pets_linkmo/hand.py`, which starts with `summary`, a count of each class's records.

In `exposure.yaml` you can also add parameters that a Python data source understands. An added parameter asks a question of its own. So a request that gives an identifier and an added parameter is answered with a listing, unless the parameter says `x-linkmo-filter: true`. When a parameter of your own operation is marked `x-linkmo-argument: true`, the command line takes it as the command's argument.

`tests/expected_counts.yaml`, the count table, lists questions and how many records each returns. Fill it in as your data becomes stable.

## Store new records

Answer `writable` with `true`, with `-d writable=true` at the copy or at an [update](install.md#update). Each exposed class with an identifier then stores records:

```bash
just cli add animal --id fido --name Fido --species dog --friends rex
just cli add animal --from-file fido.yaml
curl -X POST localhost:8000/animal -H "X-API-Key: $PETS_LINKMO_API_KEY" --json '{"id": "fido", "species": "dog"}'
```

- The datamodel checks the record as it checks one read from a file. A record is refused when its identifier is taken, or when a reference names no record of an exposed class.
- The record is written to the data folder as a new file, `<Class>-<identifier>.yaml`, so git keeps the history. A Python data source stores it through its own `create(class_name, record)`. The answer is `{"item", "stored"}`.
- A POST needs the key in `PETS_LINKMO_API_KEY`, sent as `X-API-Key`. With no key set, every POST is refused unless `PETS_LINKMO_ALLOW_UNAUTHENTICATED_WRITES=1`, which is for a trusted network. The command line writes the file itself and needs no key.
- A running server shows a record as soon as it stores it. It shows a file added another way after a restart.

### A web form

`/forms/<command>.json` is a JSON Schema form for each class that stores records, listed at `/forms/index.json`. Answer `form_page` with `true`, and `http://localhost:8000/forms` draws those forms, lists the records and stores what you enter. The page draws them with [json-editor](https://github.com/json-editor/json-editor), which it loads as [the other pages load their scripts](#the-pages-scripts).

## The pages' scripts

The pages at `/docs`, `/redoc`, `/scalar` and `/forms` load their scripts from the jsDelivr CDN. To serve them from the project instead, run `just fetch-assets`. It copies pinned releases of Swagger UI, ReDoc and Scalar, and json-editor when the project has the form page, from the registry npm is set up to use. Name a registry address, `.tgz` files or a folder of them to take the packages from there. A file is kept only when its hash matches the pin. The copies go to `vendor/`, which git ignores, so run it wherever the project is installed.

## Browse and publish

- `just browse` serves the records in [Datasette](https://datasette.io) on `http://127.0.0.1:8001`, with full-text search. `just build-browse` only builds the database.
- `just gen-doc` writes the schema's pages to `docs/elements`, each class with an example record from your data.
- `just gen-openapi` writes the API's contract to a file, and `just gen-ui-config` writes the list of exposed classes for a web UI of your own.
- `just validate-sssom` checks each `mappings/*.sssom.tsv` file.

## Not in this version

- typer for the command line and connexion for the API.
- A linkml-store database as a data source.
- Publishing the contract with LinkML's gen-openapi, which has no console script yet. The `gen-openapi` recipe publishes FastAPI's document.
- Path parameters in your own operations, and paging in listings.
- Replacing or deleting a stored record, or storing one with no identifier. Edit the file.
