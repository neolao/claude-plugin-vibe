# CLAUDE.md — phrases-lib

A tiny Node.js library of phrase helpers. No framework, no build step.

## Commands

- Test: `npm test` — one plain Node script under `test/`, using the built-in `assert` module; it prints one line per check and exits non-zero when a check fails.
- Lint: `npm run lint` — no-op placeholder, this project has no linter configured yet.

No run or dev command: this is a library, not a service — there is nothing
to start.

## Conventions

- Source lives in `src/`, one file per helper; the checks of every helper live in `test/phrases.test.js`.
- Keep functions small and dependency-free — no external packages.
