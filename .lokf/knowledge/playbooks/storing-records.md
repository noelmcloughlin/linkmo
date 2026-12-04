---
type: Playbook
id: https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/storing-records
title: Storing new records
description: How to make a linkmo project writable with the writable answer, add a record with just cli add or a POST that carries the X-API-Key header, where the record is stored, and what is refused.
genre: how-to
resource: docs/usage.md
sources:
  - resource: docs/usage.md
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/command-line
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/http-api
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/record-forms
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:45:24Z"
  revision: "sha256:366f6fbc131a2a0fdc6d77b224fd656a74812fa86607a3bae9ecc56854d3b419"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2026-12-04T00:51:08Z"
---

# Overview

1. Answer `writable` with `true`, with `-d writable=true` at the copy or at an update. Each exposed class with an identifier then stores records.
2. Add a record from the command line with `just cli add animal --id fido --name Fido --species dog`, or from a file with `--from-file fido.yaml`. The command line writes the file itself and needs no key.
3. Or POST the record to the API. A POST needs the key in `PETS_LINKMO_API_KEY`, sent as `X-API-Key`. With no key set, every POST is refused unless `PETS_LINKMO_ALLOW_UNAUTHENTICATED_WRITES=1`, which is for a trusted network.

The datamodel checks the record as it checks one read from a file. A record is refused when its identifier is taken, or when a reference names no record of an exposed class.

A stored record goes to the data folder as a new `<Class>-<identifier>.yaml`, so git keeps the history. A Python data source stores it through its own `create(class_name, record)`. A running server shows the records it stored at once, and files from elsewhere after a restart.

To replace or delete a stored record, edit the file.
