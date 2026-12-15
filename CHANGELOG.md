# Changelog

All notable changes to this template are documented here. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

A version is a git tag, which copier records in each host's `.copier-answers.linkmo.yml`. The template stays below 1.0.0 until its questions settle, so a breaking change bumps the minor version.

## [Unreleased]

### Changed

- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.73.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.72.0...v0.73.0), which brings the new website style.**
- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.75.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.73.0...v0.75.0).** The release changed `.github/workflows/knowledge-registrar.yaml`, `.github/workflows/knowledge-librarian.yaml`, `.github/workflows/knowledge-release.yaml`, `.github/workflows/knowledge-sync.yaml`, `.lokf/scripts/knowledge-conventions.sh`, `.lokf/scripts/knowledge-conventions.py`, `.lokf/scripts/knowledge-preflight.sh`, `.lokf/scripts/knowledge-apply.py`, `.lokf/scripts/knowledge-report.sh`, `.lokf/scripts/knowledge-sync.sh`, `.lokf/justfile`, `website/assets/css/site.css`, `website/assets/js/site.js`, `website/content/browse/_content.gotmpl`, `website/hugo.toml`, `website/layouts/_partials/icon.html`, `website/layouts/_partials/nav-key.html`, `website/layouts/_partials/pager.html`, `website/layouts/_partials/sidebar.html`, `website/layouts/_partials/vendor.html`, `website/layouts/baseof.html`, `website/layouts/browse/section.html`, `website/layouts/home.html`, `website/layouts/home.llms.txt`, `website/scripts/prepare.sh`, `website/scripts/vendor.sh`, `.github/workflows/knowledge-website.yaml`, `website/assets/js/browse-worker.js`, `website/assets/js/browse.js`, `website/layouts/_partials/browse-classes.html`, `website/layouts/_partials/browse-named.html`, `website/layouts/_partials/quick-start.html`, `website/layouts/browse/page.html` and `website/scripts/data-db.py` here. The sync also wrote the template over a local edit of `website/pyproject.toml` and `website/uv.lock`.
- **The sidecar copies and the skills pin are at Knowledge Trust Ladder [v0.76.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/compare/v0.75.0...v0.76.0).** The release changed `.lokf/scripts/knowledge-preflight.sh`, `.lokf/scripts/knowledge-sync.sh`, `website/.gitignore`, `website/hugo.toml`, `website/layouts/_markup/render-codeblock-mermaid.html`, `website/layouts/_partials/vendor.html`, `website/scripts/build.sh`, `website/scripts/prepare.sh`, `website/scripts/vendor.sh` and `.github/workflows/knowledge-website.yaml` here.

### Fixed

- **The release checks treat `perf:` commits, reverts and every breaking-change note that semantic-release reads as releasing.**

## [0.5.0] - 2026-12-04

### Added

- **`just fetch-assets` copies the scripts of `/docs`, `/redoc`, `/scalar` and `/forms` from an npm registry or package files, and the server then serves them in place of the jsDelivr CDN.**
- **A knowledge bundle in `.lokf/knowledge/` describes the template in 27 draft concepts, with the [Knowledge Trust Ladder (KTL) v0.72.0](https://github.com/noelmcloughlin/knowledge-trust-ladder/releases/tag/v0.72.0) workflows that check, refresh, release and sync it.**
- **A website for the bundle, built with Hugo from `website/`, is published to GitHub Pages by `knowledge-website.yaml`.**
- **The README shows the KTL scorecard badge.**
- **`docs/install.md` and `docs/architecture.md` say how to install linkmo and how the template and the generated project fit together.**
- **`lint-and-docs.yaml` runs ShellCheck, actionlint, markdownlint and codespell, and holds CONTRIBUTING.md to 1000 words and SECURITY.md to 900.**
- **The release job dispatches `knowledge-release.yaml`, which attaches the bundle to each release as a zip.**
- **AI_COVENANT.md, CODE_OF_CONDUCT.md, and templates for issues and pull requests set how people and agents contribute.**

### Changed

- **The README is a quick start and a table of what the project does, and `docs/usage.md` and `docs/questions.md` hold the walk-through and the questions.**
- **SECURITY.md lists every workflow, links the shared threat model, and states the repository settings now in force.**

## [0.4.0] - 2026-12-03

### Added

- **A LinkML project at the repository's root is found.** `sidecar_answers_file` defaults to `.copier-answers.yml` when linkml-project-copier wrote one there and no `.linkml/` project exists.
- **A host without a sidecar gets a datamodel of its own.** Naming the schema with `-d schema_path=...` is enough: the schema file's name gives the slug, and the copy step and `just gen-datamodel` write `<package>.<slug>_pydantic` inside the project.
- **`just gen-datamodel` gets gen-pydantic through uv** when no environment has it.
- **The `writable` question.** A writable project stores new records: `add <class>` on the command line and `POST /<class>` in the API validate one record with the datamodel and write it to the data directory as `<Class>-<identifier>.yaml`. A POST needs the key in `<PREFIX>_API_KEY`.
- **A form for each class that stores records.** `/forms/<command>.json` is plain JSON Schema built from the schema: the slots in the order a person fills them in, with each reference offering the identifiers the data holds.
- **The `form_page` question.** `/forms` is a one-file page, with no build step, that draws those forms with json-editor and stores what is entered.

### Changed

- **A data directory that does not exist holds no records**, and a warning says so. It was an error.
- **The `schema_path` question comes before `project_slug`**, and `python_package` before `datamodel_module`, whose defaults now read them.

### Fixed

- **A slot with an alias, or a space in its name, is a parameter under the key a record holds it by.** Its filter matched no record before, and the browse database left its values out.

## [0.3.1] - 2026-12-01

### Fixed

- **Each GitHub release carries its changelog section as its body**: semantic-release asks for the notes again after the changelog commit, and `changelog-release.mjs notes` now answers with the promoted section instead of the empty Unreleased one.

### Added

- **`scorecard.yml` publishes this repository's OpenSSF Scorecard, and the README shows its badges.**
- **`codeql.yml` scans the Python, the JavaScript and the workflows with CodeQL.**

### Changed

- **The release job installs semantic-release with `npm ci` from `.github/release/package-lock.json`**, which pins every package it pulls in by hash.
- **The release tools are in `.release/`**, outside `.github/`, where Dependabot's pull requests for them were refused.

## [0.3.0] - 2026-10-27

### Added

- **The `env_prefix` question.** A host whose own variables start with the package's name in capitals chooses another prefix for the project's settings.
- **The `openapi_file` and `entities_file` questions.** `gen-openapi`, `gen-ui-config` and the published-file tests use these paths, so a host can publish outside the project folder.
- **`x-linkmo-filter: true` on an added parameter.** Such a parameter only chooses records, so with the identifier the answer stays one record.
- **`x-linkmo-argument: true` on a hand operation's query parameter.** The command line takes it as the command's argument rather than an option.
- **`build-browse --param name=value`.** The data source is asked with that parameter, and `--data-dir` writes the database to another folder. `browse` takes the folder to serve.

### Changed

- **JSON is indented on a terminal**, and stays one line in a pipe.

### Fixed

- **The host root is on the path, last.** A Python data source and `hand.py` can import the host's own modules.
- **Local mode reports a hand operation's `HTTPException`** as the API does, in place of a traceback.
- **The README names a sidecar only when one was found.**
- **`just install` keeps what else the environment holds**, so it no longer uninstalls a workspace host's packages.

## [0.2.0] - 2026-10-27

### Added

- **A `pkg:` path's package is a dependency.** The `requirements` question, asked when the schema or data path starts with `pkg:`, guesses the distribution from the package's name and adds it to the generated dependencies. Answer `[]` to use an environment that has it through `LINKMO_PYTHON`, whose recipes now put `src/` on the path.

### Fixed

- **Default labels keep acronyms and leave mass nouns alone.** A word that the class's title, aliases or description writes only in capitals keeps them, so `AiTask` is "AI Tasks", and `Documentation` takes no plural.

## [0.1.3] - 2026-10-27

### Added

- **A link check.** `links.yaml` runs lychee over the Markdown on each pull request, each push to main and weekly, handling github.com as knowledge-trust-ladder does.

### Security

- **The test lock pins certifi 2026.10.23.** Older bundles trust an emSign root whose intermediate keys were compromised ([GHSA-6q48-6c7w-9gw2](https://github.com/advisories/GHSA-6q48-6c7w-9gw2)); a generated project resolves its own certifi.

## [0.1.2] - 2026-10-14

### Fixed

- **A hyphenated slug renders.** The datamodel module default writes the hyphen as an underscore, so `copier copy --defaults` no longer fails its own validator.
- **The project folder must end in a letter or digit.** Its name is the generated distribution's name, and a trailing `.`, `_` or `-` is not a valid package name, so `uv sync` refused it.

## [0.1.1] - 2026-10-14

### Changed

- **The template is named linkmo.** The repository moved from `noelmcloughlin/linkmo-project-copier` to `noelmcloughlin/linkmo`; GitHub redirects the old address, so a host's recorded `_src_path` keeps working. The README, the security policy and the test project's name follow.

### Fixed

- **Records of unrelated classes may share an identifier.** The YAML source merged every record with one identifier into one, so a Shelter and a Person both called `galway` became one rejected Person and the Shelter was lost. Two records now merge only when one's class is the other's or an ancestor of it.
- **A data file may hold a list of root instances.** Each item's collections are read, where before each item became an empty root record and its records were lost.
- **A designator naming a class the schema lacks is reported on the listing.** The error was keyed under the unknown name, so no listing showed it.

## [0.1.0] - 2026-10-11

### Added

- **The linkmo copier template.** It turns a LinkML schema and records from a YAML directory or a Python object into a click command line, a FastAPI API with an OpenAPI 3.1 contract, a Datasette browse build, gen-doc pages with examples, and tests. The tests check that the command line and the API give one answer. The template reads its defaults from the `.linkml/` sidecar's answers and writes nothing under `.linkml/`.
