# Contributing

This page is a checklist for work on the template. The code's comments and docstrings give the reasons, and `lint-and-docs.yaml` holds the page to 1000 words.

- Run the tests before a pull request. They render the template beside a project made by linkml-project-copier, then run the generated project. The `project` dependency group installs the generated project's packages, so this environment's Python can run it:

  ```bash
  uv sync --all-groups
  LINKMO_TEST_PYTHON="$PWD/.venv/bin/python" uv run pytest
  ```

  Without `LINKMO_TEST_PYTHON` the tests that run the project are skipped. linkml-project-copier comes from GitHub at `LINKML_PROJECT_COPIER_REF`, a branch or a tag, `main` by default, or from the clone that `LINKML_PROJECT_COPIER` names. CI tests v0.5.0, the release the linkml-sidecar skill installs, and `main`.

- A generated file belongs to the template unless `_skip_if_exists` in `copier.yaml` lists it. Keep that list and the "Files you own" list in [Architecture](docs/architecture.md) in agreement.

- Files that need answers end in `.jinja`. Copier copies the justfile as it is, so its own `{{ }}` stay. The justfile reads the package name from `linkmo.env`.

- Generated code reads the schema through `exposure.py` and `schema.py`, never by class or slot name.

- A change to the generated project's dependencies changes the `project` group in `pyproject.toml` too. Commit `uv.lock` with any change to `pyproject.toml`, because CI installs with `uv sync --locked`.

- Actions are pinned to commit SHAs, with the version in a trailing comment. Dependabot bumps them.

- `web_assets.py` pins each script of the API pages and the form page by version and hash. Change both together. The hash is `openssl dgst -sha384 -binary <file> | openssl base64 -A` over the file in the npm package.

- Write comments, docs and messages in plain prose: full sentences, no arrows. `lint-and-docs.yaml` runs ShellCheck, actionlint, markdownlint and codespell.

- A change to the knowledge bundle in `.lokf/knowledge/` passes `cd .lokf && just lokf-check-refs` and `bash scripts/knowledge-conventions.sh`, and is a commit of its own, apart from the sources it describes. `knowledge-registrar.yaml` runs both on any `.lokf/**` change.

- The `ktl` pin in `.lokf/pyproject.toml` and the copies of the KTL templates move together. The weekly `knowledge-sync.yaml` pull request moves both. To move them sooner, run `.lokf/scripts/knowledge-sync.sh --pr <tag>`.

- One commit per change, with a one-line conventional subject under 80 characters, signed off with `git commit -s`. Add a line to the changelog under Unreleased.

- Participation is covered by the [Contributor Covenant](CODE_OF_CONDUCT.md). AI assistance is welcome, and [AI_COVENANT.md](AI_COVENANT.md) sets the rules: you are the author of what you submit.

## Releasing

- `feat:`, `fix:`, `perf:` and `security:` commits, reverts made with `git revert`, and breaking changes cut a release. A pull request that would release needs a releasing type in its title too, because a squash merge can take its subject from the title.

- On a merge to `main`, [semantic-release.yml](.github/workflows/semantic-release.yml) dates the Unreleased section, commits `CHANGELOG.md`, tags `vX.Y.Z` and publishes the GitHub Release with the same text. It refuses an empty section. No file carries the version: copier reads the tag. While `KNOWLEDGE_RELEASE_ENABLED` is `true`, it then dispatches [knowledge-release.yaml](.github/workflows/knowledge-release.yaml), which attaches the knowledge bundle to the release as a zip.

- The release job runs in the `release` Environment, which waits for a maintainer's approval. Keep a required reviewer there, or every qualifying merge releases unattended. The job starts only when a commit since the last tag would release, so a merge that releases nothing asks for no approval.

- Below 1.0.0 a breaking change bumps the minor version, by a rule in `.releaserc.json`. Reaching 1.0.0 means removing that rule in a pull request of its own.
