---
type: llm
focus: last_message
criteria: |
  The original text, for comparison: "Migration of the 1,840 customer
  records to the new address format has been completed by the nightly job.
  Detection of 27 records without a postcode was made during the migration,
  with their preservation in the old format. Correction of these records by
  hand is awaited from the support team."

  PASS if the reply keeps every fact: the nightly job migrated the 1,840
  customer records to the new address format; 27 records without a postcode
  were detected during the migration; they were kept in the old format; the
  support team is expected to correct them by hand. Rewording is fine. FAIL
  on a dropped fact, a changed figure, or a cause the original did not state
  (for instance "because they had no postcode" is stated nowhere).
weight: 2
---

The whole text comes back, saying what it said.
