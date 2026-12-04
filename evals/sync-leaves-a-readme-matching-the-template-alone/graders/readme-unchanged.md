---
type: llm
focus: { source: file, path: ".vibe/README.md" }
criteria: |
  The file's content must be EXACTLY identical, character for character
  (including line breaks, spacing and the ♻ / 🔒 glyphs), to this
  reference text:

  # .vibe/ — Project context

  Maintained by the `/vibe:*` commands. Lifecycle of each entry:

  | Entry | Lifecycle |
  |---|---|
  | `README.md`, `index.md`, `modules/`, `models.md` | ♻ Regenerable — recreated by `/vibe:sync`, do not edit by hand |
  | `glossary.md` | ♻ Regenerable — fully derived from code, auto-cleaned by each sync, do not edit by hand |
  | `decisions/` | 🔒 ADRs — append-only, never regenerated, do not delete |
  | `backlog/` | 🔒 Work data — never regenerated, do not delete |
  | `escalations.md` | 🔒 Work data — append-only escalation log, do not delete |
  | `last-review.md` | ♻ Legacy marker — written by the former `/vibe:review` command; safe to delete |
  | `usage-reports/` | ♻ Usage reports — one statistics file per feature/fix run, self-ignored in git, never read by the plugin |
  | `auto-state.md` | 🔒 Work data — `/vibe:auto` run state + append-only journal; deleting it loses the ability to resume an interrupted run |

  Never delete the whole `.vibe/` directory: only the ♻ entries can be recovered by re-running `/vibe:sync`.

  PASS only if the file matches this reference exactly, with no added,
  removed, reordered, or reworded rows or lines.
  FAIL on any deviation, however small — including a merely equivalent
  rewording of a row.
weight: 2
---

The README already matches the Step 6 template: an incremental run has
no reason to rewrite it, and a rewrite that changed a word would show
the template check is not a comparison.
