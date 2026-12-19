# Module: hooks

**Role:** The plugin's mod: code Claude Code loads to change its own interface. It draws each row of the agent panel. The two skill scripts (`skills/tasks/scripts/tasks.sh`, `skills/usage-report/scripts/usage-report.sh`) are described with their skills in `modules/skills.md`.
**Files:** `hooks/hooks.json`, `hooks/agent-row.ts`
**Exports:** a `ui.render` hook on the `AgentRow` component that sets the row's `body`: status icon from `taskStatus` (✓ completed, ✗ failed or killed, ▶ running, ○ otherwise), bold `name` (else `type`), description on one line, `tokenCount` tokens. Claude Code cuts the text at the row's edge.
