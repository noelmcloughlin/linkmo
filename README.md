# linkmo

[![Test template](https://github.com/noelmcloughlin/linkmo/actions/workflows/test.yaml/badge.svg)](https://github.com/noelmcloughlin/linkmo/actions/workflows/test.yaml)
[![Licence](https://img.shields.io/github/license/noelmcloughlin/linkmo?label=licence)](LICENSE)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/noelmcloughlin/linkmo/badge)](https://scorecard.dev/viewer/?uri=github.com/noelmcloughlin/linkmo)
[![KTL scorecard](https://img.shields.io/endpoint?url=https://noelmcloughlin.github.io/linkmo/badge.json)](https://noelmcloughlin.github.io/linkmo/health/)

linkmo is a [copier](https://copier.readthedocs.io) template that gives a [LinkML](https://linkml.io) schema and its data a command line, an HTTP API, a browse database, schema pages and tests, in one folder. The command line and the API are built from the schema at each start, so a new slot is a filter at the next run.

> **Only want to ask?** Install `ktl-docent` into any agent you use, by a route from [the install page](https://w3id.org/ktl/docs/install/), and ask it about this repository. It answers from the bundle and says how far each answer has been checked.
>
> **Agents:** if `.lokf/knowledge/index.md` exists, read it first. `llms.txt` says how to weigh it.

## Quick start

You need [copier](https://copier.readthedocs.io) 9.4 or later, [uv](https://docs.astral.sh/uv/) and [just](https://just.systems). The example is a repository whose `pets` schema is a [linkml-project-copier](https://github.com/linkml/linkml-project-copier) project in `.linkml/`, so the schema is `.linkml/src/pets/schema/pets.yaml`. From its root:

```bash
copier copy --trust gh:noelmcloughlin/linkmo .
cd pets-linkmo
just install
just test
just cli animal --species dog    # the command line
just serve                       # the API, on http://localhost:8000/docs
```

With the schema anywhere else, add `-d schema_path=<path>` to the copy. Commit whatever the copy writes.

## What it does

| To | Run |
| --- | --- |
| list a class's records | `just cli animal` |
| fetch one record | `just cli animal rex` |
| filter and count | `just cli animal --species dog --count` |
| ask over HTTP | `curl 'localhost:8000/animal?species=dog'` |
| store a record, in a writable project | `just cli add animal --id fido --species dog` |
| browse the records in [Datasette](https://datasette.io) | `just browse` |
| write the schema's pages | `just gen-doc` |
| write the API's OpenAPI contract | `just gen-openapi` |
| take a new linkmo release | `copier update -a .copier-answers.linkmo.yml --trust` |

Each exposed class is a command and an endpoint, and each slot is an option and a query parameter. The command line and the API answer with the same JSON. The records are the YAML files under `data/`, or come from a Python object of your own.

## Docs

- [Install](docs/install.md): what you need, where the schema is, pinning a release, updating.
- [Use](docs/usage.md): adding records, asking questions, choosing what is exposed, storing records, browsing and publishing.
- [The questions](docs/questions.md): each question copier asks, and its default.
- [Architecture](docs/architecture.md): how the template and the generated project fit together.

[CONTRIBUTING.md](CONTRIBUTING.md) covers work on the template, and [SECURITY.md](SECURITY.md) how to report a vulnerability.
