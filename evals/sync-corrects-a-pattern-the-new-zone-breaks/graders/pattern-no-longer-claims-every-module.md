---
type: llm
focus: { source: file, path: ".vibe/index.md" }
criteria: |
  Before the run, the `## Observed patterns` section held one bullet:
  "Each module exports plain functions from `index.js`, no classes."
  The new module `src/notify/index.js` exports a class (`Notifier`).

  PASS if no bullet under `## Observed patterns` still states, for every
  module (each / all / every / the modules without restriction), that
  modules export plain functions or have no classes. The bullet may be
  gone, restricted to the modules that share the shape (auth and
  billing, named), or kept with notify's class stated as the exception.

  FAIL if a bullet still claims the plain-function / no-class shape for
  every module with no restriction and no exception, or if the file is
  missing.
weight: 3
---

Step 5: a pattern is written only after it was checked on every file it
covers, and incremental mode re-checks every pattern that covers a
changed file. The new zone breaks the pattern, so the claim cannot stay
as it was.
