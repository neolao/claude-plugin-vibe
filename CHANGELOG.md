# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- The backlog can live on a GitHub Projects board instead of files: name the board in the project's `CLAUDE.md`, and every command works with its issues, in the order you give them on the board. Files stay the default. An issue written by someone outside the project is never picked by an unattended run.

- Every feature and fix now looks at how often the files it touches were already corrected. When the same place keeps being patched, it looks for the common cause and offers to treat it first; an unattended run queues the cleanup for the next run, ahead of the other work in that area.
- A code change asked in conversation, without a command, now goes through the same checks as `/vibe:feature` and `/vibe:fix`: a project's map says so to Claude at the start of each session, from its next `/vibe:sync`.
- A change to a part of the code that must be fast is measured before and after, and leaves an automated check that fails if it gets clearly slower.
- A weakness noticed along the way and not treated becomes a backlog item instead of a sentence in a document.

### Changed

- The documentation review now reports a README that piles up the detail of every feature, and names the page each part should move to.
- The color-coded agent-panel rows work again: they are now drawn by a mod, as Claude Code 2.1.323 removed the `subagentStatusLine` setting the plugin used.
- The documentation a feature or fix updates is now checked against the code before it ships: a sentence the code does not back is corrected or removed.
- The implementer now writes code knowing the checks the review will apply and your global rules, so fewer review rounds are needed.
- Fewer false alarms from the review: a comment that disagrees with buggy code no longer gets "fixed" to match the bug, names imposed by a framework or an external API are left alone, a value object that checks its own rules is no longer called a mixed responsibility, a long but flat function or a business rule with many cases is no longer flagged for its size alone, and two words for one concept in two separate business areas are no longer flagged.
- The review now catches a half-done migration (old and new ways mixed in one place, or a TODO the change made false) and hidden exits inside expressions.
- The dependency review no longer asks a library to commit a lockfile or to pin its ranges: that convention applies to applications, and Go's `go.mod` is never flagged for it.
- The dependency review audits every manifest of a repository with its own tool (a Python API beside a Node front end, .NET included) and reads a workspace's lockfile at its root instead of asking each member package for one.
- The dependency review now covers a library copied into the tree (a minified jQuery under `static/js/`), which no manifest declares and no audit tool checks.
- The interview no longer asks you to prioritise technical decisions it settled from the code, and decides where each new type lives one by one.
- A "never do X" said in the middle of a feature no longer interrupts it; a rule you already have is not saved twice, and a rule you declined is not offered again in the same session.
- `/vibe:release` re-runs lint and the build after bumping the version: a manifest the bump left failing your formatter is fixed with your own formatter command, and if nothing can fix it the release stops with its edits undone, instead of tagging a version whose CI then fails.

## [3.1.0] - 2026-10-21

### Added

- `/vibe:audit` audits an existing codebase: the active review agents run on the whole repo (or a path you give), the findings are re-checked and classified, and you pick which ones become backlog items, grouped by cause. It fixes nothing and writes nothing before you choose.
- On a project that already has code, `/vibe:init` now offers to run a first audit at the end.

## [3.0.0] - 2026-10-18

### Added

- Each run can now write a usage report — how many bricks were called, loop rounds, questions asked, findings and fixes — as plain statistics under `.vibe/usage-reports/`. The report stays on your machine; sharing it with the plugin's maintainers is your choice — drop it in the repository's `evals/inbox/` and the improvement routine turns it into a test case.
- A workflow that has to go back to an earlier step (a review finding reopens planning) now keeps a clean task list: finished steps stay as the trace of the previous round, stale steps are dropped and announced, and the new round's steps are numbered.
- Each sub-task's tests and code are now written by a dedicated implementer agent, one sub-task at a time, so a long feature keeps the main session's attention on the plan; its report is re-checked before anything moves on, and a point it cannot settle comes back to you as a question.
- Three control agents for the build loop: one re-checks every review finding against the code, drops false positives, merges duplicates and says whether it questions what was asked or how it was done; one checks the result against the request (missing criteria, unrequested additions, breached constraints); one checks that every fact in a report is backed by its source.
- Before building, the need and then the implementation are each framed in their own pass: the interview reads the backlog item, the project notes and the code first, and asks you only what none of them answers; every answer it found itself says where it comes from, and a question that would take research is flagged as such instead of guessed.
- The clarity rewrite has a direct mode for text a workflow is about to show you: it returns the clearer text at once, without a before/after table or a question.

### Changed

- `/vibe:rewrite` is no longer a command: the clarity rewrite runs on the report of every feature and fix.

- Every feature and fix now reviews its own change before shipping: the review agents and a request check run on the change, a classifier re-checks each finding against the code, and the work goes back to the drawing board — to what was asked, or to how it was done — until only minor points remain. You see the result, never the findings.
- The report of a feature or fix is checked before you read it: every claim (tests pass, the change works) is verified against the commands actually run, then the text is made readable.
- `/vibe:review` is no longer a command: the review runs inside every feature and fix. The review-reminder after several changes is gone with it.
- `/vibe:clarify` is no longer a command: the interview runs on its own when a backlog item, a new project or a workspace is too thin, and inside every feature or fix.

### Removed

- `/vibe:verify`: its request check, rigor check and claim check now run inside every feature and fix, on the change and on the report, before you see either.
- `/vibe:report-issue`: eval cases are written by the plugin's maintainers, from the usage reports you choose to share.
- The "from review" mode of `/vibe:backlog`, which read the former review report.

## [2.2.0] - 2026-10-16

### Added

- Six new review dimensions in `/vibe:review`: real correctness bugs (each finding comes with the scenario that triggers it), comment usefulness and concision, the shape of function arguments and data-type fields, hand-maintained coordination (the same rule written twice with nothing to catch a divergence), documentation consistency (contradictions, broken references, vocabulary against the glossary), and an opt-in alternative-design pass that proposes a named pattern only when it measurably beats the code as written.
- A software architecture expert, consulted while planning a feature or fix that involves a real design choice; it names a baseline, scores up to two alternatives on an explicit grid, and surfaces the question the choice depends on.
- `/vibe:consult` asks any of the plugin's experts a precise question outside of feature and fix work.
- `/vibe:challenge` plays devil's advocate on a structuring decision already settled, before it is executed or recorded.
- `/vibe:verify` runs a Definition-of-Done check of any deliverable through three parallel control grids (scope, rigor, finish) and closes with an explicit verdict block.
- `/vibe:rewrite` reworks an existing text for clarity defect by defect, each defect tied to a named rule, with a meaning-preservation check before anything is written.
- `/vibe:debrief` turns a short end-of-task retrospective into durable project memory; `/vibe:learn` turns a correction stated in general terms into a global rule valid in every repository.
- `/vibe:report-issue` captures a misbehaving skill or agent as a regression eval case in the plugin's own repository.

### Changed

- Clarification interviews now record a priority on every settled decision (must / should / nice), keep the decision tree in a file that survives context compaction, and reopen a decision when a later answer contradicts it.
- Features and fixes now stop before an action the approved plan does not cover and ask whether to widen the plan; conflicts between plan requirements are settled by priority.
- Review agents gained the sharper exclusion rules of a per-principle review: fewer false positives on SOLID, DDD, ports & adapters, naming and simplicity.
- Task tracking without the native task system now keeps a structured task file through a small script that enforces the same rules (one task in progress, no skipped transition) instead of a loose checklist.
- Every agent now pins a full model id and an explicit effort level.
- The demo website now shows the twenty review dimensions, the nine experts, the twenty commands, and three new scripted demos (challenge, verify, rewrite).

- `/vibe:feature` and `/vibe:fix` now pick the smallest complete change (reuse existing code, then stdlib, then an installed dependency, then new code) and report what they deliberately left out.

### Fixed

- Task tracking no longer falls back to a scratchpad checklist when the task tools exist but have not been loaded yet in the session.

## [2.1.0] - 2026-09-23

### Changed

- Review and expert agents now default to a lower-cost model, with `review-security` kept on a stronger model for more reliable results (fewer false positives on real vulnerability checks).

### Fixed

- Features, fixes, and releases no longer ship silently on top of a broken build: the project's real build command is checked again right before shipping and right before cutting a release, not just once at the very start of the work.
- Publishing now checks whether the deploy pipeline triggered by the push actually succeeds, and surfaces a failure clearly instead of silently moving on to the next piece of work.
- `/vibe:review`'s dependency check (`review-dependencies`) was never actually scanning dependency manifests like `package.json` — an overly broad exclusion rule for config files had accidentally excluded them too.

## [2.0.0] - 2026-09-06

### Changed

- The plugin's own prompts were cut by half (about 38k to 18k words) with the behaviour differences listed below and nothing else changed: shared rules now live in one place — the feature/fix workflow in `skills/feature/workflow.md`, the review finding contract injected by `/vibe:review` into every agent, the expert consultation format carried by the invoking skill — instead of being copied at every point of use with "keep in sync" notes
- Review agents declare their tools in frontmatter, so being read-only is enforced structurally rather than by a repeated instruction; every agent now reports the same `high`/`medium`/`low` severity scale
- `review-architecture` now also covers ports & adapters for projects that explicitly follow a hexagonal architecture; `review-web-security` gains an opt-in dynamic verification mode against a locally-run instance; `review-simplicity` also reports complexity hotspots (cyclomatic complexity, function length, nesting)
- `/vibe:auto` accepts `--push`: once the run is over, it pushes, releases if the changelog warrants it, and creates a GitHub release when possible. `/vibe:next-task` delegates its auto mode to `/vibe:auto --push` instead of reimplementing the loop, and both share the new internal `vibe:publish` skill
- `/vibe:changelog` only fills `[Unreleased]` from git history; `/vibe:release` cuts the version section itself
- `/vibe:feature` checks for duplicates against active backlog titles and unreleased changelog entries only, instead of scanning every done item, every past version, and every module description
- `/vibe:backlog` lists items in English only; two French strings had survived the previous translation pass
- `expert-ui-ux` now names which actions and information are actually primary for the task instead of listing generic UX concerns, and checks form structure (field grouping, input types, progressive disclosure); `expert-frontend-design`'s hierarchy guidance follows that stated priority instead of judging it on its own, so a secondary action no longer gets the same visual weight as the primary one
- Any `vibe:expert-*` consulted at plan time can now raise open questions when a real product decision in its domain is left undetermined; `/vibe:feature` and `/vibe:fix` ask the user before presenting the plan instead of guessing

### Removed

- The `review-hexagonal`, `review-pentest`, and `review-complexity` agents, absorbed into `review-architecture`, `review-web-security`, and `review-simplicity` respectively (14 review agents instead of 17)
- `/vibe:changelog` no longer accepts a version argument

## [1.15.0] - 2026-09-02

### Added

- New skill `/vibe:clarify` — interviews the user round by round, adapting to the conversation's own language, to settle an under-specified plan, idea, or decision; wired into `/vibe:backlog`, `/vibe:init`, and `/vibe:workspace-init` (first bootstrap only) to trigger automatically when an input is too thin to derive safe acceptance criteria, a project description, or a workspace's vision

### Changed

- All skill definitions now use English exclusively for interactive prompts and report templates — `fix`, `feature`, `backlog`, `init`, and `auto` previously hardcoded French strings for some user-facing dialogue, inconsistent with a plugin meant to run on any project in any language

## [1.14.1] - 2026-08-18

### Fixed

- `/vibe:next-task` could stop and relay a nested skill's own report (from `vibe:feature`, `vibe:fix`, or `vibe:release`) as if it were its final answer, skipping its own remaining steps — observed live: an implementation shipped locally but the push/release step never ran until asked why the site wasn't updated. Now explicit that only its last step talks to the user, and every nested report is intermediate data to carry forward instead

## [1.14.0] - 2026-08-16

### Added

- New expert agent `expert-realtime-rendering`, consulted while planning features/fixes for real-time rendering or game-loop projects — covers frame budget, per-frame allocation discipline, and draw-call batching
- The performance review agent (`review-performance`) now also covers real-time rendering: frame-budget overruns, per-frame allocation churn, and unbatched draw calls, activated for real-time rendering/game-loop projects in addition to API/server projects

## [1.13.0] - 2026-08-10

### Added

- Task and backlog-item transitions now print a compact one-line status marker in chat (`●` starting, `✓` done, `⚠` blocked) instead of prose, across `/vibe:auto`, `/vibe:next-task`, and every skill going through `/vibe:tasks` — keeps a long run skimmable
- Every `/vibe:*` command now writes shorter, plainer text: generated `.vibe/` content (codebase map, glossary, decisions, backlog items) and every end-of-run report use short sentences and simple words instead of dense, run-on prose

### Fixed

- The showcase website's commands table, review-agent list, and dimension counts were out of date (missing `/vibe:workspace-init`/`/vibe:next-task`, the `hexagonal` review agent, a stale "Sixteen dimensions" count); it now also covers the multi-repo workspace capability and the 7 expert agents, previously undocumented there
- The showcase website's `/vibe:auto` description still described the old lowest-first item selection instead of the dependency/priority ranking shipped in a previous release
- The subagent status-line no longer aborts silently if it can't read its input — it now logs a diagnostic instead

## [1.12.1] - 2026-08-10

### Fixed

- `/vibe:auto` no longer auto-picks the lowest-numbered eligible item — it now ranks candidates by how many other same-repo items depend on them, then by defect priority (fix over feature), with the lowest number only as a final tie-break, so the run addresses the most pertinent item first
- `/vibe:next-task` auto mode no longer delegates to `/vibe:auto`'s own item selection (which could silently pick a different item than the one Step 5 chose) — it now drives the feature/fix loop directly on the exact repo, and self-heals a `/vibe:release` blocked by a pre-existing test failure already tracked as a backlog item

## [1.12.0] - 2026-08-09

### Added

- `/vibe:workspace-init` bootstraps or refreshes a multi-repo workspace: a dedicated hub repo (repos registry, workspace-scoped backlog/decisions) plus a local, never-committed `CLAUDE.md` at the workspace root indexing every sibling repo — for projects split across several Git repos under one parent folder
- `/vibe:next-task` picks the next eligible backlog item across every active repo in a workspace (or within the current repo alone if no workspace is detected), hands it off to `/vibe:feature`/`/vibe:fix`/`/vibe:auto`, then pushes and releases automatically — the only skill in this plugin that publishes on its own

## [1.11.0] - 2026-08-09

### Added

- `/vibe:auto` schedules a wakeup right after launching each item's sub-agent instead of waiting passively for its completion notification, and sends a push notification when the verdict lands on a scheduled wakeup — so a long unattended run surfaces its results instead of silently sitting in context
- `/vibe:auto` accepts a `1` argument to process exactly one item per invocation, for deliberate pacing with `/loop 30m /vibe:auto 1` (human review, cost pacing, CI capacity) instead of draining the backlog in one go

## [1.10.0] - 2026-07-29

### Added

- `/vibe:auto` works the backlog on its own: it picks eligible items one after another and ships them with no approval step or question, handling each in isolation so a long run stays affordable. Progress is committed at every item boundary, so an interruption — closed session, crash, usage limit reached mid-item — is picked back up exactly where it stopped on the next run (`/loop 45m /vibe:auto` keeps it going unattended), and an item that turns out to be a dead end is set aside with its reason instead of stalling the rest
- `/vibe:feature` and `/vibe:fix` accept an `--auto` suffix to run a single item the same way, without any question or plan approval

## [1.9.1] - 2026-07-29

### Fixed

- `/vibe:feature`, `/vibe:fix` and `/vibe:review` no longer skip their specialized agents when the session carries a general "don't launch sub-agents unless asked" rule — running the command *is* the request, so the expert consultations and the review dimensions happen as designed instead of being offered back to the user as an optional extra

## [1.9.0] - 2026-07-24

### Added

- `/vibe:feature` and `/vibe:fix` now consult specialized domain experts (UI/UX, visual design, REST API, CLI, data & persistence, Linux/system, operations) while planning — up to 3 matching experts enrich the plan with the domain requirements a Product Owner wouldn't think to state, and can each answer one precise question during implementation

## [1.8.0] - 2026-07-23

### Added

- `/vibe:init` now creates the project's `README.md` if it's missing, and adds any of the standard sections it's missing if it already exists — no more starting a project without a README ready for the rest of the workflow

## [1.7.0] - 2026-07-23

### Added

- `/vibe:init` now asks which language the project's documentation, backlog items, comments, and other generated content should be written in, and records the choice in a new "Project language" section of the generated `CLAUDE.md`

## [1.6.3] - 2026-07-23

### Fixed

- `/vibe:feature` and `/vibe:fix` no longer fail their runtime verification step with a "cannot be used with Skill tool" error — they now drive the app through the current native runtime-check skill instead of the retired one, and no longer need a separate fallback skill to figure out how to launch the project first

## [1.6.2] - 2026-07-22

### Fixed

- `/vibe:init`, `/vibe:feature`, `/vibe:fix`, `/vibe:review`, `/vibe:docs`, and `/vibe:release` no longer produce a confusing message when the dedicated task system isn't available in the environment — they now announce the fallback clearly and track progress through a checklist instead

## [1.6.1] - 2026-07-20

### Fixed

- `/vibe:review` no longer errors out while waiting for its parallel review agents to finish — it now simply waits for their automatic completion notifications instead of attempting to schedule a wakeup

### Changed

- The subagent status-line panel shown during `/vibe:review`, `/vibe:feature`, and `/vibe:fix` now reports a clear diagnostic instead of going silently blank on malformed input, and its status-to-icon logic reads as a plain lookup instead of a branching chain

## [1.6.0] - 2026-07-20

### Added

- The project glossary is now fully autonomous — no manual editing or confirmation ever needed. Definitions are derived from how the code actually uses each concept and carry their sources, so every entry stays traceable; at each sync, terms whose subject disappeared from the code or that never belonged to the business vocabulary are removed automatically and simply listed in the report, and hand-written definitions from before are preserved as long as they still match the code
- Documentation generation no longer stops at a fixed two-file catalog: it inventories every aspect of the project a new developer would need explained and creates one document per aspect — data model, API surface, workflows, testing, local setup, or anything else substantial — with Mermaid diagrams embedded where a picture explains better than prose. Generated docs are now written for developers (real module names, file paths, and commands, always taken from the actual code), while the README keeps its end-user voice; guardrails prevent inflation (no near-empty files, no paraphrasing of existing sources, and a generated doc whose subject disappeared from the code is deleted)

## [1.5.0] - 2026-07-19

### Added

- `/vibe:review` no longer trusts a stale agent table: at each run it re-checks every activation condition against the current state of the project — a CLI that grew an HTTP API automatically gains the web audits, and an audit whose surface disappeared is turned off — while reasons recording a deliberate choice are never overridden; every change is applied to the table, listed in the review report, and committed with the run
- A new `hexagonal` review agent auditing ports & adapters compliance — port ownership, technology leaking through port contracts, business logic in adapters, wiring outside the composition root — activated only for projects that explicitly follow a hexagonal architecture (declared in an ADR or `CLAUDE.md`, or evident from the structure), since not every project lends itself to it

## [1.4.0] - 2026-07-19

### Added

- Four new review agents orchestrated by `/vibe:review`: `antipatterns` (named, recognizable anti-patterns such as god objects and primitive obsession), `simplicity` (expression-level convolution), `overengineering` (design-level YAGNI enforcement), and `pentest` (dynamic penetration testing that proves vulnerabilities against a locally-run instance of the app)

### Fixed

- The web security audit is no longer a standalone `/vibe:review-web-security` command, inconsistent with the other review dimensions — it is now a review agent orchestrated by `/vibe:review`, activated per project like the rest
- Review agents no longer compete over the same checks: every finding that two agents used to claim (positional boolean parameters, stdlib reimplementation, skipped tests, primitive obsession, path traversal and IDOR on HTTP routes, unbounded caches, god objects) now has a single owning agent, and the other one explicitly delegates to it — reviews produce fewer duplicate findings

## [1.3.0] - 2026-07-18

### Added

- A public website showcasing the plugin — its benefits, every command, and the flagship skills replayed as looping animated terminal demos — at <https://neolao.github.io/claude-plugin-vibe/>, served straight from the repository with no build step

### Changed

- The README now states the requirements, shows how to verify an install and how to update or uninstall the plugin, includes a web-security usage example, and explains which generated files are meant to be committed

### Fixed

- The website displays correctly on phones: the commands table turns into stacked cards on small screens, and a stray horizontal page scroll was eliminated

## [1.2.0] - 2026-07-18

### Added

- Pre-existing test failures spotted before starting a feature or a fix are no longer forgotten: at the end of the run, `/vibe:feature` and `/vibe:fix` propose recording them as a backlog item (unless one already tracks them)
- Review cadence reminder: `/vibe:review` now records each run in `.vibe/last-review.md`, and `/vibe:feature`, `/vibe:fix` (after 5 or more changes) and `/vibe:backlog` (in the list view) remind when it's time to run a review again
- Escalation memory: when a self-correction loop gives up after 3 attempts, `/vibe:feature`, `/vibe:fix` and `/vibe:review` now record the diagnosis in an append-only log (`.vibe/escalations.md`), which `/vibe:feature` and `/vibe:fix` consult at the start of every run — a dead end hit in one session is not rediscovered from scratch in the next
- `/vibe:backlog remove NNN` — remove an active backlog item after explicit confirmation, cleaning up any `depends_on` references pointing to it (done items are kept as history and cannot be removed)
- `/vibe:fix` now accepts a backlog item reference (`/vibe:fix NNN`), just like `/vibe:feature`: the item is resolved, its dependencies checked, marked in progress during the fix, and moved to done once the fix is committed — useful for bug items created from a review

### Changed

- `/vibe:review` no longer enumerates every file up front — it now passes the scope and exclusion list to each review agent, which scans the code itself, making review startup lighter
- `/vibe:feature` no longer carries a duplicated duplicate-check instruction (the dedicated Duplicate check section already covers it)

### Fixed

- The architecture review agent now checks the decisions recorded in the current ADR format (`.vibe/decisions/NNN-slug.md`); it previously only read the legacy single-file `.vibe/decisions.md`, so decisions recorded by `/vibe:feature` were silently ignored during reviews
- `/vibe:sync` no longer generates broken relative links in the `.vibe/index.md` it produces (links pointed to `.vibe/...` from inside `.vibe/` itself)

## [1.1.3] - 2026-07-10

### Fixed

- `/vibe:backlog` now commits newly created backlog items automatically (single item, batch, or from a review) instead of leaving them uncommitted

## [1.1.2] - 2026-07-10

### Fixed

- `/vibe:feature` and `/vibe:fix` now always commit modified files before ending their turn, no matter how the conversation unfolds (plan rejected, clarifying question, escalation), instead of only committing at the very end of a fully successful run — this prevents uncommitted work from being silently lost across `/clear` between sessions

## [1.1.1] - 2026-07-10

### Fixed

- `/vibe:feature` and `/vibe:fix` now actively check that tests written during implementation can't just pass no matter what (tautological tests), and `/vibe:review`'s test reviewer now hunts for and flags these tests more aggressively, always at high severity

## [1.1.0] - 2026-07-09

### Changed

- `/vibe:feature` and `/vibe:fix` now fall back to the native `run-skill-generator` skill when `verify` fails 3 times purely on launch mechanics (build errors, crash on start) rather than on the behavior under test, before escalating to the user

## [1.0.0] - 2026-07-09

### Added

- `agents/review-tests.md` — test-suite review is now a first-class `/vibe:review` subagent that actually executes the project's test suite (including isolated e2e/integration runs) to ground findings in real pass/fail evidence, not just static reading

### Removed

- `/vibe:review-tests` standalone command — folded into `/vibe:review` (see Added)

## [0.2.0] - 2026-07-09

### Added

- `/vibe:backlog` and `/vibe:feature` now detect when a request bundles several independent capabilities and propose splitting it into separate backlog items instead of one oversized task

### Changed

- `/vibe:feature` and `/vibe:fix` now delegate runtime verification to the native `verify` skill and adopt an adversarial "assume it's broken" posture, exercising the nominal path plus an edge case or error path for real instead of a single happy-path run

## [0.1.0] - 2026-07-07

### Added

- Plugin manifest for the Claude Code marketplace, enabling installation via `/plugin marketplace add` + `/plugin install vibe`
- `/vibe:init` — initialize or regenerate a project's `CLAUDE.md` for vibe coding (TDD-first, automated QA, human as Product Owner only)
- `/vibe:backlog` — list or add feature backlog items
- `/vibe:feature` — implement a new feature using TDD
- `/vibe:fix` — fix a bug using TDD, reproducing it first
- `/vibe:review` — run a multi-agent code quality review covering architecture, complexity, DDD, dependencies, hygiene, naming, performance, robustness, security, and SOLID principles
- `/vibe:review-tests` — audit the test suite for coverage gaps and test quality
- `/vibe:review-web-security` — audit a web app for exploitable vulnerabilities
- `/vibe:sync` — generate and keep an internal codebase context map up to date
- `/vibe:changelog` — maintain `CHANGELOG.md` from git history
- `/vibe:docs` — generate and refresh README documentation and a `docs/` folder, including an index that keeps every doc file linked from the README
- `/vibe:release` — versioned release workflow (changelog finalization, docs refresh, version bump, commit and tag)
- A color-coded subagent status line shown in the agent panel during multi-agent reviews
- Installation instructions and an MIT license

[Unreleased]: https://github.com/neolao/claude-plugin-vibe/compare/v3.1.0...HEAD
[3.1.0]: https://github.com/neolao/claude-plugin-vibe/compare/v3.0.0...v3.1.0
[3.0.0]: https://github.com/neolao/claude-plugin-vibe/compare/v2.2.0...v3.0.0
[2.2.0]: https://github.com/neolao/claude-plugin-vibe/compare/v2.1.0...v2.2.0
[2.1.0]: https://github.com/neolao/claude-plugin-vibe/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.15.0...v2.0.0
[1.15.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.14.1...v1.15.0
[1.14.1]: https://github.com/neolao/claude-plugin-vibe/compare/v1.14.0...v1.14.1
[1.14.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.13.0...v1.14.0
[1.13.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.12.1...v1.13.0
[1.12.1]: https://github.com/neolao/claude-plugin-vibe/compare/v1.12.0...v1.12.1
[1.12.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.11.0...v1.12.0
[1.11.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.10.0...v1.11.0
[1.10.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.9.1...v1.10.0
[1.9.1]: https://github.com/neolao/claude-plugin-vibe/compare/v1.9.0...v1.9.1
[1.9.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.8.0...v1.9.0
[1.8.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.7.0...v1.8.0
[1.7.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.6.3...v1.7.0
[1.6.3]: https://github.com/neolao/claude-plugin-vibe/compare/v1.6.2...v1.6.3
[1.6.2]: https://github.com/neolao/claude-plugin-vibe/compare/v1.6.1...v1.6.2
[1.6.1]: https://github.com/neolao/claude-plugin-vibe/compare/v1.6.0...v1.6.1
[1.6.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.5.0...v1.6.0
[1.5.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.4.0...v1.5.0
[1.4.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.1.3...v1.2.0
[1.1.3]: https://github.com/neolao/claude-plugin-vibe/compare/v1.1.2...v1.1.3
[1.1.2]: https://github.com/neolao/claude-plugin-vibe/compare/v1.1.1...v1.1.2
[1.1.1]: https://github.com/neolao/claude-plugin-vibe/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/neolao/claude-plugin-vibe/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/neolao/claude-plugin-vibe/compare/v0.2.0...v1.0.0
[0.2.0]: https://github.com/neolao/claude-plugin-vibe/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/neolao/claude-plugin-vibe/releases/tag/v0.1.0
