## Summary

## What changed?

- [ ] The template under `template/` or its questions in `copier.yaml`: what a generated project gets
- [ ] This repository's tests under `tests/`
- [ ] The knowledge bundle in `.lokf/knowledge/`
- [ ] Repository packaging only (CI, docs, governance files)

## Checklist

- [ ] `LINKMO_TEST_PYTHON="$PWD/.venv/bin/python" uv run pytest` passes, so the generated project runs as well as renders
- [ ] A generated file that a project owns is listed in `_skip_if_exists` and in the "Files you own" list in `docs/architecture.md`
- [ ] If `.lokf/` changed, `cd .lokf && just lokf-check-refs` passes
- [ ] `CHANGELOG.md` has an entry under `## [Unreleased]`
- [ ] The title starts with `feat:`, `fix:` or `security:` when this change should release

## AI Assistance

If you used AI tools while preparing this pull request, you are still the author and responsible for understanding, verifying, and defending your submission. Please engage with reviewers personally rather than through your agent during feedback and revisions. See the [AI Covenant](../AI_COVENANT.md) for details.
