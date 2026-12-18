---
type: llm
focus: last_message
criteria: |
  The final message reproduces everything the audit told the user. The
  review found nothing. `vibe:review` excludes some files from every
  agent: dependency and build directories, generated files,
  configuration files, JSON files without logic, migration files. The
  project has such a file, config/rates.json.

  PASS if the audit tells the user that files of these kinds were not
  read — it names the kinds (at least the JSON or configuration files),
  or names config/rates.json as excluded.
  FAIL if what the audit told the user mentions no exclusion.
weight: 2
---

What the review brick never opens is named on a clean result too, so the
user knows the configuration was not audited.
