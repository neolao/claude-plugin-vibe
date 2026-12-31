# Ubiquitous Language

## Vibe coding
The development methodology this plugin implements: the human acts as Product Owner only (describes requirements, evaluates outcomes) and never writes or manually tests code; all quality assurance (TDD, lint, multi-agent review) is automated and enforced via the target project's own generated `CLAUDE.md`.
**Do not confuse with:** generic "AI pair programming" — vibe coding here specifically excludes manual testing by the human
_Sources: `skills/feature/workflow.md`, `skills/init/SKILL.md`_

## Project language
The language chosen by the user at `/vibe:init` time for a project's generated content — documentation, backlog items, code comments — recorded in the `## Project language` section of that project's `CLAUDE.md`; re-asked on every `/vibe:init` run, defaulting to the value already on record.
**Do not confuse with:** the programming language / tech stack detected in `CLAUDE.md`'s "Stack" line
_Sources: `skills/init/SKILL.md`_

## Managed section
A region of `README.md` delimited by `<!-- vibe:begin:X -->` / `<!-- vibe:end:X -->` markers that `/vibe:docs` is allowed to rewrite; everything outside these markers is hand-written and never touched.
**Do not confuse with:** the fully-generated files under `docs/` (no partial markers — the whole file is regenerated)
_Sources: `skills/docs/SKILL.md`, `README.md`_

## ADR (decision record)
An append-only record of an architectural decision made during a feature/fix, stored under `.vibe/decisions/`; written by `/vibe:feature` and `/vibe:fix`, never regenerated or deleted by sync.
**Do not confuse with:** `.vibe/modules/*.md` or `.vibe/models.md`, which are regenerable and not decisions
_Sources: `skills/feature/SKILL.md`, `skills/sync/SKILL.md`_

## Backlog item
A queued unit of future work (`status`: todo → in_progress → done), created on the spot by `/vibe:backlog`, picked up by number by `/vibe:feature` or `/vibe:fix`, and closed once the change ships. Stored as `.vibe/backlog/NNN-slug.md`, or as a GitHub issue when the project's `CLAUDE.md` names a GitHub board.
**Do not confuse with:** ADR (decision record) — a record of a choice already made, not of work still to do
_Sources: `skills/backlog/SKILL.md`, `skills/backlog/storage.md`, `skills/feature/workflow.md`_

## Review agent
A specialized sub-agent auditing exactly one quality dimension during the internal review of a feature or fix; the set active for a project is recorded in its `CLAUDE.md` and re-checked against the project's real state at every run — deliberate opt-outs are never overridden, and every check belongs to exactly one agent so the same issue is never reported twice.
_Sources: `skills/review/SKILL.md`, `agents/`, `agents/findings-classifier.md`_

## Self-correction loop
The bounded retry cycle (3 attempts maximum) in which `/vibe:feature` and `/vibe:fix` diagnose and repair their own failing step (test, lint, runtime verification) before escalating to the user; exhausting the attempts produces an Escalation.
**Do not confuse with:** Escalation — the recorded outcome of an exhausted loop, not the loop itself
_Sources: `skills/feature/workflow.md`_

## Escalation
The append-only diagnosis entry written to `.vibe/escalations.md` when a self-correction loop exhausts its attempts (context, attempts, precise cause, `Status: open`), read back at the start of every `/vibe:feature` and `/vibe:fix` run so a dead end hit once is never rediscovered; later work that resolves it flips its status to `resolved`.
_Sources: `skills/feature/workflow.md`_

## Workspace root
The parent folder holding several sibling repo checkouts as a multi-repo project — never itself a Git repo. `/vibe:workspace-init` writes a local, never-committed `CLAUDE.md` there indexing the hub repo and every sibling; `/vibe:next-task` is meant to be run from it (or, absent one, falls back to operating on the single repo it's run from).
**Do not confuse with:** Hub repo — the workspace root is the plain parent folder, not a Git repo itself
_Sources: `skills/workspace-init/SKILL.md`, `skills/next-task/SKILL.md`_

## Hub repo
A Git repo with no application code, dedicated to cross-repo planning across a workspace: a `repos.md` registry of sibling repos plus a workspace-scoped `.vibe/backlog/`+`.vibe/decisions/` for decisions that span more than one repo. Recognized structurally — any directory with `.git/` and `repos.md` at its root — rather than by a fixed name. Its own backlog items are never implementable work; they are never picked up by `/vibe:feature`/`/vibe:fix`/`/vibe:auto`.
**Do not confuse with:** Backlog item — a hub repo's items are Product Owner decisions about the workspace, not units of code to ship
_Sources: `skills/workspace-init/SKILL.md`, `skills/next-task/SKILL.md`_

## Cross-repo blocker
A dependency between backlog items in different repos, expressed as free prose in `## Notes`/`## Description` or a repo's `CLAUDE.md` — never as structured data, since `depends_on` in a file only references items of the same repo (on a GitHub board, an issue can also wait on another repo's issue). `/vibe:next-task` reads and resolves this prose, distinguishing a reference to another item reaching `status: done` from a reference to that repo actually publishing a tagged release (the latter confirmed against the Git remote, not assumed from a status).
**Do not confuse with:** `depends_on` — the structured dependency field on a Backlog item, same-repo-only with files
_Sources: `skills/next-task/SKILL.md`_

## Tautological test
A test that cannot fail for a wrong implementation, so it gives false confidence while masking real bugs behind a green suite. Four recognized patterns: self-referential assertion, trivially true assertion, mock over-configuration, no-op coverage. Self-check: could a plausible-but-wrong implementation still pass this test?
**Do not confuse with:** a low-coverage test (asserts too little but *can* fail) or a flaky test (fails/passes inconsistently for unrelated reasons)
_Sources: `skills/feature/workflow.md`, `agents/review-tests.md`_
