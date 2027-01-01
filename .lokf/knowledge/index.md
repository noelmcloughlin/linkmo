---
lokf_version: "0.2"
okf_version: "0.2"
base_iri: https://noelmcloughlin.github.io/linkmo/knowledge/
context: https://w3id.org/lokf/context.jsonld
title: "linkmo Knowledge Bundle"
description: "A copier template that turns a LinkML schema and its data into a command line, an HTTP API and tests"
license: https://creativecommons.org/licenses/by/4.0/
publisher:
  type: Person
  id: https://noelmcloughlin.github.io/linkmo/knowledge/person/noel-mcloughlin
  name: "Noel McLoughlin"
---

# linkmo Knowledge Bundle

A [LOKF](https://lokf.nolan-nichols.com) knowledge base for linkmo. Every Markdown file under `knowledge/` is one concept; together they form a queryable knowledge graph, derived from this repository's code and docs.

# Services

* [linkmo copier template](services/copier-template.md) - The copier template itself, copier.yaml and the template/ folder: applied at the root of a repository with copier copy, it asks its questions, records the answers in .copier-answers.linkmo.yml, and writes a <slug>-linkmo project with a command line, an HTTP API, a browse database and tests over a LinkML schema.
* [Generated command line](services/command-line.md) - The click command line a linkmo project generates from the schema and the exposure file: one command per exposed class with one option per slot, one command per hand-written operation, an add command in a writable project, and a local or an API mode.
* [Generated HTTP API](services/http-api.md) - The FastAPI application a linkmo project generates: a GET listing per exposed class with one query parameter per slot, hand-written operations, a key-protected POST per class in a writable project, the OpenAPI 3.1 contract at /openapi.json, and the /health and /ready probes.
* [Browse database](services/browse-database.md) - The SQLite database and Datasette metadata a linkmo project builds from the schema and its records with `just build-browse`, served by `just browse` on `http://127.0.0.1:8001` with table pages, foreign-key links and full-text search.
* [Record forms and form page](services/record-forms.md) - The JSON Schema form a writable linkmo project serves for each class that stores records, at /forms/<command>.json, and the optional /forms page that draws them with json-editor, loaded from the project's vendor copy or the jsDelivr CDN, when the form_page answer is true.
* [Test template workflow](services/test-workflow.md) - The test.yaml GitHub workflow: on each pull request, each push to main and weekly, it renders the template beside a linkml-project-copier project at v0.5.0 and at main, then runs the generated project's tests with Python 3.11.
* [Semantic release workflow](services/release-workflow.md) - The semantic-release.yml GitHub workflow: it checks each pull request whose commits would release, and on a push to main that would release, in the release Environment, it dates the changelog's Unreleased section, tags vX.Y.Z and publishes the GitHub Release.
* [Check links workflow](services/link-check-workflow.md) - The links.yaml GitHub workflow: lychee checks every link in the repository's Markdown on each pull request, each push to main and weekly, failing only when a link is still broken on a second pass a minute later, as lychee.toml configures. A 503 that only raw.githubusercontent.com still answers on that second pass warns instead of failing, and GitHub issue and pull request links are checked separately through GitHub's API.
* [CodeQL workflow](services/codeql-workflow.md) - The codeql.yml GitHub workflow: it scans the repository's Python, JavaScript and workflows with GitHub's CodeQL on each pull request, each push to main and weekly, and adds each finding to the code scanning alerts.
* [Scorecard workflow](services/scorecard-workflow.md) - The scorecard.yml GitHub workflow: it runs the OpenSSF Scorecard on the default branch on each push to main and weekly, publishes the result that the README's badge shows, and turns each finding into a code scanning alert.
* [Lint and docs workflow](services/lint-and-docs-workflow.md) - The lint-and-docs.yaml GitHub workflow: ShellCheck, actionlint, markdownlint and codespell run on each pull request and each push to main, and a word count holds CONTRIBUTING.md to 1000 words and SECURITY.md to 900.
* [Page script assets](services/page-assets.md) - The pinned copies of Swagger UI, ReDoc, Scalar and json-editor that `just fetch-assets` writes to vendor/ from npm's registry or package files, kept only when each file's hash matches the pin; the API then serves /docs, /redoc, /scalar and the form page from /assets/<name> instead of the jsDelivr CDN.

# Datasets

* [Pets fixture](datasets/pets-fixture.md) - The pets schema, records, SSSOM mappings, Python data source and count table under tests/fixtures/pets, which the template's tests render a project from and run it on.

# References

* [The template's questions](references/copier-questions.md) - Each question the linkmo template asks and its default: the schema path, the project slug and folder, the datamodel module, the root class, the exposure file, the data source, writable and form_page, requirements for pkg: paths, the framework choices, the command name, the environment prefix and the published files.
* [linkml-project-copier](references/linkml-project-copier.md) - The LinkML community's copier template for a schema project, whose answers file linkmo reads for its defaults, in .linkml/ or at the repository's root; linkmo's CI tests against its v0.5.0 release and its main branch.

# Playbooks

* [Getting started with linkmo](playbooks/getting-started.md) - The walk-through from start to a first answer: what you need (copier 9.4 or later, uv, just), applying the template with copier copy, installing and running the project, adding YAML records under data/, asking questions through the command line and the API, and choosing the exposed classes.
* [Storing new records](playbooks/storing-records.md) - How to make a linkmo project writable with the writable answer, add a record with just cli add or a POST that carries the X-API-Key header, where the record is stored, and what is refused.
* [Browsing and publishing](playbooks/browsing-and-publishing.md) - The recipes that publish what a linkmo project knows: just browse and build-browse for Datasette, just gen-doc for the schema's pages with example records, gen-openapi for the API's contract, gen-ui-config for a web UI's entity list, and validate-sssom for mapping files.
* [Keeping a project current](playbooks/keeping-a-project-current.md) - How to keep a linkmo project in step: regenerate the datamodel when the schema changes, update to a new linkmo release with copier update -a .copier-answers.linkmo.yml, and which files the update leaves alone.
* [Contributing to the template](playbooks/contributing.md) - The checklist for work on the linkmo template: run the tests with LINKMO_TEST_PYTHON, keep _skip_if_exists and the architecture page's list of owned files in agreement, read the schema through exposure.py and schema.py, commit uv.lock with pyproject.toml, pin actions and the pages' scripts, and write one signed-off conventional commit per change.
* [Releasing the template](playbooks/releasing.md) - How a linkmo release is cut: which commit types release, why a pull request title needs its type, what the release workflow does on a merge to main, the release Environment's reviewers, and the rule that keeps the template below 1.0.0.
* [Knowledge sources](playbooks/knowledge-sources.md) - Map of the repository locations this bundle was derived from, the classes each yields, the files left out on purpose, and how to re-check each on a future refresh.

# Policies

* [Security policy](policies/security-policy.md) - linkmo's security policy: report a vulnerability through GitHub's private vulnerability reporting, only the latest release receives fixes, what runs when the template is applied, what a generated project exposes, what holds each workflow, and the repository settings that guard `main`, the release tags and the release.
* [AI covenant](policies/ai-covenant.md) - linkmo's rules for AI use: you are the author of what you submit, a template change is run as well as rendered, an AI tool never posts in issues or discussions, the scheduled librarian's changes arrive as pull requests a maintainer approves, and when to disclose AI assistance.

# Glossary

* [Exposure file](glossary/exposure-file.md) - The YAML file in a linkmo project, exposure.yaml by default, that names which schema classes the command line and the API expose, under which paths, which parameters they add, and which hand-written operations exist beside them.
* [Hand-written operation](glossary/hand-written-operation.md) - A function in a linkmo project's hand.py that the exposure file's overlay binds to a path, which the API serves and the command line offers as a command; the template creates hand.py once, starting with summary.
* [Count table](glossary/count-table.md) - tests/expected_counts.yaml in a linkmo project: the questions the project's data must answer and how many records each returns, checked through both the command line and the API by the project's own tests.
* [Data source](glossary/data-source.md) - Where a linkmo project's records come from, as the data_source answer chooses: a directory of YAML instance files read through the datamodel, or a Python object with query(class_name, **filters); how files map to classes and how records that share an identifier merge.
