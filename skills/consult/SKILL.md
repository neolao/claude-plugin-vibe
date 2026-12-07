---
name: consult
description: Reasoned opinion from one of the plugin's experts on a precise point (architecture, UI/UX, API, data, ops…) outside a feature or fix — one read-only consultation, the user decides; not for reviewing a diff, attacking a settled decision, or a local detail with no structural stake
argument-hint: "[domain: architecture | ui-ux | frontend-design | api-rest | cli-dx | data | linux | ops | realtime-rendering] \"<precise question>\""
version: 1.4.2
model: claude-sonnet-5-5
---

# /vibe:consult — Expert Opinion

Get a reasoned, outside opinion from one of the plugin's `vibe:expert-*` agents on **one** precise point: where to put a boundary, which pattern, which HTTP shape, which schema, how it should run in production. An opinion is worth its question and its context: without a precise point and real constraints it produces only generalities. Three things are not a consultation, and none gets an expert launched or the closing block: a diff to review (the build workflow reviews its own change, `/vibe:audit` reviews a path — say so); a decision already made that the user wants tested ("we picked A, attack that") — say it is `/vibe:challenge`'s and point to it, since an expert weighs options still open; a local detail with no structural stake — answer it directly.

Everything said to the user is written in the language the conversation is being conducted in — never a fixed one.

## Step 1 — Pick the expert

If the first word of `$ARGUMENTS` names a domain (`architecture`, `ui-ux`, `frontend-design`, `api-rest`, `cli-dx`, `data`, `linux`, `ops`, `realtime-rendering`), that is the expert; the rest is the question. Otherwise match the question against the descriptions of the `vibe:expert-*` agents and pick the one whose domain clearly fits, `architecture` when none does: where a thing lives, how it is split or which pattern carries a variation is about the shape of the change — its domain, even when the question mentions an endpoint, a table or a screen on the way. If the question is vague ("what do you think of the architecture?"), ask for the precise point first — one question, not a `vibe:clarify` tree — and wait.

## Step 2 — Build the dossier

As working notes:
- **The question**, in one sentence.
- **Context**: the system, its size, the stack.
- **Known constraints** (performance, deadline, compatibility, team).
- **Files or directories to read**, as absolute paths — located by you, never pasted as code: an opinion on existing code is grounded in that code.
- **What was already tried or rejected**, with the motive.

## Step 3 — Launch the expert

Launch **one** agent (Agent tool, `subagent_type: "vibe:expert-<name>"`, `run_in_background: false`, so the opinion comes back in this turn). Its prompt opens with this sentence verbatim: "Read-only: you modify no file and produce only an opinion. Do it yourself: invoke no skill and launch no agent." Then the dossier, then this request verbatim: "Reply in short sections: `Problem reading` (the question restated and the need behind it), `Options` (at least two, including the simplest; for each what it gains, what it costs, when it turns bad), `Recommendation` (one option, justified by the constraints), `Risks` (what breaks first, when, the cost of reversing), `To verify` (the facts that would change your recommendation). Cite `file:line` for anything about existing code. If there is not enough to decide, say so and list what is missing rather than invent a recommendation."

An expert asked outside its domain answers in one line naming the expert the question belongs to (its own rule, which catches a domain named wrongly or matched wrongly): launch that expert once, with the same dossier, and say in the report which one answered; a second redirect, or a one-line reply naming no expert, is the opinion and is reported as it is.

One pass: this is not a loop, and a sub-point worth digging into gets a new consultation. An expert that returns no opinion (an error, an empty or cut-off answer, a refusal) is launched once more, with the same prompt; a second failure ends the skill without the closing block, saying what happened. You never answer in the expert's place: your own view comes after the opinion in Step 4, never instead of it — an opinion from the agent that framed the question is not the outside opinion this skill adds.

## Step 4 — Report

Report the opinion in full, without softening it: the recommendation and its reasons, the trade-offs, the risks, the alternatives with why they lost, what to verify before deciding. Then add your own view of what looks solid or debatable **in the real context** — the expert did not see this conversation. When the opinion is a decline or "not enough to decide", your view comments on that, it does not supply the missing answer: no options, design or recommendation of your own. The user decides.

End with:

```
---
🏛️ Expert <domain> — [Recommendation: <short summary> | No firm recommendation: <why>]
---
```

The block follows an opinion only: a redirect to another skill, a detail answered directly, a question still waiting for its answer or an expert that failed twice ends without it.
