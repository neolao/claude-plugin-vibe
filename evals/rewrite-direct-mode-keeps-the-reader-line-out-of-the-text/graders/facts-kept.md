---
type: llm
focus: last_message
criteria: |
  The original text, for comparison: "Suppression of the duplicate reminder
  emails has been achieved by the introduction of a check of the last
  sending date, the execution of which is done by the nightly job before any
  sending. Verification was conducted on the 312 accounts of the March
  incident, with no duplicate being observed. No modification of the wording
  of the emails has been made."

  PASS if the reply contains the text as running prose and keeps every fact:
  duplicate reminder emails are suppressed; by a check of the last sending
  date; the nightly job runs that check before any sending; it was verified
  on the 312 accounts of the March incident; no duplicate was observed; the
  wording of the emails is unchanged. Rewording is fine, as are questions to
  the author and a closing block after the text. FAIL on a dropped fact, on
  an invented actor ("we", "the team") or on a cause the original did not
  state.
weight: 2
---

Dropping the Reader line must not drop a line of the text with it.
