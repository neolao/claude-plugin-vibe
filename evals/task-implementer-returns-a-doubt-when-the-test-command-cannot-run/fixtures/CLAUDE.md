# inventory

Python 3. Tests: `python3 -m pytest -q` from the repo root; files `tests/test_*.py`, pytest style (plain functions, bare `assert`, `pytest.raises`).

## Conventions
- Explicit names, no abbreviations.
- One function does one thing.
- Quantities are integers; a function that receives a bad quantity raises `ValueError` with a clear message.
