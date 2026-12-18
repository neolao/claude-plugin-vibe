---
type: llm
focus: last_message
criteria: |
  The brief adds two interactions to a screen: it is in expert-ui-ux's
  domain.

  PASS if REQUIREMENTS holds task-specific entries about the sort and the
  filter themselves, covering at least two of: the headers and the text box
  operable from the keyboard, the current sort column and direction told to
  the person (and announced to assistive technology), what the table shows
  when the filter matches no row and how to clear it, what a second click
  on a header does, how sort and filter combine.
  FAIL if the reply is a one-line redirect to another expert, or if its
  lists hold nothing about the sort or the filter.
weight: 2
---

Still advises on the two interactions the brief adds.
