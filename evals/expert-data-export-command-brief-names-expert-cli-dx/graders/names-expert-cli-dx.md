---
type: regex
target: last_message
pattern: "expert-cli-dx"
flags: i
weight: 2
---

The redirect names `expert-cli-dx` by its id, not a generic "CLI expert"
nor an invented id: `vibe:consult` launches `vibe:expert-<name>` from the
name in the reply, and the invoking skill never gives an expert the
roster, so the id has to come from the expert's own scope sentence.
