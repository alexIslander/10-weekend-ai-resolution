# Project overview

`03-barefoot-python` is a minimal Python baseline for future services and scripts in this
workspace.

## Goals

- Keep the project reproducible with `devbox` and `uv`.
- Enforce typed code with `mypy` and `pydantic`.
- Keep quality gates small and fast with `ruff`, `pytest`, and `pre-commit`.
- Provide a clean `src/` plus `tests/` layout for follow-on work.

## Current implementation

- `AppSettings` loads environment-driven configuration through `pydantic-settings`.
- `IngestRecord` shows strict data validation with `pydantic`.
- The CLI entrypoint prints a JSON startup payload so the environment can be smoke-tested quickly.

## Next likely additions

- Domain modules under `src/barefoot_python/`
- CI workflow for lint, type-check, and test
- Real persistence or API integration
