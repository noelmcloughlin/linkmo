# Change Log

## 2027-01-01

* **Changed**: Check links workflow now says it checks a broken link twice before failing, warns instead of failing when only raw.githubusercontent.com still answers 503, and skips the shields.io and scorecard.dev badges too; `links.yaml` and `lychee.toml` gained all three since the concept was last derived.

## 2026-12-15

* **Changed**: Releasing the template; `perf:` commits and reverts release too. The release job starts only when a commit would release.
* **Changed**: Semantic release workflow, which gains the `due` job that starts the release job only when a commit would release.

## 2026-12-14

* **Added**: Page script assets, derived from `web_assets.py`, which `just fetch-assets` uses to vendor the API pages' and the form page's scripts instead of loading them from the jsDelivr CDN.
* **Changed**: Contributing's checklist bullet on pinning a script now names `web_assets.py`, which pins every page script, in place of json-editor alone in `server.py`.
* **Changed**: Knowledge sources now lists the page assets Service among what `copier.yaml` and `template/` yield.
* **Changed**: Generated HTTP API now says its reference pages load their scripts from the project's vendored copy or the jsDelivr CDN, and joins the page script assets concept.
* **Changed**: Record forms now says json-editor loads from the project's vendor copy or the jsDelivr CDN, now that `just fetch-assets` can vendor it, and joins the page script assets concept.

## 2026-12-04

* **Added**: Lint and docs workflow, derived from `.github/workflows/lint-and-docs.yaml`.
* **Added**: AI covenant, derived from `AI_COVENANT.md`.
* **Changed**: Security policy and Contributing to the template are joined to the workflows and the covenant that `SECURITY.md` and `CONTRIBUTING.md` name.
* **Changed**: Knowledge sources maps the AI covenant, the templates and the lint workflow, and leaves out the code of conduct, `.editorconfig` and the website's code.
* **Changed**: Concepts derived from the README's walk-through and questions now cite `docs/usage.md`, `docs/questions.md`, `docs/install.md` and `docs/architecture.md`, which hold that text. No claim changed.
* **Changed**: Contributing to the template names the architecture page's list of owned files, which `CONTRIBUTING.md` now names in place of the README's.
* **Changed**: Releasing the template, now saying the release job waits for a maintainer's approval and dispatches the bundle zip, as `CONTRIBUTING.md` does.
* **Changed**: Security policy, now recording the release reviewer, the rulesets and the security settings in force, as `SECURITY.md` does.
* **Changed**: Browse database, its description now sets the recipes and the address as code, so Markdown lint reads no bare URL in the index.

## 2026-12-03

* **Changed**: Exposure file, reworded to name the command line and the API in place of "kernels".
* **Changed**: Pets fixture no longer claims the README's worked example follows it, which no source says.
* **Changed**: linkml-project-copier now cites SECURITY.md, which says where its vulnerabilities are reported.
* **Added**: linkmo copier template, derived from `copier.yaml`.
* **Added**: Generated command line, derived from `template/{{ linkmo_dir }}/src/{{ python_package }}/cli.py`.
* **Added**: Generated HTTP API, derived from `template/{{ linkmo_dir }}/src/{{ python_package }}/api_kernel.py`.
* **Added**: Browse database, derived from `template/{{ linkmo_dir }}/src/{{ python_package }}/browse.py`.
* **Added**: Record forms and form page, derived from `template/{{ linkmo_dir }}/src/{{ python_package }}/forms.py`.
* **Added**: Test template workflow, derived from `.github/workflows/test.yaml`.
* **Added**: Semantic release workflow, derived from `.github/workflows/semantic-release.yml`.
* **Added**: Check links workflow, derived from `.github/workflows/links.yaml`.
* **Added**: CodeQL workflow, derived from `.github/workflows/codeql.yml`.
* **Added**: Scorecard workflow, derived from `.github/workflows/scorecard.yml`.
* **Added**: Pets fixture, derived from `tests/fixtures/pets`.
* **Added**: The template's questions, derived from `README.md`.
* **Added**: linkml-project-copier, derived from `https://github.com/linkml/linkml-project-copier`.
* **Added**: Getting started with linkmo, derived from `README.md`.
* **Added**: Storing new records, derived from `README.md`.
* **Added**: Browsing and publishing, derived from `README.md`.
* **Added**: Keeping a project current, derived from `README.md`.
* **Added**: Contributing to the template, derived from `CONTRIBUTING.md`.
* **Added**: Releasing the template, derived from `CONTRIBUTING.md`.
* **Added**: Security policy, derived from `SECURITY.md`.
* **Added**: Exposure file, derived from `template/{{ linkmo_dir }}/src/{{ python_package }}/exposure.py`.
* **Added**: Hand-written operation, derived from `template/{{ linkmo_dir }}/src/{{ python_package }}/hand.py.jinja`.
* **Added**: Count table, derived from `template/{{ linkmo_dir }}/tests/expected_counts.yaml.jinja`.
* **Added**: Data source, derived from `template/{{ linkmo_dir }}/src/{{ python_package }}/sources.py`.
* **Added**: Knowledge sources, derived from `.`.
* **Removal**: Example Service A and Example Service B, the placeholders the sidecar installed, now that real concepts stand in their place.
* **Initialization**: Scaffolded the LOKF bundle for linkmo with placeholder
  services. Real concepts to follow.
