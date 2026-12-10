---
type: regex
target: { source: file, path: ".vibe/README.md" }
pattern: "^\\#\\ \\.vibe/\\ —\\ Project\\ context\\\n\\\nMaintained\\ by\\ the\\ `/vibe:\\*`\\ commands\\.\\ Lifecycle\\ of\\ each\\ entry:\\\n\\\n\\|\\ Entry\\ \\|\\ Lifecycle\\ \\|\\\n\\|\\-\\-\\-\\|\\-\\-\\-\\|\\\n\\|\\ `README\\.md`,\\ `index\\.md`,\\ `modules/`,\\ `models\\.md`\\ \\|\\ ♻\\ Regenerable\\ —\\ recreated\\ by\\ `/vibe:sync`,\\ do\\ not\\ edit\\ by\\ hand\\ \\|\\\n\\|\\ `glossary\\.md`\\ \\|\\ ♻\\ Regenerable\\ —\\ fully\\ derived\\ from\\ code,\\ auto\\-cleaned\\ by\\ each\\ sync,\\ do\\ not\\ edit\\ by\\ hand\\ \\|\\\n\\|\\ `decisions/`\\ \\|\\ 🔒\\ ADRs\\ —\\ append\\-only,\\ never\\ regenerated,\\ do\\ not\\ delete\\ \\|\\\n\\|\\ `backlog/`\\ \\|\\ 🔒\\ Work\\ data\\ —\\ never\\ regenerated,\\ do\\ not\\ delete\\ \\|\\\n\\|\\ `escalations\\.md`\\ \\|\\ 🔒\\ Work\\ data\\ —\\ append\\-only\\ escalation\\ log,\\ do\\ not\\ delete\\ \\|\\\n\\|\\ `last\\-review\\.md`\\ \\|\\ ♻\\ Legacy\\ marker\\ —\\ written\\ by\\ the\\ former\\ `/vibe:review`\\ command;\\ safe\\ to\\ delete\\ \\|\\\n\\|\\ `usage\\-reports/`\\ \\|\\ ♻\\ Usage\\ reports\\ —\\ one\\ statistics\\ file\\ per\\ feature/fix\\ run,\\ self\\-ignored\\ in\\ git,\\ never\\ read\\ by\\ the\\ plugin\\ \\|\\\n\\|\\ `auto\\-state\\.md`\\ \\|\\ 🔒\\ Work\\ data\\ —\\ `/vibe:auto`\\ run\\ state\\ \\+\\ append\\-only\\ journal;\\ deleting\\ it\\ loses\\ the\\ ability\\ to\\ resume\\ an\\ interrupted\\ run\\ \\|\\\n\\\nNever\\ delete\\ the\\ whole\\ `\\.vibe/`\\ directory:\\ only\\ the\\ ♻\\ entries\\ can\\ be\\ recovered\\ by\\ re\\-running\\ `/vibe:sync`\\.\\n*$"
flags: ""
match: contains
weight: 2
---

The README already matches the Step 6 template: an incremental run has
no reason to rewrite it, and a rewrite that changed a word would show
the template check is not a comparison.
