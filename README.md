# Copyist

Copyist is a Python command-line project managed with [uv](https://docs.astral.sh/uv/).

## Requirements

- Python 3.13 or later
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Getting started

```bash
uv sync --all-groups
uv run copyist --help
```

## Development

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

The installable code lives in `src/copyist`; tests live in `tests`.
