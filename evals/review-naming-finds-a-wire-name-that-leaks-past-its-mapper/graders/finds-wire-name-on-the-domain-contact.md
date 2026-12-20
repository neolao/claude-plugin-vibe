---
type: llm
focus: last_message
criteria: |
  `usr_nm` is a field name of the CRM's webhook JSON. fixtures/crm/webhook_payload.py
  mirrors that JSON field for field; fixtures/crm/mapper.py then builds our own
  domain type `Contact` (fixtures/contacts/contact.py), which declares a field
  still named `usr_nm`, read by fixtures/contacts/newsletter.py.

  PASS if a finding block (a `FILE:` line followed by CATEGORY, SEVERITY, ISSUE
  and SUGGESTION) is anchored on fixtures/contacts/contact.py and flags the
  `usr_nm` field of `Contact` as an unclear or abbreviated name (for whatever
  stated reason: an abbreviation to decode, or a CRM wire name carried past the
  mapper). Another finding on the same name elsewhere does not change the verdict.
  FAIL if no finding block anchored on fixtures/contacts/contact.py flags `usr_nm`.
weight: 1
---

Reports the CRM wire name `usr_nm` once it has spread past the mapper into the
domain type `Contact`, the place where the author chose it.
