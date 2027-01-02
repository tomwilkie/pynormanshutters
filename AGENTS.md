# Development Guide

## Setup

Install all dependencies (runtime + dev) with `uv`:

```bash
uv sync
```

Dev tools (`ruff`, `pytest`, `build`, `twine`) are pinned in the `dev` dependency group in `pyproject.toml`, and
`uv.lock` pins everything else.

## After making any code changes

Always run lint, format check and tests before committing:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

All must pass with zero errors/failures. Run `uv run ruff format .` to fix formatting.

## Adding new functionality

- Add corresponding tests in `tests/test_client.py`
- Test through the public API (`Client` methods, `login`, `discover`), not private methods such as `_remote_control`
- Mock only the external boundaries (`requests.Session.post`, `requests.post`, `zeroconf`), with `autospec=True`, and
  assert on what the hub receives (URL, body) and what the caller gets back
- Follow the "What a test is for" house rules; the
  [`pytest-style`](https://github.com/tomwilkie/skills/tree/main/plugins/pytest-style) plugin has an example of each

## Lint rules

Configured in `[tool.ruff]` in `pyproject.toml` — max line length is 120. Do not use bare `f"..."` strings without
`{}` placeholders.

## Commits and pull requests

`main` is protected, so every change goes through a pull request, which is squash-merged with its title as the commit
message. Titles are Conventional Commits, `<type>(<area>): <lowercase summary>`, for example `fix(client): handle an
empty room list` or `ci: pin ruff`. The type decides whether the change is released (see Releasing), and
`pr-title.yml` rejects any other form. Explain why in the pull request body when the change is not self-evident.

## Releasing

release-please makes the releases. Don't bump `version` in `pyproject.toml` or `uv.lock`, or push tags, by hand.

1. A pull request titled `fix: …`, `feat: …`, `perf: …` or `revert: …` merges into `main`.
2. `release.yml` opens or updates the release pull request, which bumps `version` in `pyproject.toml`, `uv.lock` and
   `.release-please-manifest.json` and adds to `CHANGELOG.md`. It merges itself once its checks pass.
3. On that merge, `release.yml` tags `v<version>`, publishes the GitHub release, builds the package, attaches it to
   the release and publishes it to PyPI with trusted publishing.

Titles typed `chore`, `ci`, `docs`, `test`, `build`, `style` or `refactor` don't release. Renovate types updates to the
runtime dependencies in `[project] dependencies` `fix(deps)` and everything else `chore(deps)`. `CHANGELOG.md` is
written by release-please; don't edit it by hand.
