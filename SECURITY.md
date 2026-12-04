# Security policy

*This file is a policy, not a threat model. It says how to report a vulnerability, what runs when you apply the template, what a generated project exposes, and what holds each surface of this repository's automation.*

## Reporting a vulnerability

Use GitHub's [private vulnerability reporting](https://github.com/noelmcloughlin/linkmo/security/advisories/new), not a public issue or a pull request. Say which file is affected, how it is exploitable, and whether it reaches a generated project or only this repository's automation. One person maintains this template: expect a first reply in days, not hours, and no bounty.

## Supported versions

Only the latest release receives fixes. A security fix is released as a patch release, is noted in [CHANGELOG.md](CHANGELOG.md), and reaches a host through `copier update`.

## What runs when you apply the template

Copier needs `--trust` for one task, which runs only on the first copy. It runs `scripts/gen_datamodel.py --if-missing`, which runs gen-pydantic, and gen-python for a linkml-project-copier project, over the schema when the datamodel is missing, and installs nothing. It finds them through `LINKMO_LINKML_BIN`, then the linkml-project-copier project's `.venv`, then the project's own `.venv`, then `PATH`. [copier.yaml](copier.yaml) says when the task runs. The `gen-datamodel` recipe, which a person runs, can also get gen-pydantic through uv, which installs the project's docs dependency group.

## What a generated project exposes

- The API's GETs have no authentication. `just serve` binds uvicorn to 127.0.0.1, and CORS admits only local development origins until `<PACKAGE>_CORS_ORIGINS` widens it, `<PACKAGE>` being the Python package's name in capitals.
- The class endpoints only read, unless the `writable` answer is `true`. Then each exposed class with an identifier has a POST, which validates one record and writes it to the data directory as a new file, never over an existing one. A POST needs the key in `<PACKAGE>_API_KEY`, sent in the `X-API-Key` header and compared in constant time. While no key is set every POST is refused, unless `<PACKAGE>_ALLOW_UNAUTHENTICATED_WRITES=1`.
- A hand-written operation does what its owner writes, through any method its `exposure.yaml` entry binds.
- The project imports what its answers name: the datamodel module and, for a `python` data source, the object `data_object` names. Both are the host's own code.
- The `/scalar` page loads Scalar's script from jsDelivr at its latest version, without subresource integrity. `/docs` and `/redoc` are FastAPI's own pages.
- The `/forms` page, served only when the `form_page` answer is `true`, loads json-editor from jsDelivr at a pinned version with a subresource integrity hash. Its content security policy admits that script, the page's own script by a nonce, and requests to the server itself. A key typed into the page is held in the page only.

## What executes here

| Surface | What holds it |
| --- | --- |
| `test.yaml`, `links.yaml`, `lint-and-docs.yaml` and `knowledge-registrar.yaml`: the template's tests, the links, the linters and the knowledge bundle's form | Read-only tokens with `persist-credentials: false`. `uv sync --locked` installs only what `uv.lock` pins. A `human:` event in the bundle must be backed by that person's approving review or verified signature. [Human attribution](https://w3id.org/ktl/docs/threat-model/#human-attribution-human-is-a-claim-not-a-credential). |
| `semantic-release.yml`, which pushes a changelog commit and a tag to `main`, publishes the release and dispatches `knowledge-release.yaml` | Runs only on a push to `main`, in the `release` Environment, which admits only `main` and waits for the maintainer's approval. It installs its pinned tools with `--ignore-scripts`. |
| `knowledge-librarian.yaml`, running an LLM agent on a schedule | The agent never holds a write token. `publish`, which runs no agent code, confines the patch to the bundle and opens a pull request the maintainer merges. [Prompt-injection guards](https://w3id.org/ktl/docs/threat-model/#prompt-injection-guards). |
| `knowledge-release.yaml`, which attaches the bundle to a release as a zip | Only its `attach` job, which runs no third-party packages, can write. |
| `knowledge-sync.yaml`, which opens the pull request that moves the skills pin and the copies | Only `publish` and `push-workflows` hold `KNOWLEDGE_SYNC_TOKEN`, from the `knowledge-sync` Environment. [The sync workflow](https://w3id.org/ktl/docs/threat-model/#the-sync-workflow). |
| `knowledge-website.yaml`, which builds and deploys the bundle's site | The build runs under a read-only token. Only `deploy`, which runs GitHub's deploy-pages action alone, holds the Pages scopes. [The website](https://w3id.org/ktl/docs/threat-model/#the-website). |
| `scorecard.yml` and `codeql.yml` | Read-only checkout. Only the upload of results can write. |

Every workflow declares `permissions: {}` at the top, pins its actions to commit SHAs that Dependabot keeps current, and runs harden-runner in audit mode. Repository settings, which no file here records, add these guards:

- GitHub runs no action that is not pinned to a commit.
- A ruleset on `main` blocks deletion and force-pushes and requires linear history.
- A ruleset on `v*` tags stops a release tag from being moved or deleted.
- Private vulnerability reporting, secret scanning with push protection, and Dependabot security updates are on.

The [shared threat model](https://w3id.org/ktl/docs/threat-model/) covers this repository's hardening and the knowledge bundle's automation.

## Not covered

- linkml-project-copier and the project it makes in `.linkml/`: report to [linkml-project-copier](https://github.com/linkml/linkml-project-copier/issues).
- Copier, LinkML, FastAPI and Datasette: report to each project.
- The files a generated project owns once they exist (the exposure file, `hand.py`, the count table): their owner's.
