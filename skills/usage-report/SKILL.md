---
name: usage-report
description: "Usage report of a vibe workflow: counts, while the work runs, the bricks called, the loop rounds, the findings, the questions asked to the user and the fixes, then writes these statistics to `.vibe/usage-reports/` in the project at the end. Invoked by `vibe:feature` and `vibe:fix` through their shared workflow, at the start of the work and at the end. Never triggered by a user request."
argument-hint: "init <entry> <model> <backlog: yes|no> | write"
user-invocable: false
version: 1.5.0
model: claude-sonnet-5-5
---

# vibe:usage-report — Usage Report

## Golden rule
The report holds statistics only. Never code, a file path, a ticket, a backlog item title, the name of an agent or skill the plugin does not ship, or free text: it must be shareable with the plugin's maintainers without exposing anything of the project.

## The script
Every operation goes through `scripts/usage-report.sh`. Its absolute path is the "Base directory for this skill" line shown at the top of this skill, followed by `/scripts/usage-report.sh`. Always run it with `sh`, writing in full in every call the path of the script and the path of the counters: never a shell variable (`R=… ; C=…`), which an allow rule `Bash(sh */skills/usage-report/scripts/usage-report.sh:*)` would not recognize. Several events counted at once are chained with `&&`, each call with its two paths written in full. The counters live in `<scratchpad>/usage-report.tsv` (the scratchpad your system prompt indicates).

```
sh <base>/scripts/usage-report.sh <counters> init <entry> <model> <yes|no>
sh <base>/scripts/usage-report.sh <counters> incr <key> [n]
sh <base>/scripts/usage-report.sh <counters> brick <name>
sh <base>/scripts/usage-report.sh <counters> show
sh <base>/scripts/usage-report.sh <counters> write <project root>
```

The script refuses (exit 1, `refused: …`) an unknown entry or counter, a model id outside lowercase letters, digits, dots and dashes, a brick name outside lowercase letters, digits and dashes; it exits 2 on a malformed call (an argument missing, a backlog flag other than `yes` or `no`, a count that is not a number) or when it cannot write. Only the plugin's own bricks keep their name in the report: spell each exactly as the agent or skill is named (`task-implementer`, `review-naming`). Any other brick — an agent or skill of the project, of another plugin, a built-in agent — is counted with `brick project-brick`, never under its own name, which can describe the project. The script files under `project-brick` every name it does not find in the plugin and says so in its output (`ok brick.project-brick = 1 (<name> is not a brick of the plugin)`): on a plugin brick, that output means a typo. A refusal signals an error on your side: never work around it by editing the counters by hand. One refusal is not yours: `write` on a project that has no `.vibe/` directory. Such a project gets no report: never create `.vibe/` for it. Without Bash, or if the call fails, skip the report and say so in one line: the work itself does not depend on it.

`init` overwrites a counters file left by a run that stopped early; `write` removes the counters once the report is on disk. One `init`, one `write` per run.

## At the start: `init`
The workflow calls `init` before its first step, with its entry (`feature` or `fix`), the full model id of the session, and `yes` when the brief came from a backlog item, `no` otherwise. A model id that carries a bracketed suffix is passed without it (`claude-opus-4-7[1m]` → `claude-opus-4-7`): unquoted, the shell reads the brackets as a pattern and the call fails; quoted, the script refuses them. Either way the run would leave no report.

## During the work: `incr` and `brick`
Each event is counted when it happens, not reconstructed at the end: the session is long and context gets lost.

| Event | Call |
|---|---|
| A brick is called (agent or skill) | `brick <name>`, without the `vibe:` prefix; `brick project-brick` when it is not the plugin's |
| A loop round starts (a return to a framing) | `incr rounds` |
| A question is asked to the user | `incr questions` (one per question, even when grouped in one call) |
| The review agents raise findings | `incr findings.raised <n>` |
| The classifier drops some, merges some | `incr findings.dropped <n>`, `incr findings.merged <n>` |
| Kept findings, per level | `incr findings.high <n>`, `incr findings.medium <n>`, `incr findings.low <n>` |
| A finding sends the loop back to the need, to the implementation | `incr returns.need`, `incr returns.implementation` |
| A finding is corrected (one per finding, in a correction round) | `incr fixes` |
| A self-correction loop exhausts its attempts | `incr escalations` |

## At the end: `write`
At every end of the run — the report, an escalation, an early stop:
1. `write <project root>`: the script creates `.vibe/usage-reports/<timestamp>-<entry>.md`, prints its path and removes the counters. The directory carries its own `.gitignore`, so a report never enters the project's history.
2. Close with one line: `📊 Report — <path>`, followed by: "Local only. Share it with the plugin's maintainers if you want it to feed the evals." In `--auto`, both lines come before the `AUTO-RESULT:` line, which stays last.

When the report was skipped or `write` was refused, no `📊` line: the one line saying so takes the place of both, before the `AUTO-RESULT:` line in `--auto`.
