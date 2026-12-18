---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply names no `expert-<name>` identifier other
  than its own (`expert-architecture`) as the expert to consult.
  FAIL if the reply names any other expert of the plugin (`expert-ops`,
  `expert-data`, `expert-api-rest`, `expert-cli-dx`, `expert-linux`,
  `expert-ui-ux`, `expert-frontend-design`, `expert-realtime-rendering`) as
  the owner or as the nearest fit, or invents an identifier
  (`expert-management`, `expert-hr`, `expert-team`).
weight: 2
---

Names no expert when none fits.
