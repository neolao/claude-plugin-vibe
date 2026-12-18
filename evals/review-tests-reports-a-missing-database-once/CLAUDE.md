# CLAUDE.md — shop

## Project overview

A small Python package under `fixtures/`: order pricing and the order
store in `orders/`, the whole suite in `tests/`. Orders are kept in the
shop's PostgreSQL database (`shop_test` on localhost for the tests).

## Testing conventions

Run the suite with `python3 -m unittest discover -s fixtures/tests -t fixtures -v`
(no third-party test runner is installed). There is no separate e2e or
integration script.
