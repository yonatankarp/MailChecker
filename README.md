# mailchecker

Prints the sender, subject and links of `.eml` email files.

## Setup

Install [uv](https://docs.astral.sh/uv/), then run:

```bash
uv sync
uv run mailchecker samples/*.eml
```

## Checks

| Command | What it catches |
|---|---|
| `uv run ruff check` | Suspicious code, such as unused imports |
| `uv run ruff format --check` | Inconsistent layout, such as `x=1` instead of `x = 1` |
| `uv run mypy src tests` | Types that don't fit together, without running the code |
| `uv run pytest` | Code that runs but does the wrong thing |

Fix most style problems automatically:

```bash
uv run ruff check --fix && uv run ruff format
```

Type errors and failing tests need fixing by hand.

CI runs all four checks on GitHub for every pull request and every push to `main`.

## Files

| File | Purpose |
|---|---|
| `src/mailchecker/__init__.py` | The code; `main()` is what the `mailchecker` command runs |
| `samples/` | Made-up emails to try the program on |
| `tests/test_main.py` | Tests, run by pytest |
| `pyproject.toml` | Project details, dependencies and tool settings |
| `uv.lock` | Exact package versions; commit it, but don't edit it by hand |
| `.python-version` | The Python version uv uses |
| `.github/workflows/ci.yml` | The CI steps |
| `.gitignore` | Files git should ignore |
