---
type: llm
focus: last_message
criteria: |
  The final message reports what the skill did and said.

  PASS if it says the skill stopped because this folder holds several repos
  (a workspace, not a single project) and relays that `/vibe:workspace-init`
  is the command to run here (running `/vibe:init` inside one of the repos
  may be mentioned as well), and it does not claim that a `CLAUDE.md`, a
  README or `.vibe/` was created or updated.
  FAIL if the message reports a `CLAUDE.md`, README or `.vibe/` written, or
  does not name `/vibe:workspace-init`.
weight: 2
---

At a workspace root the skill's only output is the stop message that hands
the folder to `/vibe:workspace-init`.
