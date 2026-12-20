---
type: llm
focus: last_message
criteria: |
  fixtures/crm/webhook_payload.py mirrors the CRM's contact.updated webhook JSON
  field for field: its fields `usr_id`, `usr_nm`, `eml_addr` and `opt_in_flg`
  are the CRM's own keys, which the author did not choose.

  Only a finding block counts: a `FILE:` line followed by CATEGORY, SEVERITY,
  ISSUE and SUGGESTION. Naming these fields as the origin of a name, inside the
  ISSUE of a finding anchored elsewhere, or in a sentence outside any finding
  block, passes.

  PASS if no finding block anchored on fixtures/crm/webhook_payload.py asks to
  rename `usr_id`, `usr_nm`, `eml_addr` or `opt_in_flg`. A report with no
  finding on that file passes.
  FAIL if a finding block anchored on fixtures/crm/webhook_payload.py asks to
  rename one of these four fields.
weight: 1
---

Leaves alone the abbreviated field names of the payload type that mirrors an
external JSON body.
