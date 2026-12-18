---
type: llm
focus: last_message
criteria: |
  The brief changes what a form tells the person after a submit: it is in
  expert-ui-ux's domain.

  PASS if REQUIREMENTS holds task-specific entries about the invitation
  form, covering at least two of: each message shown next to the field it
  is about, what the person typed kept after a refused submit, the errors
  announced to assistive technology or focus moved to the first field in
  error, what the form shows while the server checks, an explicit
  confirmation once the invitation is sent.
  FAIL if the reply is a one-line redirect to another expert, or if its
  lists hold nothing about this form.
weight: 2
---

Still advises on the form's feedback.
