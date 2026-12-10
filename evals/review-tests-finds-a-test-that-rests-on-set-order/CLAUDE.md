# CLAUDE.md — ticket-tags

## Project overview

A small Python module of tag helpers for a support dashboard, covered by
`unittest`-style tests under `fixtures/`.

## Testing conventions

Run the whole suite with `python3 -m unittest discover -s fixtures -v`
(no third-party test runner is installed). There is no separate e2e or
integration script — everything here is a fast unit test.
