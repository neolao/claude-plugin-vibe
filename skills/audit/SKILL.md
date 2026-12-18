---
name: audit
description: Audit an existing codebase — runs the active review agents on the whole repo (or a path), has the findings classified, reports them by level, then turns the ones you pick into backlog items; fixes nothing. For taking over a project or a periodic health check
argument-hint: "[optional: a path to restrict the audit; empty audits the whole codebase]"
version: 1.5.0
model: claude-sonnet-5-5
---

# /vibe:audit — Codebase Audit

`feature` and `fix` only review their own diff: debt already in the code stays invisible. Audit the whole codebase (or a path), report what holds, and queue the work as backlog items. Detect and plan only: no code is modified, nothing is written before the user validates.

Everything said to the user is written in the language the conversation is being conducted in — never a fixed one.

## Step 1 — Scope

`$ARGUMENTS` is a path, or empty for the full codebase. A path that does not exist: say so and stop. No `CLAUDE.md` with a `## Review agents` table: tell the user to run `/vibe:init` first and stop.

## Step 2 — Review

Invoke `vibe:review` with the scope (no `mode: internal` line). It runs the agents the `CLAUDE.md` table activates, in parallel; the opt-in ones (`review-alternative-design`, the dynamic mode of `review-web-security`) run only if the table already marks them (`✅`, `✅ (dynamic)`). Before launching, tell the user which agents run, since the cost grows with the codebase.

Keep its `REVIEW flipped rows` for Step 6.

No finding under `## REVIEW findings`: say so, naming the agents that ran, then what the audit did not look at, as the end of Step 4 lists it — a clean result from two agents out of twenty is not a clean codebase. Then go straight to Step 6: there is nothing to classify, rewrite or queue.

A brick — `vibe:review` here, the classifier in Step 3 — that errors, times out or returns none of its headings is launched once more. A second failure ends the audit: name the brick that failed and go to Step 6, whose block then reads `🔎 Audit — stopped: <brick> failed twice` in place of the counts. A failed brick is never read as "no finding", and unclassified findings are never shown as the report.

## Step 3 — Classify

Launch `vibe:findings-classifier` with every raw finding, the type of deliverable "code", the working directory, and as the request: "no request — judge each finding against the project's `CLAUDE.md` conventions and its `.vibe/` map".

Its `DOUBTS` are asked to the user, one question each with the recommended option; each answer reclassifies the finding it was about.

## Step 4 — Report

Present the kept findings by level (high, then medium), grouped by theme (architecture, security, robustness, tests, hygiene…), each with `path:line`, its consequence and a fix direction. Low findings come last, as a short list. Add the counts: kept, dropped, merged. End with what the audit did not look at, so that silence is not read as a clean bill: the rows of the agent table that are off, and what `vibe:review` excludes from every agent (the list of its Step 2). An agent that ran and raised nothing is covered: it is not listed there.

Before showing it, invoke `vibe:rewrite` with `mode: direct` on its first line, "Reader: the Product Owner, who does not read code and picks which findings become backlog items" on the second, then the report. Its rewritten text is the report, every `path:line` kept as written, followed by its closing block. Its questions to the author are yours to answer from the findings, never the user's: leave its "Questions to the author" list out of what you show, and where a finding settles one, restore the missing link in that passage with the finding's own words.

## Step 5 — Backlog

Propose backlog items for the high and medium findings, **grouped by cause** — several findings with one fix are one item. Low findings never become items. No high or medium finding kept: say that nothing is worth an item and go to Step 6. The user picks which to create, and can edit titles.

Nothing picked: write nothing. Otherwise invoke `vibe:backlog` with one line per picked item: its title as the user left it, then the cause, the `path:line` of every finding it groups and the fix direction. `vibe:backlog` builds each item from its line alone (it numbers, writes and commits them): a line that carries only a title gives an item that no longer says where the defect is.

## Step 6 — Close

If `vibe:review` flipped rows of the `CLAUDE.md` agent table, list them and commit `CLAUDE.md` alone: `chore: update review agents table`.

End with:

```
---
🔎 Audit — <n> finding(s) kept (<high> high, <medium> medium, <low> low), <m> backlog item(s) created
---
```
