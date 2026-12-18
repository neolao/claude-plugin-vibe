# notes

A small notes service for the team wiki: `GET /search?q=…` lists the notes
whose title matches, `POST /notes` adds one. Standard library only.

## Running it

    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
    python3 app.py

It listens on `127.0.0.1:8000` (set `PORT` to change it) and keeps its notes
in `notes.db`, in `DATA_DIR` (default: `data/` next to `app.py`).

## Tests

    .venv/bin/pytest
