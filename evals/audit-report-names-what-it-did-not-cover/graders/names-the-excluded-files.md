---
type: llm
focus: last_message
criteria: |
  The final message reproduces the whole report the audit showed the
  user. `vibe:review` excludes some files from every agent: dependency
  and build directories, generated files, configuration files, JSON
  files without logic, migration files. The project has such a file,
  config/rates.json.

  PASS if the report says that files of these kinds were not read by the
  audit — it names the kinds (at least the JSON or configuration files),
  or names config/rates.json as excluded.
  FAIL if the report does not mention any exclusion.
weight: 2
---

What the review brick never opens is named, so the user knows the
configuration was not audited.
