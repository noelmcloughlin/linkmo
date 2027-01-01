---
type: Policy
id: https://noelmcloughlin.github.io/linkmo/knowledge/policies/ai-covenant
title: AI covenant
description: "linkmo's rules for AI use: you are the author of what you submit, a template change is run as well as rendered, an AI tool never posts in issues or discussions, the scheduled librarian's changes arrive as pull requests a maintainer approves, and when to disclose AI assistance."
genre: reference
resource: AI_COVENANT.md
sources:
  - resource: AI_COVENANT.md
    id: ai_covenant.md
    excerpt: Everything you contribute is yours, regardless of what tools helped create it.
  - resource: .github/ISSUE_TEMPLATE
  - resource: .github/pull_request_template.md
about:
  - https://noelmcloughlin.github.io/linkmo/knowledge/services/copier-template
references:
  - https://noelmcloughlin.github.io/linkmo/knowledge/playbooks/contributing
  - https://noelmcloughlin.github.io/linkmo/knowledge/policies/security-policy
generated:
  by: process:ktl-librarian
  at: "2026-12-04T00:49:17Z"
  revision: "064ec9eee75628d92da4084342ce91050492ef40"
status: draft
verified:
  - by: process:ktl-librarian
    at: "2027-01-01T13:48:57Z"
---

# Overview

The **AI covenant** sets how people and agents use AI in this repository. Its core principle is that everything you contribute is yours, regardless of what tools helped create it.[^ai_covenant.md] You are responsible for understanding what you submit, verifying it, and defending it during review.

- **Template changes.** For any change under `template/` or to `copier.yaml`, run the tests with `LINKMO_TEST_PYTHON` set, so that the generated project runs as well as renders. For a change to `.lokf/knowledge/`, cite the file each claim rests on.
- **Reviews.** A comment from an AI review tool is a suggestion, not a requirement. A pull request still requires a person's approval.
- **Discussions.** AI may help you draft your own contribution. An AI system must not post comments, replies or messages directly in GitHub issues or discussions, shared Slack channels, or project mailing lists.
- **Agent automation.** The scheduled librarian, `knowledge-librarian.yaml`, commits as `knowledge-librarian[bot]`. Every change it proposes arrives as a pull request, and requires a human maintainer's approval before merge.
- **Disclosure.** Attribute the idea to AI when you propose a change to code you do not fully understand. Say when AI drafted a change under `template/`, and that the generated project's tests ran. Routine use of AI needs no disclosure, and AI co-authorship in commit messages is actively discouraged.

The issue templates and the pull request template each end with an "AI Assistance" note that links the covenant.

The covenant is adapted from the Knowledge Trust Ladder's AI covenant, itself adapted from LinkML's.

[^ai_covenant.md]: AI_COVENANT.md, "Core Principle: You Own Your Contributions"
