# CLAUDE.md — entry-sync

A tiny Node.js tool applying the pending entries of a queue file. No framework, no build step, no external package.

## Commands

- Test: `npm test` — a plain Node script under `test/`, using the built-in `assert` module; a failed assertion throws and the process exits non-zero.
- Lint: `npm run lint` — no-op placeholder, this project has no linter configured yet.
- Run: `npm run sync -- <queueFile>` — applies the pending entries of the queue file.

## Conventions

- Source lives in `src/`: `queue.js` reads and writes the queue file, `sync.js` applies the entries, `cli.js` is the entry point called by the cron job (every five minutes) and by hand.
- Tests live in `test/`, one file per source file with logic, required with a relative path.
- Temporary files for tests go under the OS temporary directory.
