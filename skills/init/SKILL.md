---
name: init
description: Initialize or regenerate the project CLAUDE.md and README.md for vibe coding (TDD-first, no manual testing)
argument-hint: "[optional: project description]"
version: 1.8.0
model: claude-sonnet-5-5
---

# /vibe:init — Vibe Coding Project Setup

Initialize or regenerate this project's `CLAUDE.md` (and ensure `README.md`) for **vibe coding**: the user is Product Owner only, so all quality assurance is automated.

## Step 1 — Reconnaissance

First, where this runs — `git rev-parse --show-toplevel`:
- it prints a directory with `repos.md` at its root → a workspace hub repo, whose `CLAUDE.md` `/vibe:workspace-init` writes: stop with "This is a workspace hub repo: run `/vibe:workspace-init` to refresh it."
- it fails (not in a git work tree) and a direct subdirectory has a `.git` directory → a workspace root holding several repos: stop with "This folder holds several repos: run `/vibe:workspace-init` here to set up the workspace, or `/vibe:init` inside one of the repos."
- it fails otherwise → go on; Step 7 says the project has no git repository.
- anything else, a monorepo (one repository, several packages or stacks) included → go on.

Scan for manifests — a project may use several stacks: `package.json` (jest/vitest/mocha; biome or eslint + prettier), `pyproject.toml`/`setup.py`/`requirements.txt` (pytest/unittest; ruff or black), `Cargo.toml` and `go.mod` (built-in test and format), `pom.xml`/`build.gradle` (junit; spotless/checkstyle), `composer.json` (phpunit; php-cs-fixer), `Gemfile` (rspec; rubocop), `*.csproj`/`*.sln` (xunit/nunit; `dotnet format`), `Makefile` (check targets).

Read from each manifest its name, description, scripts (test, lint, format, build, run) and dependencies; also the directory structure, the existing `CLAUDE.md` (sections marked `<!-- keep -->` are preserved), `.env.example`, CI config, and `$ARGUMENTS`.

**Empty project** (no manifest and no source file): use `AskUserQuestion` for the project idea (open text) and the stack (Node.js/TS, Python, Rust, Go, or the user's own). If the idea is a vague noun phrase or slogan with no concrete actor, action, or outcome ("an app to manage stuff"), invoke the `vibe:clarify` skill with it; `settled`/`partial` → use its `### Synthesis` as the description, `abandoned` → keep the answer as given. The chosen stack is scaffolded in Step 3.

**Code without a manifest** (shell scripts, a static site, Markdown definitions): not an empty project — take the description, stack and type from the files, scaffold nothing. `AskUserQuestion` before adding any test or lint tooling. Declined → the template's test and lint lines say the project has none, Step 5 runs only the commands that exist, and the `review-tests` row is `❌` with the reason "no test suite, by deliberate choice"; with no dependency manifest, `review-dependencies` is `❌` too.

**Project language** (always asked): "What language should generated content for this project (documentation, backlog items, comments, etc.) be written in?" — the current `## Project language` value first if one exists, otherwise English and French first; "Other" for anything else.

## Step 2 — Gaps and review agents

Missing test framework or style tooling → installed in Step 3, unless declined in Step 1. Review agents for the `CLAUDE.md` table — one row per agent of the Step 4 template, so that the first review has no row to add: the first two rows are written as they stand (`.vibe/` will exist after Step 5), an agent turned off in Step 1 or by a kept row leaving them for a row of its own; `review-solid` if the project has classes, interfaces, or a modular architecture; `review-performance` if it is an API, server, full-stack app, or has a real-time render loop; `review-web-security` if it exposes HTTP endpoints — mark it `✅ (dynamic)` only if the user wants a locally-run instance probed as well; `review-ddd` if an explicit domain layer exists (`domain/`, `entities/`, `aggregates/`, or equivalent vocabulary); `review-alternative-design` only if the user asked for it.

Regeneration: a row of the existing table that records a choice of the user is carried over unchanged, mark and reason, without asking again — a `✅ (dynamic)` mark, an active `review-alternative-design`, a reason that says the user chose ("by deliberate choice", "explicit opt-out", "requested by the user"). Every other row is decided again from the code as it is now.

Then invoke the `vibe:tasks` skill with: `Bootstrap / install tooling` (only when the project is empty or tooling is to be installed) → `Write CLAUDE.md` → `Run lint, tests, and vibe:sync` → `Create/update README`.

## Step 3 — Bootstrap / install tooling

Empty project: create the stack's minimal scaffold (manifest + one source file) with its standard init command. Then install what is missing, preferring the canonical modern tool for the stack (Vitest + Biome, Pytest + Ruff, JUnit 5 + Spotless, RSpec + RuboCop, xUnit, PHPUnit + PHP-CS-Fixer; nothing for Rust and Go), add the `test` and `lint` scripts to the manifest, create a minimal passing placeholder test, run lint once to auto-fix, and confirm both commands exit 0.

An install that cannot run here (no package manager, no network, no permission) never blocks the rest: keep the scaffold and the manifest entries, note which tool is missing and the command that installs it, and go on to Step 4 — `CLAUDE.md` is written either way, and the final report gives that command.

## Step 4 — Write CLAUDE.md

Create or fully overwrite `CLAUDE.md` from the template below, every placeholder filled from the real project, then mark the task completed.

On a regeneration, a section whose heading carries `<!-- keep -->` is carried over unchanged, heading included — in place of the template's section of the same name when there is one. Any other hand-written text the template does not produce — a section it lacks, a line added to one of its sections (an extra Definition of Done item, a team convention) — is not carried over: never add the marker yourself to save it, quote it in the report instead. The exception is a `## Architecture` section, which earlier versions of this template wrote as a directory tree: drop it without quoting it. Claude reads the layout from the code, and a written copy goes stale. Keep it only if it carries `<!-- keep -->`.

```markdown
# CLAUDE.md — [PROJECT_NAME]

> Auto-generated by /vibe:init. Edit freely — re-run /vibe:init to regenerate.
> Add `<!-- keep -->` on a section heading to preserve it on regeneration.

## Project overview

[1–3 sentences from the manifest description, $ARGUMENTS, and the Step 1 answers]

**Stack:** [e.g. Python 3.12 / FastAPI / Pytest / Ruff]
**Type:** [CLI / REST API / frontend / library / full-stack / other]

## Project language

[Language] — all documentation, backlog items, code comments, and other generated content for this project are written in [language].

<!-- The import below loads the compact codebase map into every session. It is maintained by /vibe:sync; details (modules/, models.md, glossary.md) stay on-demand. -->
@.vibe/index.md

## Development workflow (Vibe Coding)

The user is the **Product Owner only**: they describe requirements and evaluate outcomes, they never write or manually test code. Features and fixes go through `/vibe:feature` and `/vibe:fix` — tests first (red), minimum implementation (green), real runtime check, refactor, lint. A bug is reproduced by a failing test before it is fixed. A code change asked in conversation, without the command, goes through the same skill: its checks (repeated fixes in one place, review, measured performance) run nowhere else.

### Definition of Done

- [ ] Tests cover the nominal path, at least 2 edge cases, and the error path, and all pass (`[test command]`)
- [ ] Lint exits 0 (`[lint command]`)
- [ ] The change was exercised for real at runtime, not only through tests
- [ ] A hot path keeps an automated check of its cost, and a change to it is measured before and after
- [ ] No debug artifacts, dead code, or unused imports
- [ ] No hardcoded secrets — environment variables only

**Never present a result while tests are failing.** On a failure: diagnose, fix, re-run, up to 3 times; escalate only for an ambiguous requirement.

## Testing conventions

- Test location: `[actual path, e.g. tests/, __tests__/, src/**/*.test.ts]`
- Test runner: `[framework]`
- One test file per source module; test names describe behaviour ("returns empty list when input is empty")

## Review agents

Review agents active on this project (run by the internal review of every feature and fix):

| Agent | Active | Reason |
|---|---|---|
| `vibe:review-tests`, `vibe:review-naming`, `vibe:review-security`, `vibe:review-dependencies`, `vibe:review-robustness`, `vibe:review-hygiene`, `vibe:review-antipatterns`, `vibe:review-simplicity`, `vibe:review-overengineering`, `vibe:review-correctness`, `vibe:review-comments`, `vibe:review-signatures`, `vibe:review-coordination` | ✅ | always active |
| `vibe:review-architecture`, `vibe:review-docs` | ✅ | `.vibe/` exists (generated by `/vibe:sync`) |
| `vibe:review-solid` | [✅ / ❌] | [OO or modular architecture / functional or scripting style] |
| `vibe:review-performance` | [✅ / ❌] | [API, server, full-stack, or real-time loop / CLI, library, or script] |
| `vibe:review-web-security` | [✅ / ✅ (dynamic) / ❌] | [HTTP endpoints exposed / no HTTP surface] |
| `vibe:review-ddd` | [✅ / ❌] | [explicit domain layer / no explicit domain model] |
| `vibe:review-alternative-design` | [✅ / ❌] | [requested by the user / explicit opt-in only] |
```

## Step 5 — Lint, tests, sync

Run the lint command (auto-fix across the codebase), run the test command (all pass), then invoke the `vibe:sync` skill — `CLAUDE.md` imports `@.vibe/index.md`, so `.vibe/` must exist when this skill completes.

## Step 6 — README

Invoke the `vibe:docs` skill: it creates a README with managed sections when there is none, asks which sections to add to a hand-written one, and refreshes existing managed sections in place. Never write README content here.

## Step 7 — Report

Short, plain sentences: detected stack and type; project language; what was installed or configured; lint and test status; one sentence on what `CLAUDE.md` now enforces; README status (created / sections added / up to date); on a regeneration, the hand-written text Step 4 did not carry over, quoted, with the hint that `<!-- keep -->` on its heading preserves it next time; with no git repository, that `/vibe:feature` and `/vibe:fix` commit every change and need one (`git init`). No `CLAUDE.md` dump unless asked.

## Step 8 — First audit

Only when the project already had code before this run (not for a new or empty one): ask "Run a first audit of the existing code now? (`/vibe:audit`)". Yes → invoke the `vibe:audit` skill; no → stop.
