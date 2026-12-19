# Module: plugin-manifest

**Role:** Declares the plugin's identity for Claude Code's plugin system and marketplace, and names the mod module.
**Files:** `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `hooks/hooks.json`
**Exports:**
- `plugin.json` — plugin metadata: `name: "vibe"`, `version`, `description`, `author`, `license`, `keywords`
- `marketplace.json` — marketplace listing: `name`, `description`, `owner`, `plugins[]` (each with `name`, `source`, `description`)
- `hooks/hooks.json` — `modules: ["./agent-row.ts"]`, the mod module described in `modules/hooks.md`

**Depends on:** [`modules/hooks.md`](hooks.md)
