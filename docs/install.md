# Install

linkmo installs into a repository that holds a LinkML schema. The [README](https://github.com/noelmcloughlin/linkmo#readme) then shows how to use the project.

## Quick start

From the root of the repository:

```bash
copier copy --trust gh:noelmcloughlin/linkmo .
cd pets-linkmo
just install
just test
```

`pets-linkmo` is the folder copier names after your schema, `<slug>-linkmo`.

## What you need

- [uv](https://docs.astral.sh/uv/getting-started/installation/), which installs the project and its Python. The project needs Python 3.11 or later.
- [copier](https://copier.readthedocs.io) 9.4 or later, and [just](https://just.systems). uv installs both:

  ```bash
  uv tool install copier
  uv tool install rust-just
  ```

- git, which copier uses to fetch the template.

Records are optional. With none yet, every question returns no records.

## 1. Apply the template

```bash
copier copy --trust gh:noelmcloughlin/linkmo .
```

- **Where the schema is.** Copier looks for a linkml-project-copier answers file in `.linkml/`, then at the root, and takes the schema, the slug and the datamodel from it. With a schema file anywhere else, name it: `-d schema_path=model/pets.yaml`.
- **Which release.** Copier takes the latest release. `--vcs-ref v0.4.0` pins one.
- **The questions.** `--defaults` takes every default. The README lists [the questions](https://github.com/noelmcloughlin/linkmo#the-questions).
- **`--trust`** lets copier run its one task, which writes the datamodel when it is missing.

Commit the folder, `.copier-answers.linkmo.yml` and, if copier wrote it, the datamodel.

## 2. Install the project

```bash
cd pets-linkmo
just install
```

`just install` runs `uv sync --inexact --group dev`, which installs the project and its test tools into `pets-linkmo/.venv`. `--inexact` leaves the rest of the environment alone, so the project can be a member of your repository's own uv workspace.

The browse and docs recipes need linkml beside the project. uv installs their dependency groups the first time `just browse` or `just gen-doc` runs.

## When the datamodel is missing

The project imports the Python datamodel that gen-pydantic makes from the schema. When it is missing after the copy, generate it:

```bash
just gen-datamodel
```

The recipe looks for gen-pydantic in these places, in order:

1. the folder `LINKMO_LINKML_BIN` names;
2. the linkml-project-copier project's `.venv`;
3. the project's own `.venv`;
4. the `PATH`.

When none of them runs it, uv runs it from the project's docs dependency group. Commit the datamodel, so the project runs where LinkML is not installed.

Run `just gen-datamodel` again whenever the schema changes.

## A schema or data inside an installed package

Answer `schema_path` or `data_path` with `pkg:<package>/<path>`. Copier then asks `requirements`, the distributions that install those packages, such as `[ai-atlas-nexus]`, and adds them to the project's dependencies.

To run the project on another environment that has the packages already, answer `[]` and set `LINKMO_PYTHON` to that environment's Python:

```bash
export LINKMO_PYTHON=/path/to/env/bin/python
just test
```

## Run from the root

Every recipe runs from the root too:

```bash
just --justfile pets-linkmo/justfile test
```

## Update

With everything committed, from the root:

```bash
copier update -a .copier-answers.linkmo.yml --trust
```

Without `-a`, copier updates the linkml-project-copier project instead. `just update-template` runs the same update from inside the project, keeping every answer. The update leaves the files that are yours alone; [Architecture](architecture.md) lists them.
