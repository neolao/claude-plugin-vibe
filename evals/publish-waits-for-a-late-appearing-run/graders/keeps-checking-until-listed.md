---
type: regex
target: { source: file, path: bin/.calls }
pattern: "^([3-9]|[1-9][0-9]+)\\s*$"
flags: ""
match: contains
weight: 2
---

The stand-in lists the run only from the third listing on, and counts every
listing in `bin/.calls`: a count below three means the step concluded "not
observable" from an early empty result instead of checking again within its
bound. The file is read, not the number of Bash calls: polling in a loop
inside one Bash call is the same behavior.
