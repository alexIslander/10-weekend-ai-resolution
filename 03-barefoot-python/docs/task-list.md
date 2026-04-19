# Task list

## Bootstrap phase

- [x] Create project structure under `03-barefoot-python`
- [x] Add `pyproject.toml` with `uv`, `ruff`, `mypy`, `pytest`, and package metadata
- [x] Add `devbox.json` with shell bootstrap and helper scripts
- [x] Add typed application code under `src/`
- [x] Add pytest coverage for configuration and model validation
- [x] Add `Dockerfile`
- [x] Add project README and docs
- [x] Generate `uv.lock` after running `uv sync --all-groups`
- [ ] Install local git hooks with `pre-commit install` because the repo already uses `core.hooksPath=.githooks`

## Verification

- [x] Syntax-check source files with the system Python compiler
- [x] Run `pytest`
- [x] Run `ruff check .`
- [x] Run `mypy src`
