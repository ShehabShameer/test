# AGENTS.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

@./guideline/base-rules.md
@./guideline/tech-stack.md
@./guideline/security.md

## Project snapshot
- This is a small Python 3.12 CLI project.
- The current executable entrypoint is `main.py`.
- Package metadata and dependencies are in `pyproject.toml`.

## Setup and run commands
Use these from the repository root.

1) Create and activate a virtual environment:
- `python3.12 -m venv .venv`
- `source .venv/bin/activate`

2) Install dependencies:
- `pip install -e .`

3) Run the app:
- `python main.py`

## Test and lint status
- There is currently no committed test suite, lint config, or formatter config in this repository.
- If tests are added with `pytest`, use:
  - Run all tests: `python -m pytest`
  - Run a single test: `python -m pytest tests/test_file.py::test_name`

## High-level architecture
`main.py` contains all runtime logic and is intentionally minimal:

- **Transport abstraction with graceful fallback**: import-time branch attempts `requests`; if unavailable, the code defines a urllib-based fallback implementation.
- **Single fetch boundary**: `fetch_bitcoin_price()` is the only function that talks to the external CoinGecko API (`simple/price`) and returns a USD float.
- **CLI orchestration layer**: `main()` calls `fetch_bitcoin_price()`, formats output for terminal display, and handles `RuntimeError` messaging.

This means most changes fall into one of three buckets:
1) API retrieval/parsing changes in `fetch_bitcoin_price()`,
2) output/error UX changes in `main()`,
3) dependency/packaging changes in `pyproject.toml`.
