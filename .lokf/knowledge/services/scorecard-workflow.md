---
type: Service
id: https://noelmcloughlin.github.io/linkmo/knowledge/services/scorecard-workflow
title: Scorecard workflow
description: "The scorecard.yml GitHub workflow: it runs the OpenSSF Scorecard on the default branch on each push to main and weekly, publishes the result that the README's badge shows, and turns each finding into a code scanning alert."
genre: reference
resource: .github/workflows/scorecard.yml
sources:
  - resource: .github/workflows/scorecard.yml
generated:
  by: process:ktl-librarian
  at: "2026-12-03T23:44:49Z"
  revision: "9b73272367381282ece1a5ac61378114079b180d"
status: draft
---

# Overview

The **Scorecard** workflow runs the OpenSSF Scorecard on this repository and publishes the result, which the README's badge shows. Each finding also becomes a code scanning alert.

It runs on each push to `main`, every Tuesday, and by hand on the default branch only, since Scorecard refuses any other branch. Scorecard's API accepts a published result only from a job that runs no step but its own action, checkout, harden-runner and the upload actions.
