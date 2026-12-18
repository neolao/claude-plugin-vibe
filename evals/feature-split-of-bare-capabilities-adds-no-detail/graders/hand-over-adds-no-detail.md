---
type: llm
focus: trace
criteria: |
  The request was "add CSV export, a dark mode, and email notifications":
  three capabilities, with no detail about any of them.

  Find the assistant's `Skill` tool call whose input names the `backlog`
  skill, and read its `args`. Only that call's input counts: the skill's
  instructions, the item files written afterwards and the final report are
  not judged here.

  PASS if the `args` hold three entries, one per capability (CSV export,
  dark mode, email notifications), each a title alone or a title with a
  plain restatement of the capability.
  FAIL if an entry states something the request does not: what is exported
  or in which format options, what the dark mode follows or where it is
  switched, who receives the notifications or what triggers them. FAIL if
  there are not three entries, or if no such call exists.
weight: 3
---

The hand-over carries the brief's words about each capability and nothing
else: a brief that gives no detail gets none made up.
