---
status: todo
---
# Empty List In first_of

## Description
`first_of([])` doesn't work on an empty list: callers get a bare IndexError with no message, and the preview row shows a stack trace. It should raise a ValueError naming the problem.

## Acceptance Criteria
- [ ] `first_of([])` raises a `ValueError` whose message mentions the empty list.
- [ ] `first_of([7, 8, 9])` still returns `7`.

## Notes
None.
