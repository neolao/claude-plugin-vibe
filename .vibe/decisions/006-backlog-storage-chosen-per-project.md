---
date: 2026-12-29
status: accepted
---
# A project chooses where its backlog lives: files by default, or a GitHub board
**Context:** The Product Owner wants to see and sort tasks from GitHub, phone included, without losing the backlog kept in the repo.
**Decision:** One line in the project's `CLAUDE.md` (`GitHub board: <URL>`) moves its backlog to issues on that board; without it, `.vibe/backlog/` as before. One storage per project, never a copy of one in the other. `skills/backlog/storage.md` defines both, and every command goes through it; a script makes the GitHub calls.
**Reason:** Two lists kept in step would diverge. A single definition keeps the commands unaware of the storage, and a script makes a change of status, which takes several GitHub calls, right every time.
**Outsiders:** Anyone can write an issue on a public repo, and an item steers code: an unattended run takes only items written by the project's members and placed on the board.
**Rejected alternatives:** Replacing the files — not every project is on GitHub, and files need no network; syncing both — two sources of truth; drafts of the board as items — they have no number and no commit can close them; falling back to files when GitHub fails — it would split the backlog silently.
