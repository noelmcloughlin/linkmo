---
type: GlossaryTerm
id: https://noelmcloughlin.github.io/linkmo/knowledge/glossary/count-table
title: Count table
description: "tests/expected_counts.yaml in a linkmo project: the questions the project's data must answer and how many records each returns, checked through both the command line and the API by the project's own tests."
definition: The file tests/expected_counts.yaml, which lists questions as command lines and the number of records each must return.
genre: reference
resource: template/{{ linkmo_dir }}/tests/expected_counts.yaml.jinja
sources:
  - resource: template/{{ linkmo_dir }}/tests/expected_counts.yaml.jinja
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "c590d6023f89b00121002274b06433ca4aac18b7"
status: draft
---

# Overview

The count table lists the questions a project's data must answer, and how many records each returns. Each case is a command line without the command's name. A case may also give `validation_errors`, the number of records the datamodel rejected.

`tests/test_counts.py` runs each case through the command line in local mode and through the API, and both must return the count. `tests/test_cli_api_identity.py` checks that both return the same JSON.

The template creates the file once, with no cases, and never overwrites it. Add cases as the data becomes stable.
