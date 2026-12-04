# Architecture

linkmo has two layers: the copier template in this repository, and the project that it writes into yours. The project builds its command line and its HTTP API from the LinkML schema each time it starts, so no code names a class or a slot of your schema.

## The template

[copier.yaml](https://github.com/noelmcloughlin/linkmo/blob/main/copier.yaml) asks the questions and renders the `template/` folder into one folder at the root of your repository, `<slug>-linkmo/` by default.

- **Answers.** Copier records them in `.copier-answers.linkmo.yml`, a file of its own, so the template is updated separately from a linkml-project-copier project in the same repository. When that project's answers file exists, its slug, schema and datamodel are the defaults of the questions.
- **Files you own.** Copier creates these once and never replaces them: the project's `README.md`, the exposure file, `project.justfile`, `src/<package>/hand.py`, `tests/expected_counts.yaml` and `tests/test_hand.py`. Every other file belongs to the template, and `copier update` rewrites it.
- **The one task.** On the first copy only, `scripts/gen_datamodel.py --if-missing` writes the datamodel when it is missing. It installs nothing.
- **Settings.** `src/<package>/settings.py` holds your answers: where the schema, the exposure file and the data are. An environment variable named beside each value replaces it for one run.

## The generated project

```mermaid
flowchart LR
  schema[LinkML schema] --> sv[schema.py]
  exposurefile[exposure file] --> ex[exposure.py]
  sv --> ex
  ex --> cli[cli.py<br/>command line]
  ex --> api[api_kernel.py<br/>HTTP API]
  cli --> h[handlers.py]
  api --> h
  h --> src[sources.py]
  dm[datamodel.py<br/>gen-pydantic models] --> src
  data[(YAML files or<br/>a Python object)] --> src
  hand[hand.py] --> cli
  hand --> api
```

### The schema and the exposure file

- **`schema.py`** opens one `SchemaView` over the schema. Everything the project knows about a class comes from it: its slots, its identifier, its subclasses and the root class.
- **`exposure.py`** joins the exposure file to the schema. The file names the exposed classes, their paths and labels, and the operations written by hand. The schema gives each class its slots, and each slot becomes one parameter. With no classes named, the exposed classes are those that a collection slot of the root class holds, or every concrete class when there is no root. So the command line and the API never read YAML or open `SchemaView` themselves.

The exposure file follows the configuration proposed for LinkML's gen-openapi in [linkml/linkml#3871](https://github.com/linkml/linkml/issues/3871): `expose.classes`, `exclude.classes`, and an `overlay` merged into the OpenAPI document.

### The command line and the API give one answer

- **`cli.py`** makes one click command per exposed class, with one option per slot, and one command per hand-written operation. In local mode, the default, it calls the handlers in its own process. In API mode it sends the same question to a running server.
- **`api_kernel.py`** registers one GET per exposed class, whose query parameters are the slots, and binds each hand-written operation to its function in `hand.py`. In a writable project, each class with an identifier also has a POST.
- **`handlers.py`** answers every class listing for both the command line and the API, so the two give the same answer by construction. A listing is `{"items", "count", "validation_errors"}`, and a request for one identifier is `{"item"}`. `create_record` stores a new record.
- **`server.py`** is the FastAPI application: the registered endpoints, CORS, caching, and the `/health`, `/ready` and `/version` probes. It reads the records once at startup.
- **`output.py`** prints the command line's answers as JSON on stdout and its errors as text on stderr.

FastAPI's `/openapi.json` is the API's contract, with one `Envelope_<Class>` component per listing that wraps the datamodel's model of the class.

### Records

- **`sources.py`** answers `query(class_name, **filters)`. `YamlDirectory` reads every `.yaml`, `.yml` and `.json` file under the data folder once, merges records that share an identifier, and builds each with the model of its own class. A record that no model accepts is left out, and its error is reported under `validation_errors`. `ObjectSource` passes the question to your own object unchanged.
- **`datamodel.py`** imports the module gen-pydantic made from the schema and finds its models by class name.
- **Storing.** A source may store a record through `create(class_name, record)`. `YamlDirectory` writes `<Class>-<identifier>.yaml`, the name it reads back as a record of that class, and refuses an identifier that is taken.

### Other parts

- **`hand.py`** holds your own operations. The exposure file's overlay binds a path to a function with `operationId: hand.<function>`, and both the command line and the API offer it. It starts with `summary`, a count of each class's records.
- **`forms.py`** builds a JSON Schema form for each class that stores records, from the schema. With the `form_page` answer, `forms.html` draws them at `/forms`.
- **`web_assets.py`** pins the scripts of `/docs`, `/redoc`, `/scalar` and `/forms` by version and hash. `just fetch-assets` runs it to copy them into `vendor/`, and the pages then load them from the server rather than the CDN.
- **`browse.py`** builds a SQLite database and its Datasette metadata from the schema and the records. Its tables come from LinkML's `SQLTableGenerator`, one per class, with a foreign key for each reference.
- **`examples.py`** writes one example record per concrete class, for gen-doc's class pages.

## Tests

The generated project's tests check the parts against each other and against your data:

- the command line and the API have the same parameters and answers;
- every slot is a parameter;
- `tests/expected_counts.yaml`, the count table, holds;
- the published contract and entity list are current, once `just gen-openapi` and `just gen-ui-config` have written them;
- the browse database and the examples follow the data;
- a writable project stores a record through both the command line and the API.

This repository's own tests render the template beside a linkml-project-copier project and run the generated project over the `pets` fixture in `tests/fixtures/pets/`. [CONTRIBUTING.md](https://github.com/noelmcloughlin/linkmo/blob/main/CONTRIBUTING.md) says how to run them.
