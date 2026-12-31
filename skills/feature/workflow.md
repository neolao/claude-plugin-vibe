# Implementation workflow — shared by /vibe:feature and /vibe:fix

Both skills follow this workflow. Each SKILL.md defines only what differs: its Step 1 analysis, the content of its plan, its task labels, what its first test proves, its CHANGELOG section, its commit prefix, and its report. "The brief" below means the feature brief or the bug report; "the prefix" means `feat:` or `fix:`; "the entry" means `feature` or `fix`.

The user is a Product Owner. They see the plan, the questions no source answers, and the final report. They never see a finding, an agent name or a file name: findings drive fixes inside the loop below.

## Standing rule — never end a turn with uncommitted files

If the skill stops before its Commit step — plan rejected, clarifying question, escalation, any early exit — and files were created or modified, commit them before yielding: `wip: [short description]`, flagged in the final message. The prefix is reserved for the Commit step, when tests are green.

## Standing rule — a small change runs the whole workflow

The size of the change never shortens this workflow: a one-function brief still goes through framing, the delegated Red → green, the Internal review and the Final checks. Skip only a step whose own condition below says so (no `.vibe/`, no managed sections, no backlog item), and name that condition in the report.

## Autonomous mode (`--auto`)

If `$ARGUMENTS` ends with ` --auto`: strip it, run in autonomous mode, and use the remaining text as `$ARGUMENTS`. `/vibe:auto` sets this flag on every item; a user can set it by hand.

There is no one to answer a question: every gate resolves itself and the run ends with a machine-readable verdict. Framing, TDD, expert consultation, runtime verification, the review loop, CHANGELOG, docs, sync, commits, the usage report and backlog closing are unchanged; the debrief is skipped.

| Gate | Normal behavior | Autonomous resolution |
|---|---|---|
| Terminology ambiguous | ask | pick the closest glossary sense, record it as an assumption |
| Duplicate found _(feature)_ | confirmation | verdict `blocked — possible duplicate of NNN` |
| Framing round (`vibe:clarify` asks, a classifier doubt, an implementer doubt) | asked as `vibe:clarify` asks a round (its Step 3: through `AskUserQuestion`), the user answers | take each question's recommended answer (`➡️`), record it as an assumption; write an ADR if the choice is structural |
| Framing ends with `partial — spike: <question>` | ask "proceed on an assumption, or stop here?" | verdict `blocked — spike needed: <question>` |
| Framing ends with `partial — <open points>` or `abandoned` | ask "continue with what is settled, or stop here?" | continue: the open points become assumptions; `abandoned` in round 1 keeps the brief as the request, in a later round keeps the previous round's decisions |
| Design challenge _(feature)_: the brief contradicts an established pattern | challenge the approach | follow the established pattern, record it as an assumption |
| An expert's answer during implementation would reopen the approved plan | escalate to the user | keep the approved plan, record the expert's point in the report's **Skipped** line |
| Oversized scope _(feature)_ | propose a split | no split — a product decision: implement as one item, flag it in the report |
| Unmet dependencies | "continue anyway?" | verdict `blocked — depends on NNN (not done)` |
| Hot spot with a shared cause | ask "treat the cause first, or go on with this change?", the first recommended. First → **set** this item back to `todo` and make it depend on the cleanup (files only), commit, and stop on "`/vibe:feature NNN` treats the cause"; go on → continue | go on with this change, the cleanup waiting in the backlog; say so in the report |
| Broken build | report and stop | verdict `aborted — broken build` |
| Plan approval | wait for explicit approval | plan self-approved; written into the report instead of presented |
| 3 failed attempts (any self-correction loop below) | escalation-log entry, then stop and report | escalation-log entry + `wip:` commit + verdict `blocked — [one-line diagnosis]` |
| Pre-existing test failures | ask "track them in the backlog?" | create the backlog item via `vibe:backlog` without asking: pass one fully specified description of a single item (actor, action, observable outcome, the failing test names) so it neither offers a split nor asks for clarification; if it asks anyway, answer "one item, as described" and record that as an assumption |
| Scope drift | ask "widen the plan to cover this, or drop it and stay in scope?" | stay in scope, record the dropped action in the report's **Skipped** line |
| Conflict between two plan requirements | different priorities → the higher wins silently and the arbitration is reported; same priority → ask which prevails | pick the reading closest to the brief, record it as an assumption |

When a gate ends the run early on a backlog item: verdict `blocked` → **block** it with the one-line reason; verdict `aborted` → the item is fine, **set** its **status** back to `todo`. Then commit (standing rule).

The final report ends with exactly one of these lines, nothing after it — the usage report's two closing lines come **before** it:

```
AUTO-RESULT: done
AUTO-RESULT: blocked — [short reason]
AUTO-RESULT: aborted — [short reason]
```

`done` = shipped and closed. `blocked` = this item is a dead end, the caller may move on. `aborted` = the environment is unusable, the caller must stop.

## Escalation log

When a self-correction loop exhausts its 3 attempts, append an entry to `.vibe/escalations.md` (create if absent, append-only) **before** escalating, so the diagnosis survives the session. One short sentence per field:

```markdown
## [YYYY-MM-DD] /vibe:<skill> — [short title of the blocker]
**Context:** [what was being attempted]
**Attempts:** [summary of the 3 attempts]
**Diagnosis:** [the precise cause / blocker]
**Status:** open
```

The only permitted later mutation: `Status:` → `resolved (YYYY-MM-DD)` when later work resolves it. Each entry counts `incr escalations`.

## Usage report

Before the first step, invoke the `vibe:usage-report` skill with `init <entry> <full model id of the session> <yes|no>` (`yes` when the brief is a backlog reference). A model id with a bracketed suffix is passed without it (`claude-opus-4-7[1m]` → `claude-opus-4-7`): the script refuses the brackets. From then on, count each event through its script the moment it happens — a brick called (every skill or agent launched below: `brick <name>` for a `vibe:*` one, `brick project-brick` for any other, such as the `run` skill), a question put to the user (`incr questions`), the counters named in the steps below. `write` closes every run, whatever its end: the Report step, an escalation, a `blocked`/`aborted` verdict, a rejected plan, a stop on a spike. `init` is called once Backlog resolution has succeeded. Without Bash, or on a refused call, skip the report and say so in one line: the work does not depend on it.

## Backlog resolution

If the **entire** `$ARGUMENTS` matches `^#?\d+(-[\w-]+)?$` (`3`, `003`, `#12`, `003-oauth`), it is a backlog reference. The project's backlog lives in files or on a GitHub board: read `skills/backlog/storage.md` (the `backlog` skill's directory, beside this one), which defines the operations written in **bold** here and in the steps below.

First, if the repo root holds a `repos.md` (a hub repo): stop and report "This is a hub repo: its backlog items are Product Owner decisions about the workspace, not implementable work. Run `/vibe:next-task` to pick work in a sibling repo." — in `--auto`, verdict `aborted — hub repo items are not implementable`; the item is left untouched.

1. **Read** the item. If absent: stop and report "No backlog item `NNN` found in [`.vibe/backlog/`, or the board's URL]. Run `/vibe:backlog` to list existing items.", with the script's reason on a board. An item whose `author` is `outside`: in `--auto`, verdict `aborted — item written by someone outside the project`, the item left untouched; otherwise say so when presenting the plan.
2. The brief is the item's title (first `# ` heading), `## Description`, and `## Acceptance Criteria`.
3. If the item depends on others, check that each is `done`. Unless all are: list the blocking items (number, title, status) and ask "Some dependencies are not finished yet. Do you want to continue anyway?" — proceed only on explicit confirmation.
4. **Set** its **status** to `in_progress` (from `todo` or `blocked` — a blocked item is back in play; its `## Blocked` section stays as history). Keep its number and its path for the next steps.

Otherwise `$ARGUMENTS` is the free-form brief.

## Context to read

`CLAUDE.md` (conventions, definition of done, test location and commands), `.vibe/index.md` and the relevant `.vibe/modules/*.md`, `.vibe/glossary.md`, `.vibe/escalations.md` (is an `open` entry about the area you will touch?), then the relevant source files.

**Terminology:** if the brief uses a synonym of a glossary term, or a term ambiguous between glossary concepts, settle it with the user before planning ("The term X is not in the glossary, did you mean Y?"). A new term that is not obviously technical is not blocking: the sync step will add it if the code introduces it; mention it in the report.

## Baseline check

Before planning: record the baseline commit (`git rev-parse HEAD`) in your working notes — the review scope is measured from it; then run the test suite and record pass/fail counts — failures are **pre-existing**, listed in the plan's assumptions, not fixed now (unless one of them is the reported bug). If there is a build step, run it: a failing build is a blocker, report it and stop. If there is a run/dev command, start it for a few seconds to check it does not crash on startup. If the change can alter the cost of a hot path (see "Measured performance"), measure that cost now, before any code is written.

## Hot spots

A review reads one change; it cannot see that the same place is being patched for the tenth time. The history can. Right after the baseline, take the source files the change will probably touch (tests, manifests, generated files and changelogs left out) and count the fixes each received:

```
git log --since="90 days ago" --format= --name-only -E --grep='^fix(\([^)]*\))?!?:' -- <files> | grep . | sort | uniq -c | sort -rn
```

A project whose commits name a fix another way (`git log --format=%s` shows it): adapt the pattern. A file fixed **5 times or more** is a hot spot; hot spots corrected by the same commits are one area, judged once. None: go on, say nothing.

**Already judged** → go on, say nothing. A decision file names the area (`Hot spot: <path>` in its context), and one of these holds: its cleanup item is still active; its cleanup is `done` and the area received fewer than 5 fixes since; it found no shared cause less than 30 days ago.

**This run is the cleanup of that area** → no gate, no new item: its fixes grouped by cause go to the framing. See "A cleanup item" below.

Otherwise, read the subjects of its fixes and the diffs of those that look alike, not all of them, and look for one cause behind several: a state copied and refreshed by hand, a rule written in several places, a function everything passes through.
- **A shared cause** → ask `vibe:expert-architecture` for its scored ways of treating it (it counts toward the 3-expert cap), create the cleanup item, then the "Hot spot with a shared cause" gate. Tell the user in plain words how many corrections the area received, what they have in common, what treating it costs and brings.
- **No shared cause** (a file that is busy because the product is) → nothing to ask, nothing to create.

Either way, record the verdict in one decision file (the template is in the `feature` skill's Step 2) whose context names `Hot spot: <path>` for each file of the area. No `.vibe/`: write no file, give the verdict in the report. The item and the decision file ship with this run's commit; neither is part of the change the review judges.

**A cleanup item** is created through `vibe:backlog` with the cause, the fixes that prove it, the approach, and as criteria that no behaviour changes and that this family of defects can no longer be written. With files, add its number to the `depends_on` of the `todo` items of the same area, defects excepted; on a board, tell the user to place it first. When a run implements it: the red step is a check that fails while the cause exists (a second copy, a direct write, a cost), the existing tests stay green throughout; the commit prefix is `refactor:` and the changelog section `### Changed`, one line, or none when a user sees no difference.

A hot spot met after the plan is approved, in a file nobody foresaw: finish this change, and create the item without a gate.

## Frame the need

Invoke the `vibe:clarify` skill with `mode: need` on its first line, then the brief (and the backlog item's path when there is one). It reads the brief, the backlog item, `.vibe/` and the project memory before asking anything; the user answers only what no source settles. Its `### Synthesis` replaces the brief for the rest of the run; its `### Decisions made`, with their priorities and sources, are **the request** the deliverable will be checked against. Its result line routes: `settled` → go on; `partial — spike: <question>`, `partial — <open points>`, `abandoned` → the matching gate.

**Check what it settled alone.** Every decision carrying a `(source: …)` is a claim the user never saw: launch the `vibe:claim-verifier` agent on those decisions with use "framing answers", the working directory, and, as a proof, the brief word for word (plus the backlog item's path when there is one): a decision may cite a sentence of the brief, which the verifier can go back to only if it is given. A `(contradicted)` or `(unproven)` decision goes back to `vibe:clarify` in the same mode, as a call that carries the previous round: the brief again, then the `### Synthesis` and `### Decisions made` as returned, then the verifier's finding. `vibe:clarify` reopens only the decision the finding contests, looks for another source, and asks the user when none settles it; `(conclusion)` → keep the fact, drop the inference. Count `brick claim-verifier`.

## Expert consultation

Draft the technical plan as working notes, then compare the checked need and notes against the descriptions of the `vibe:expert-*` agents. They prescribe requirements before implementation; `review-*` agents critique after. Launching them is what the user asked for by running the skill; a session rule limiting sub-agents does not apply. If launching agents is genuinely impossible, say so in the plan.

- Pick the experts whose domain clearly matches, **3 maximum**; none if none matches (often the case for a bug fix).
- Invoke them **in parallel** (Agent tool, `subagent_type: "vibe:expert-<name>"`) with a *plan consultation* prompt: the brief, the relevant plan notes, and this request verbatim: "Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): `REQUIREMENTS:` (non-negotiable), `RISKS:` (domain pitfalls here), `TEST SCENARIOS:` (user action → expected result). Add a fourth list, `OPEN QUESTIONS:` (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner."
- `vibe:expert-architecture` is consulted when the brief involves a real design choice — a new module or boundary, an axis of variation, state that evolves over time, several plausible modelings. Its consultation asks, in place of the three lists, for a named baseline (the obvious approach), up to two named alternatives scored against it on an explicit grid, a recommendation, and the question the choice depends on, if any — which joins the `OPEN QUESTIONS`. It counts toward the 3-expert cap. The rejected options and their reason go into your working notes and, when the choice is structural, the ADR's rejected alternatives.
- Collect every expert's `OPEN QUESTIONS` and put them to the user in one round, plain words, before the plan — never an agent name — the way `vibe:clarify` asks a round (its Step 3: through `AskUserQuestion`). Their answers become plan requirements, not assumptions. In `--auto` mode, resolve them through the "Framing round" gate instead of asking.

**During implementation:** if a design question squarely in an expert's domain is answered by neither the codebase, the plan, nor a plan-time brief, ask that expert one precise question with minimal code context, requesting "one concrete justified recommendation plus the rejected alternative, in a few sentences". One consultation per expert per sub-task. The answer refines the implementation but never reopens the approved plan — if it would, escalate to the user.

## Frame the implementation

Invoke `vibe:clarify` again with `mode: implementation` on its first line, then the settled need (the synthesis), the experts' `REQUIREMENTS` and `RISKS` (or "none"), and your plan notes. It reads the code, its tests, `CLAUDE.md` and `.vibe/modules/` before asking anything; a technical question reaches the user only when no source and no expert settles it, and it is phrased for a Product Owner. Fold its decisions into the plan: approach, files to touch, test strategy, runtime verification command. Each decision keeps its source for the plan's working notes. Its result line routes like the need's, and its self-sourced decisions are checked the same way; what stands in for the brief, for the verifier and for a call back to `vibe:clarify`, is what this framing received: the settled need and the experts' lists.

## Presenting the plan

Present the plan and **wait for explicit approval** before writing any code. The user is a Product Owner: short sentences, plain words, and **never a file, class, function, variable, or module name**. Cover the points the skill lists, plus assumptions (including pre-existing test failures, without technical detail) and, if experts were consulted, their domains in plain words ("UX", "API", "data") — never agent names or raw output. Technical details (files, test strategy, runtime verification command) stay in your working notes. If the user asks for changes, update and present again.

## Scope drift

From approval on, before any action no approved plan item covers — a file not planned, a new dependency, an unrequested refactor, a change of approach — pause and check it against the approved plan, systematically, not only when a doubt arises. Resolve it through the "Scope drift" gate: widen the plan or drop the action. A detail you can decide within the approved plan is not drift: decide it and mention it. When two plan requirements conflict, the "Conflict between two plan requirements" gate applies; the priorities of the framing decisions (`🔒 MUST` > `⚖️ SHOULD` > `✨ NICE`) are the arbitration reference.

## Task list

Once the plan is approved, invoke the `vibe:tasks` skill once with the skill's task list, subjects ≤ 30 chars, chained with `blockedBy` in the order given. Per development sub-task: `Red → green` → `Runtime smoke` → `Refactor + lint`; then `Internal review` → `Final checks` → `Update CHANGELOG.md` → `Update docs` → `Sync .vibe/` → `Commit` → `Write report`, plus `Update backlog status` when the brief came from a backlog item. `vibe:tasks` governs how each task is marked as the steps below progress, and how the list is rebuilt when the review loop goes back (its "Going back" section).

## Red → green — delegated

Each sub-task's tests and code are written by the `vibe:task-implementer` agent (Agent tool, `subagent_type: "vibe:task-implementer"`, `run_in_background: false`), out of your context: your context stays short and the task list stays in front of you. Count `brick task-implementer`. Its prompt contains the sub-task (subject, description, completion criterion, the tests the skill specifies), the settled framing (the need's synthesis and decisions, the implementation's decisions, the files to touch), the project's conventions (`CLAUDE.md`) and test command, the Red and Green rule blocks below (four paragraphs) **quoted verbatim**, and the grids the Internal review will judge the code on: for each review agent active on the project (the `## Review agents` table in `CLAUDE.md`, or `vibe:review`'s defaults without one), its checklist from `${CLAUDE_PLUGIN_ROOT}/agents/<name>.md` condensed to a few lines — read them once per run and reuse the summary. Add the user's global rules (`~/.claude/rules/*.md`, those `/vibe:learn` writes), read and quoted as they are: a sub-agent does not necessarily receive them by itself. On a correction round, add the findings to handle with their level.

Its `## IMPLEMENTATION report` is a claim, not a proof: re-run the test command yourself once and compare with the last entry of its **Commands run**. A report whose commands do not show a failing run before a passing one is a red step skipped: re-launch with that remark. Its **Doubts** go through the "Framing round" gate, then re-launch with the answers — that re-launch does not count below. **Attempts are yours alone**: three launches on the same sub-task in the same round without a green, sourced report → the "3 failed attempts" gate. The count restarts with each round. The red and green rules it must apply:

**Red — tests first.** Create or update the test file and write the tests the skill specifies. Run them and confirm they **fail** — a test that passes before implementation is wrong. Test names describe behaviour ("returns 404 when user does not exist"), not implementation.

**No tautological tests.** A test a wrong implementation would still pass is worse than none. Reject: an expected value derived with the same computation as the code under test (pin an independently derived value); trivially true assertions (`expect(true).toBe(true)`, a mock returning what it was configured to return); mocks so pervasive that only the mock call is asserted; assertions unrelated to the behaviour claimed ("didn't throw" when the risk is a wrong value). Failing before implementation is not sufficient proof: ask of each test "could a subtly wrong implementation still pass this?" and rewrite the assertion if yes.

**Green — implement.** Write the minimum change that makes the tests pass without breaking existing ones; run the full suite after each meaningful change.

**Smallest complete change.** Before writing, list every place the change must reach: callers, tests, fixtures, config, exports. Then take the first option that fully works: already in this codebase (use it the way the surrounding code does) → standard library or platform feature → installed dependency → minimum new code. Never add a dependency for a few lines. No abstraction, option or "for later" code nobody asked for. Code you move or merge keeps its validation and error handling. A shortcut with a known limit gets a one-line comment `shortcut: <limit>, <when to upgrade>`. Minimal never means skipping tests, validation at trust boundaries, error handling or security. If tests fail: diagnose, fix the code (not the tests, unless a test was wrong), re-run; if they still fail, report the failure as it stands.

## Runtime verification — assume it is broken

Green tests are not proof. Invoke the `run` skill (Skill tool, `skill: "run"`) to launch and drive the app and observe the real behaviour, giving it the verification scenario from the plan, the acceptance criteria or expected behaviour, and at least one edge case or error path to trigger for real — not only the nominal path.

If `run` cannot launch the app for missing configuration (env var, config file, secret): create a minimal stub (`.env.test` with placeholders, a stub config) and re-invoke it. If the behaviour is wrong or the app cannot be launched: diagnose, fix the code (not the stub, unless the stub was wrong), re-invoke — 3 attempts total, then the "3 failed attempts" gate with `run`'s exact findings. Do not complete the task until `run` confirms correct behaviour.

**Measured performance.** It applies when the change can alter the cost of a path that is hot (a loop run per frame or per tick, a request served in volume, a batch over data that grows), or when speed is its reason; a field added to a response is not a case. Measure with the command used at the baseline, and give both figures in the report: no gain is claimed without them. The path also needs an automated check that fails when it gets clearly slower, part of the plan like any other test: use the project's, or add one if it has none. Prefer a cost that is counted (allocations, queries, calls, bytes) to elapsed time, which changes with the machine; where only time tells, compare with a reference measured in the same run, with a wide margin. Prove the check once: slow the path on purpose, see it fail, take the slowdown out.

## Refactor and lint

Remove dead code, unused imports, and debug artifacts; run the lint command and fix issues; re-run the tests, the runtime smoke, and the build command if the Baseline check found one — a regression here is fixed before the task completes. These fixes are yours, in your context: small and local. One that changes the approach or the behaviour goes back through the implementer instead. A failing build is treated exactly like a failing test: diagnose, fix the code, re-run — up to 3 attempts, then the "3 failed attempts" gate. The task cannot reach Commit on a broken build. If more sub-tasks remain, return to Red for the next one.

## Internal review

Once every sub-task is green, review the change before shipping it. The scope is every file changed since the baseline commit (`git diff --name-only <baseline>` plus untracked files), whatever `wip:` commits happened since.

**Collect.** Launch in one message:
- the `vibe:review` skill (Skill tool) with `mode: internal` on its first line, then the scope, one file per line: it runs the active review agents and returns their raw findings under `## REVIEW findings`;
- the `vibe:requirements-reviewer` agent (Agent tool, `subagent_type: "vibe:requirements-reviewer"`) with the request (the need's `### Decisions made`, quoted verbatim, and the backlog item's acceptance criteria when there is one), the scope, and "code against its brief".

Count `incr findings.raised <n>` with the total. A brick that errors, times out or returns no parseable heading is launched once more; a second failure is an escalation-log entry and the "3 failed attempts" gate — never "no findings".

**Classify.** Launch the `vibe:findings-classifier` agent with every raw finding as returned, not reworded or condensed (each block of `vibe:review` under its `AGENT:` line, each bullet of the requirements reviewer under its name), the same request, "code" as the type of deliverable, and the working directory. Count `findings.dropped`, `findings.merged`, `findings.high`, `findings.medium`, `findings.low` from its output. Its `DOUBTS` go through the "Framing round" gate; each answer reclassifies the finding it was about. The same relaunch rule applies to a failed classifier.

**Route.** Read `## CLASSIFIED findings` from the top:
- a `high` or `medium` finding in the `need` space → the need was misread or incomplete: go back to **Frame the need**. Count `incr returns.need`.
- otherwise, a `high` or `medium` finding in the `implementation` space → go back to **Frame the implementation**. Count `incr returns.implementation`.
- only `low` findings left → the loop ends. Low findings are not fixed in this run; their count goes to the usage report, not to the user.

**New round.** A return opens round `n+1`: apply `vibe:tasks`' "Going back" and count `incr rounds`. The framing is re-run **on top of the previous one**: its prompt carries the previous `### Synthesis` and `### Decisions made` (priorities and sources included), the expert lists for the implementation mode, then "Round <n>: <the finding and its consequence>"; it returns the full merged set, which becomes the request. Then redo what changed: for the need, the implementation framing and the plan; for both, Red → green through `vibe:task-implementer` with the findings and their level, then Runtime → Refactor for the affected sub-tasks, then this review again. Count one `incr fixes` per finding corrected.

The loop has no fixed cap — the result is judged, not the number of rounds. A finding that comes back after the round meant to fix it — same place and same cause, whatever its wording or space — is a failed attempt; three on the same finding → the "3 failed attempts" gate. In `--auto` mode a finding can only be fixed or escalated, never set aside.

## Final checks

Draft the report the skill lists, complete with the workflow's own lines (**Skipped**, **Problems seen and left**, **Pre-existing failures**, see Report) and without any finding, agent name or file name. Then launch the `vibe:claim-verifier` agent on the draft with the proofs: the test and lint commands run and their output, the `run` skill's findings, the changed files. Use: "report of a run".
- `(unproven)` or `(contradicted)` about the run itself (tests, lint, build, runtime) → re-run the command and write what it actually says. If the result is now a failure, fix it as in Refactor and lint, then re-draft.
- `(contradicted)` about what the code does → a finding: classify and route it as in Internal review; the loop then comes back here.
- `(unproven)` about what the code does → nothing shows the behaviour the draft claims: remove the claim. When the request demands that behaviour, it is a finding instead, classified and routed the same way.
- `(conclusion)` → remove the conclusion, keep the fact.

Then invoke the `vibe:rewrite` skill with `mode: direct` on its first line, "Reader: the Product Owner, who does not read code" on the second, then the corrected draft. Of its output, **the rewritten text is the report**; its questions to the author are yours to answer — fix the draft and invoke it once more, or leave the passage as it was; its closing block is kept for the Report step.

## CHANGELOG

Add one line under `## [Unreleased]` > the skill's section, written for the end user ("Users can now export reports as CSV", not "Added exportToCsv()"); never name a function, file, or identifier in it, not even in backticks. Create the file with the Keep a Changelog header, the `[Unreleased]` heading, or the section, whichever is missing.

## Docs

If the skill's docs condition holds **and** `README.md` contains `vibe:` managed section markers: invoke the `vibe:docs` skill. Otherwise skip, with one line of explanation in the report (a README without markers is set up by running `/vibe:docs` once).

What `vibe:docs` wrote is read by the project's end users and was seen by no review: launch the `vibe:claim-verifier` agent on the sections it changed (`git diff` of `README.md` and `docs/` since the baseline), with use "documentation against the code" and the working directory. Count `brick claim-verifier`. Each `(unproven)` or `(contradicted)` claim is rewritten to what the code shows, or removed when nothing shows it; `(conclusion)` → keep the fact, drop the inference. These fixes touch the docs only: one that would need the code to change is a finding, classified and routed as in Internal review.

## Sync

If `.vibe/` exists: invoke the `vibe:sync` skill — it detects changed files via git and updates only the affected modules. Otherwise skip. Include `CLAUDE.md` if the review flipped a row of its agent table.

## Commit

Stage only the files this run wrote, edited or removed (never `.env` or secrets) — never the rest of a dirty tree, which is the user's work in progress — and commit `<prefix> [changelog entry text, written for a developer]`.

If the brief came from a backlog item: **close** it — with files, in a second commit `chore: close backlog item NNN`; with a GitHub board, no second commit, and the first one ends its body with `Fixes #NNN`. Nothing changes the code after this step: Final checks ran before it.

## Report

The report is the text Final checks returned. The skill lists its points; the workflow adds:
- **Skipped:** one line naming the features, options or abstractions deliberately left out, if any.
- **Problems seen and left:** a weakness whose consequence you observed during the run (a slowness measured, a workaround you had to write) and did not treat is never only written in a doc, a comment or this report. Before drafting, check the active backlog and create the item through `vibe:backlog` if none covers it, one per run at most in `--auto`; name it here. A finding of the review is not one: low findings stay where the review leaves them.
- **Pre-existing failures:** if the baseline recorded any (beyond the reported bug itself), check the active backlog for an item already covering them (compare against the failing test names). If found, say "already tracked by backlog item NNN"; otherwise end with "N tests were already failing before this work — do you want me to log them to the backlog?" and, on confirmation, invoke `vibe:backlog` with a one-line description listing them.

Never a finding, an agent name or a file name: what the review found is what the code now does.

After the report come, in this order: the `🗒` line or lines `vibe:learn` handed back when the user confirmed or declined a global rule during the run (an early stop carries them the same way, before the usage report's lines), then `vibe:rewrite`'s closing block, then `vibe:usage-report` `write` and its two closing lines, then — in `--auto` — the `AUTO-RESULT:` line as the very last line, or — otherwise — the `vibe:debrief` skill.
