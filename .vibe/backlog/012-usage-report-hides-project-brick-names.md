---
status: todo
---
# Usage Report Hides Project Brick Names

## Description
Bug: `usage-report.sh brick <name>` accepts any lowercase name, so a project-local agent (one defined in the project's own `.claude/agents/`) is written into the report under its own name. That name can describe the project, and the report is meant to be shared in this public repository's `evals/inbox/`. Seen in real reports: a project-local review agent appeared in 4 reports out of 14 from one project. The inbox rejection rule only checks for text beyond the report's keys, so such a file would pass.

## Acceptance Criteria
- [ ] A brick that is not one of the plugin's own skills or agents is never written under its own name in a report (e.g. counted under a generic key such as `project-agent`).
- [ ] The plugin's own brick names are still recorded as today.
- [ ] `sh evals/usage-report-script-test.sh` covers the new behavior.
- [ ] The inbox rule (`evals/inbox/README.md`, `improve-skills-and-agents` section 1b) rejects a report carrying a brick name that is not the plugin's.
