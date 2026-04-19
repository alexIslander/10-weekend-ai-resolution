# 03-barefoot-python

Minimal modern Python starter aligned with the setup guide in
`03-second-brain-ingester/docs/project/PYTHON_PROJECT_SETUP_GUIDE.md`.

The project uses:

- `devbox` for a reproducible local shell
- `uv` for dependency and virtualenv management
- `ruff` for linting and formatting
- `mypy` for strict type checking
- `pytest` for tests
- `pydantic` and `pydantic-settings` for typed models and configuration
- `pre-commit` for local quality gates

## Requirements

- `devbox`

## Install

```bash
cd 03-barefoot-python
devbox shell
uv sync --all-groups
pre-commit install
```

The `devbox` shell hook creates `.venv` automatically and activates it.

## Run locally

```bash
devbox shell
python -m barefoot_python.main
```

You can also use the script entrypoint:

```bash
devbox shell
barefoot-python
```

## Test

```bash
devbox shell
pytest
```

## Quality checks

```bash
devbox shell
ruff check .
ruff format --check .
mypy src
pytest
```

## Files

- `src/barefoot_python/config.py`: typed application settings via `pydantic-settings`
- `src/barefoot_python/models.py`: example validated domain model
- `src/barefoot_python/main.py`: minimal CLI entrypoint
- `tests/`: pytest coverage for settings and validation behavior
- `docs/project-overview.md`: project intent and conventions
- `docs/task-list.md`: setup progress tracker
