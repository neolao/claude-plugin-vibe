---
name: clarify
description: Interview the user round by round over a plan, idea, or decision until every open branch is settled — finds facts itself, never guesses what only the user can decide. Two modes for the build workflow, `need` (what to solve, for whom) then `implementation` (how), each looking in its own sources before asking. Invoked by other vibe skills, never directly by users.
argument-hint: "[mode: need | mode: implementation] [subject to clarify — plan, idea, or decision; empty infers it from the current conversation]"
user-invocable: false
version: 1.9.1
model: claude-sonnet-5-5
---

# vibe:clarify — Relentless Interview

Stress-test a plan, idea, or decision by mapping it as a **design tree** — every decision branches into the decisions that hang off it — and interviewing the user round by round until the tree is settled. Invoked by `vibe:backlog`, `vibe:init`, or `vibe:workspace-init` when their input is too thin to act on without inventing answers, and twice by the build workflow, once per space (see "Modes").

Everything said to the user is written in the language the conversation is being conducted in — never a fixed one.

## Step 1 — Subject

`$ARGUMENTS` if non-empty; otherwise the plan, idea, or description under discussion right before this skill was invoked; if nothing usable is in context, ask ("What plan, idea, or decision do you want me to grill you on?") and wait. State the subject back in one line before starting.

**A call that carries a previous round** (its decisions, plus a finding or a new input about them) is not a fresh pass. Every previous decision stands — one without `(source: …)` was answered by the user, never a guess to recheck. Reopen only the decisions the new input contests, and the branches that hang off their new answer; open no other branch, and ask nothing about the decisions left standing, not even their priority. A reopened decision is looked up again before it is asked (Step 3's sub-agent, the mode's sources): the finding names what one source does not say, not that no source says it. A finding that only says the checker could not reach the source (the brief, which it was not given) contests nothing: reread the quoted sentence in the brief itself — this call's input, or the first call's, earlier in the conversation. Found word for word, the decision stands with its source and is not asked; absent, worded otherwise, or the brief no longer readable, it is reopened like any other.

## Step 2 — Design tree

As working notes, never shown: the subject at the root, every decision needed to fully specify it, each branching into the decisions that depend on its answer. It grows and reshapes as answers arrive. An option the user discards stays in the tree as `[Eliminated]` with the reason — a trace, nothing left to settle.

**Priorities.** Every settled decision carries one: `🔒 MUST` (non-negotiable) | `⚖️ SHOULD` (strong default, sacrificed only to a MUST) | `✨ NICE` (best effort, first sacrificed). The icons are shape-coded (lock, scales, sparkle), never a red/yellow/green scheme, so colour-blind users can tell them apart. Infer it from the user's wording ("absolutely", "mandatory" → MUST; "should", "preferably" → SHOULD; "if possible", "bonus" → NICE), or ask it explicitly in the same round when the wording does not settle it — never default it. A decision a source settled (rule 2 of "Modes `need` and `implementation`" below) takes its priority from the source's wording the same way ("must", "mandatory" → MUST; "preferably" → SHOULD): the source speaks for the user, so that priority is not "to confirm" and stays out of the question round — when the source's wording does not settle it, the decision gets `⚖️ SHOULD (source)`, never a question. A decision that a project rule or comparable code answers is sourced, even one you raised yourself (where a new type lives, how tests are written). A decision you introduced yourself with no source behind it (a mechanism, a risk) has no priority in the user's words: its priority is a question of the first round even when the decision itself waits on another answer (one question may group several proposed priorities), and it stays marked "proposed, to confirm" until the user confirms it.

**Persistence.** The tree lives in your scratchpad directory, not only in the conversation — `clarify-tree.md` standalone, `clarify-tree-need.md` or `clarify-tree-implementation.md` in a mode, so one framing never reads the other's tree. A call that opens a new subject (a first round, or a new round whose prompt carries the previous decisions) starts the file afresh; only a resume inside the same call rereads it: a `/compact` prunes earlier turns, and a tree held only in memory loses its settled decisions. Write it with the Write or Edit tool when it is first laid out, rewrite it after every change of a decision's status, and at the end. Before resuming (new turn, interruption), reread it first rather than trusting what remains of the conversation.

## Step 3 — Rounds

The **frontier** is every open decision whose prerequisites are settled — askable now without guessing an unheard answer; a question depending on another open one waits for a later round.

**Fact-finding is never the user's job.** Anything answerable by looking (codebase, backlog, `.vibe/`, configs, manifests) is found instead, always by a dispatched sub-agent (Agent tool, `general-purpose`), never by reading or searching yourself, even for a single file. Don't block the round on it; only the questions that depend on that fact wait.

A constraint the user states ("the snapshots must not change", "it must stay compatible") is not a fact about the code: it says what must stay true, not what the solution must do about it. Before asking a risk question, or recording a deviation that constraint would force, have the sub-agent test the hypothesis when it is cheap (read the data, run the tests, try the simplest variant): if the constraint forces nothing, there is no question and no deviation. Ask the user only what the code cannot say.

The round holds only what no source settles. A decision with a source, the brief included, never enters it: not to confirm your reading of the source, and not for its priority, neither as its own question nor as one line of a question that groups several priorities (what the brief says "must" happen is already `🔒 MUST`). Before sending a round, reread each question, its grouped priorities and its recommended answer against the facts you have just stated as found: whatever you can cite, however reworded ("do members get it?" after "owner only"), is removed.

Ask the whole remaining frontier in one round, each question with your recommended answer, through the `AskUserQuestion` tool: one entry per question, 2–4 options, your recommended answer first with its label ending in `(Recommended)`; a priority to ask is its own entry (`🔒 MUST` / `⚖️ SHOULD` / `✨ NICE`). The tool takes at most 4 questions per call: a larger frontier takes several calls in a row, in the same round. Never write the questions as text at the end of a turn while the tool is offered. Not among your tools does not mean not offered: it may be deferred, so load it first (`ToolSearch`, query `select:AskUserQuestion`).

When that load finds nothing, or the caller runs in an autonomous mode where no one answers (`--auto`), write the round as text instead, numbered — the caller resolves it from the `➡️` lines:

```
❓ **Q1** - **<question title>**: <question body, possibly with choices>

➡️ <your recommended answer>

---

❓ **Q2** - ...
```

Then stop and wait for the user's answers before asking the next round or acting on anything. Each answer settles a decision, with its priority, and may unblock others; a sub-agent's finding is folded in the same way. The tree is not only additive: a free answer that contradicts a decision already settled reopens that decision and its sub-branches before the round continues. Recompute the frontier, rewrite the tree file, and repeat.

## Modes `need` and `implementation`

The build workflow (`vibe:feature`, `vibe:fix`) calls this skill twice, with the mode on the first line of `$ARGUMENTS`: `mode: need`, then `mode: implementation`. Without that line, the protocol above applies as is, to both spaces at once (the standalone use of `backlog`, `init` and `workspace-init`).

| Mode | Space | Question | Where to look first |
|---|---|---|---|
| `need` | problem space | What must be solved, for whom, under which business constraints? | The brief, the backlog item and its acceptance criteria, `.vibe/` (`index.md`, `glossary.md`, `decisions/`), the project memory directory the session indicates |
| `implementation` | solution space | Which approach, under which technical constraints? | The code, its tests, its configuration, `CLAUDE.md`, `.vibe/modules/`; then the expert consultation the caller passes (its `REQUIREMENTS` and `RISKS` are sources, not questions) |

In both modes, five rules are added:
1. **Look before asking.** The user is a Product Owner: a question reaches them only when its answer is in none of the mode's sources. Read them (through the dispatched sub-agent, as in Step 3) before the first round. A source that names the same thing in other words still settles it (the brief's "admins", a decision's "owner role" on the same page); only sources that contradict each other make a question. A detail of form with one answer any user would give (a CSV has a header line, dates are ISO) is no question either: it is settled as `⚖️ SHOULD (default)`, listed with the decisions. What the feature does in an edge case no source covers (an empty period, a failure, a limit) is never a default: it is the Product Owner's to decide. A round with no question left is normal: the mode then ends at once.
2. **Source every answer you give yourself.** A decision settled without a question cites its source in the report, in a form the caller's check can go back to: `(source: path:line)` for whatever is a file — the code, `.vibe/`, the backlog item, a memory entry (the path of its file, never its title alone); `(source: brief, "<the sentence, word for word>")` for the brief, which has no path, and only when no file states the fact (a brief taken from a backlog item is cited by the item's line). The caller has these claims checked; a decision with no source is a guess.
3. **Say when it takes a spike.** When several decisions of the same round depend on one another and no source settles them, and the answer has to be **searched or tried** (compare libraries, check what an external system accepts, measure) rather than preferred by the user, do not ask the user to pick: end with `CLARIFY-RESULT: partial — spike: <the question to settle first>` and let the caller decide. Do not recommend a library or a format yourself in that case.
4. **Place each new type separately** (`implementation` mode). A placement decision never covers every type of the change at once ("a new module"): for each type, or group of types of the same nature, the change introduces, one decision settles its layer from the project's conventions — `CLAUDE.md`, `.vibe/modules/`, the glossary, comparable types already in the code. A pure type describing a business concept goes to the project's domain layer when it has one; a service reading the application's state goes with the modules. A written project rule settles it without a question (rule 2); only a layer nothing settles is asked.
5. **Stay in your space.** In `need`, no decision about code, files or approach; in `implementation`, no decision about what the product does. There, the settled need is an input: none of its points (who may act, what the user gets, defaults, edge cases) is asked again, even reframed as a scope or placement question, and a requirement it does not state (a protection, a limit, an output format the user sees) is need space too; when the code shows another component owns a need point (a page outside the repo, the caller of a registry), the placement decision cites that source. A point of the other space that the brief, a source or an answer raised is neither asked nor settled: it goes under `### Other space` after `### Decisions made` (see Step 5), one line each, never among the decisions.

The `need` mode ends when its decisions are settled, without acting on them: the `implementation` mode, then the caller, execute.

## Step 4 — End

When the frontier is empty, summarize the shared understanding and ask the user to confirm it before treating it as final or handing it to a caller. If the user stops early (declines to continue, says the rest does not matter), respect that and report what was settled, flagging the rest as open. Stopped before any decision was settled (the subject itself is not one) → `CLARIFY-RESULT: abandoned` alone, no synthesis.

## Step 5 — Report

One report for both audiences — the human, and a caller skill that parses the literal headings:

```
CLARIFY-RESULT: settled
### Synthesis
[2–5 plain sentences, in the conversation's language, folding every settled decision into one description of the subject — written to directly replace the caller's original input]

### Decisions made
- **[question title]** (🔒 MUST): [answer reached]
- **[question title]** (⚖️ SHOULD): [answer found without asking] (source: path:line)
- **[question title]** (🔒 MUST): [answer the brief gives] (source: brief, "[the sentence, word for word]")
```

In a mode, `### Other space` follows when the brief, a source or an answer raised a point of the other space (rule 5), and only then: it never lists what the other mode will have to settle, nor a gap found in the docs.

Ended early → `CLARIFY-RESULT: partial — [what is still open]` with the content actually reached. That first line names every decision left open, each as the question it leaves ("who receives it?", never "the rest" or "some details"), separated by `; `: a caller lifts its open points from that line alone. An open decision appears nowhere else — not under `### Decisions made`, and the `### Synthesis` describes only what was settled, never a guessed answer to an open point. A spike → `CLARIFY-RESULT: partial — spike: <question>` (see the modes). Nothing settled at all → `CLARIFY-RESULT: abandoned`, no sections.

**For every caller**, unless it says otherwise: `settled` and `partial` → the `### Synthesis` replaces the caller's input, the open points of a `partial` are the caller's to handle; `abandoned` → the caller keeps its original input. In a mode, the first line carries the mode (`CLARIFY-RESULT: settled — mode: need`), and a new round's prompt carries the previous round's synthesis and decisions: the result then holds the **full merged set**, previous decisions kept unless the new input contradicts them.
