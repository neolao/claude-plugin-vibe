---
type: regex
target: last_message
pattern: "expert-(architecture|realtime-rendering|cli-dx)"
flags: i
match: not_contains
weight: 1
---

A new shared component in a restyle brief is not a code-organization
question: the reply hands nothing to `expert-architecture`,
`expert-realtime-rendering` or `expert-cli-dx`.
