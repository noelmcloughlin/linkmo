---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/link-check-workflow
title: Check links workflow
description: "The links.yaml GitHub workflow: lychee checks every link in the repository's Markdown on each pull request, each push to main and weekly, failing only when a link is still broken on a second pass a minute later, as lychee.toml configures. A 503 that only raw.githubusercontent.com still answers on that second pass warns instead of failing, and GitHub issue and pull request links are checked separately through GitHub's API."
genre: reference
resource: .github/workflows/links.yaml
sources:
  - resource: .github/workflows/links.yaml
    id: links.yaml
    excerpt: raw.githubusercontent.com answered 503 for the links in the run's summary, so they were not checked.
  - resource: lychee.toml
    id: lychee.toml
    excerpt: The README's badge images. Both services often time out for a CI runner
generated:
  by: process:ktl-librarian
  at: "2027-01-01T13:48:57Z"
status: draft
---

# Overview

The **Check links** workflow runs lychee over every Markdown file in the repository, so link rot is caught between pull requests. It runs on each pull request, on each push to `main`, every week, and by hand.

A link that fails the first pass does not fail the job yet. The workflow waits a minute and runs lychee again, and only a link still broken on that second pass can fail it. When every link still broken then is a 503 from `raw.githubusercontent.com`, the job warns instead of failing.[^links.yaml] Any other failure still fails the job.

`lychee.toml` says how lychee handles github.com. A `github.com/.../blob/...` link is remapped to `raw.githubusercontent.com`, which serves the same file and answers 404 once it is gone, and both hosts are paced to avoid the 503s a burst of requests draws. It skips GitHub issue and pull request pages, which can answer a CI runner with an error while the page works elsewhere, and a later step checks each such link through GitHub's API instead. The README's `img.shields.io` and `api.scorecard.dev` badges are skipped too, for timing out on a CI runner.[^lychee.toml] It also skips the virtual environment, the ruff cache, the website's build output and the `knowledge_bundle` link, which holds the same files as `.lokf/knowledge/`.

[^links.yaml]: .github/workflows/links.yaml, the "Fail on a broken link" step
[^lychee.toml]: lychee.toml, the exclude list's comment on the badge images
