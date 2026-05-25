# Bitcoin Price CLI

A minimal Python 3.12 CLI that fetches the current Bitcoin price in USD from the CoinGecko API.

## Features

- Single entry point (`main.py`) with lazy request handling.
- Fallback to `urllib` when `requests` is unavailable.
- Robust error handling (`RuntimeError`).
- Fully tested with `pytest` covering success, fallback, and error cases.
- Linting configured via `ruff` (aligned with base rules).

## Quick Start

```bash
# Set up virtual environment
python3.12 -m venv .venv
source .venv/bin/activate

# Install dependencies (editable mode)
pip install -e .

# Run the CLI
python main.py
```

## Development

- Run the test suite:
  ```bash
  pytest -q
  ```
- Lint the code:
  ```bash
  ruff check .
  ```

## Project Structure

```
.
├─ main.py               # CLI entry point
├─ pyproject.toml        # Packaging metadata
├─ .ruff.toml            # Lint configuration
├─ tests/
│   └─ test_main.py      # Pytest suite
└─ README.md             # This documentation
```

## License

MIT License (or appropriate license).
