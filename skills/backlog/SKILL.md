---
name: backlog
description: Manage the feature backlog — list tasks, add one or several items, or remove an item
argument-hint: "[feature description to add] | <multi-line list> | remove NNN | (empty to list all)"
version: 1.7.0
model: claude-sonnet-5-5
---

# /vibe:backlog — Feature Backlog Manager

Manage `.vibe/backlog/`: one Markdown file per item, `NNN-slug.md`, with a `status` frontmatter (`todo`, `in_progress`, `blocked`, `done`). `blocked` is set by an autonomous `--auto` run that hit a dead end; the reason is in a `## Blocked` section at the end of the file. Done items live in `done/`.

An item's text — title, description, criteria, notes — is written in the language `CLAUDE.md`'s `## Project language` section names; failing that, the language the README already uses, then the conversation's. Whatever the language, the frontmatter (`status`, `depends_on` and their values), the headings of the template in Step 8, the slug and the commit messages stay verbatim: `/vibe:feature`, `/vibe:auto` and `/vibe:next-task` read them by name. Every user-facing message is written in the conversation's language. If this skill creates files and stops before its report, commit them as `wip: [short description]` first. Every commit of this skill, that one included, stages only the files this run wrote, edited or removed — never the rest of a dirty tree, which is the user's work in progress.

## Step 1 — Mode

| `$ARGUMENTS` | Mode |
|---|---|
| empty | **List** (Step 2) |
| intent to delete or cancel + a reference matching `^\d+(-[\w-]+)?$` ("remove 3", "delete 003-oauth", "supprime 12") | **Remove** (Step 3) |
| several entries — newline-, bullet-, or number-separated list | **Batch** (Step 4) |
| plain prose | **Single** (Step 5) |

## Step 2 — List

No top-level `*.md` in `.vibe/backlog/` → "The backlog is empty — no active items in `.vibe/backlog/`." and stop.

Otherwise, for each top-level file (sorted): `status`, title (first `# ` heading), and unmet dependencies — every `depends_on` number whose item (top level or `done/`) is not `done`; a number with no file at all is shown as `⚠ NNN (missing)`. Display:

| # | Title | Status | Blocked by |
|---|---|---|---|
| 002 | Export as CSV | `todo` | — |
| 003 | Dark mode | `todo` | ⚠ 002 |

Then: "N item(s) done — see `.vibe/backlog/done/`." if `done/` has files; for each `blocked` item, its number and `## Blocked` reason, plus that running `/vibe:feature NNN` (or `/vibe:fix NNN`) puts it back in play; for each `(missing)` reference, that the item stays ineligible for `/vibe:auto` until the number is removed from its `depends_on`. Stop.

## Step 3 — Remove

Zero-pad the number; look for `NNN-*.md` at the top level only. Found in `done/` instead → "Item `NNN` is already done — done items are kept as history and cannot be removed."; not found → "No backlog item `NNN` found in `.vibe/backlog/`. Run `/vibe:backlog` to list existing items." Read its title and status, find the active items whose `depends_on` lists `NNN`, and ask for confirmation showing number, title, status (warn if `in_progress`), and the dependents. On confirmation: `git rm` the file, drop `NNN` from each dependent's `depends_on` (removing the line if empty), commit `chore: remove backlog item NNN - [Title]`, and report the file, the cleaned dependents, and the commit. Stop.

## Step 4 — Batch

Split `$ARGUMENTS` into one description per entry (list markers stripped, blank lines dropped). Show a preview table (`#`, `Title`) of what will be created, then create each item with Steps 6–8, recomputing the next number after each file. One commit for the whole run (Step 9), then the report (Step 10).

## Step 5 — Single: scope and clarity

- **Oversized scope** — the description bundles several independently shippable capabilities ("add CSV export, a dark mode, and email notifications"), as opposed to one capability with several facets ("export as CSV or PDF"): ask "This description seems to cover several distinct features: [candidate titles]. Do you want me to create a separate item for each?" — yes → treat the titles as a batch (Step 4); no → continue as one item.
- **Under-specified** — a vague noun phrase or slogan with no concrete actor, action, or observable outcome ("a notification", "improve performance"), as opposed to short but complete ("let users export the current report as a CSV file"): say "This description is too thin to produce solid acceptance criteria — I'll ask a few questions first.", invoke the `vibe:clarify` skill with `$ARGUMENTS`, and on `settled`/`partial` use its `### Synthesis` as the description for the rest of the run — what a `partial` leaves open (the open points of its first line, or its spike question) goes under `## Notes` as open questions, so the feature run finds them instead of rediscovering them; on `abandoned` keep the original — never block creation on a clarification the user declined.

Then Steps 6–10.

## Step 6 — Next number

Highest `NNN` prefix across `.vibe/backlog/` **and** `done/`, plus one, zero-padded to 3 digits; `001` when there is none.

## Step 7 — Title, slug, criteria, dependencies, references

Title: 3–7 words, title case, taken or summarized from the description — unless the entry opens with its own title ahead of its details (what `/vibe:audit` passes: a title the user approved, then the cause, the locations and the fix direction): that title is kept word for word. Slug: kebab-case of the title, ASCII only (accents stripped), so that `NNN-slug` matches the reference form of Step 1. 2–4 acceptance criteria, each specific, observable, and falsifiable, from the user's or system's perspective ("User can…", "System returns…") — never "works correctly". Dependencies: another item named by number ("after 003") or by a matching title goes into `depends_on` as zero-padded numbers — only if that item exists (top level or `done/`): a number with no file is left out and named in the report, since an item waiting on a dependency that does not exist is never eligible for `/vibe:auto`. When uncertain, omit the field. References: every file path, `path:line`, test name or other identifier the entry gives goes into the item verbatim — in the description, or under `## Notes` when the description has no room for it — never folded into a summary ("several billing files"): the item is all a later `/vibe:feature` or `/vibe:fix` starts from, and the build workflow recognizes a test failure as already tracked by the test names the item carries.

## Step 8 — Write the file

```markdown
---
status: todo
depends_on: [003, 005]   # only when dependencies were found; omit the line otherwise
---
# [Title]

## Description
[What needs to be built and why — 1–3 short, plain sentences]

## Acceptance Criteria
- [ ] [Criterion 1]
- [ ] [Criterion 2]

## Notes
[Constraints, technical context, open questions — or "None."]
```

## Step 9 — Commit

Single item: `chore: add backlog item NNN - [Title]`. Batch: one commit `chore: add N backlog items`, titles listed in the body.

## Step 10 — Report

Short and plain. Single: file, title, number of criteria, commit, and the next step (`/vibe:feature NNN`, or `/vibe:fix NNN` for a bug). Batch: a table `# | File | Title | Criteria`, the total, the commit, and the same next step.

In a hub repo (a `repos.md` at the repo root) an item is a workspace decision, not implementable work, and `/vibe:feature` and `/vibe:fix` refuse it: give no next step, and say instead that the item is handled by hand and that `/vibe:next-task`, run from the workspace root, picks the work in the sibling repos.
