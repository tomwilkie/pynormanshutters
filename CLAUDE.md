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
- New `Client` methods: test via `patch.object(client, '_remote_control')` or by mocking `client.session.post`
- New top-level functions: mock their external dependencies (`requests.post`, `zeroconf`, etc.)

## Lint rules

Configured in `[tool.ruff]` in `pyproject.toml` — max line length is 120. Do not use bare `f"..."` strings without
`{}` placeholders.

## Releasing

`main` is protected, so releases start from a tag:

1. In a pull request, bump `version` in `pyproject.toml` (for example `uv version --bump patch`) and merge it.
2. Tag the merge commit on `main` with `v<version>` and push the tag.

The `Release` workflow checks the tag matches `pyproject.toml`, builds the package, creates a GitHub release with
generated notes and publishes to PyPI with trusted publishing.
