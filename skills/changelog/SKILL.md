---
name: changelog
description: Update CHANGELOG.md (Keep a Changelog format) from git history since the last tag — entries land under [Unreleased]; cutting a version is /vibe:release's job
argument-hint: "(no arguments)"
version: 1.5.1
model: claude-sonnet-5-5
---

# /vibe:changelog — CHANGELOG.md Updater

Bring `## [Unreleased]` in `CHANGELOG.md` up to date with the git history ([Keep a Changelog](https://keepachangelog.com/en/1.1.0/)). Never create a version section.

## Step 1 — Read the current state

`CHANGELOG.md` if it exists (current `[Unreleased]` entries); the latest version tag — `git tag --list 'v[0-9]*' '[0-9]*' --merged HEAD --sort=-version:refname | head -1`, the patterns matter, `--sort` alone puts a `deploy-…` or `vnext` tag first, and so does `--merged HEAD`: a version tagged on another branch (`v2.0.0` on `main`, seen from a `1.x` maintenance branch) is not in this history and would leave the branch's own released commits in the range; a pre-release tag (`v1.3.0-rc.1`) sorts above its final version: skip it when `v1.3.0` is also tagged, its commits are released; the commits since it (`git log <tag>..HEAD --oneline --no-merges`, or the whole history when there is no version tag).

## Step 2 — Classify the commits

| Commit pattern | Category |
|---|---|
| `feat:`, `add`, `new`, `implement` | Added |
| `refactor:`, `update`, `change`, `improve`, `migrate` | Changed |
| `deprecate` | Deprecated |
| `remove`, `drop`, `delete` | Removed |
| `fix:`, `bug`, `patch`, `correct`, `repair` | Fixed |
| `security`, `vuln`, `cve` | Security |

- The type prefix decides when there is one (`fix: remove stale sessions` is a fix, `chore(ci): fix flaky cache` housekeeping); the bare keywords classify messages without a prefix. A message that matches nothing (`Monday changes`) is classified from its diff (`git show <sha>`).
- Write each entry as its user-facing impact, not the commit wording: no function, file or other internal name, not even in backticks — a command, flag, endpoint or setting the user types may be named.
- **Skip a commit an existing `[Unreleased]` entry already covers** (`/vibe:feature` and `/vibe:fix` write theirs at implementation time) — and, when no tag scoped the range, one a released section already covers.
- The one merge that counts: when the branch it brought in (`git log <merge>^1..<merge>^2`; merges listed by `git log --merges <tag>..HEAD`) holds only throwaway commits (`wip`, `fixup`, `typo`), the merge is the change — classify its message, a pull-request title, or failing that its diff (`git diff <merge>^1 <merge>`).
- A revert cancels its target: when the reverted commit is in the range, drop both and remove the `[Unreleased]` entry written for it, if any; when the target was released, the revert is the change — Removed for a feature taken back, Fixed for a regression undone.
- A fix to a change still in the range gets no entry of its own: no released user met that bug, the change's entry covers it. Judge each fix by the code it touches (`git show <sha>`), not by its wording: a fix to code already released keeps its Fixed entry.
- Discard noise: merges, version bumps, `chore:` housekeeping unless significant, `wip:` partial work (the finished change arrives in a later `feat:`/`fix:` commit with its own entry), and any commit with no user-visible effect whatever its prefix — a refactor that changes nothing observable, tests, CI, formatting, dependency bumps, a documentation typo.

## Step 3 — Write

Add the new entries under `## [Unreleased]`, grouped by category in the table's order; leave versioned sections untouched. Create whichever is missing — the file with the Keep a Changelog header, the `## [Unreleased]` heading above the first version section, the category heading — never a second `[Unreleased]`: a heading that already plays that part under another spelling (`## Unreleased`, `## [unreleased]`) is the section, fill it and keep its spelling. With no entry to add, create nothing, neither the file nor a heading: a caller that finds `[Unreleased]` empty or absent after this skill stops there and counts on an unchanged tree.

## Step 4 — Report

Short, plain sentences: commits processed, kept vs discarded, categories populated — or that nothing was written (the file left as is, or not created when there was none), when every commit was covered or noise. When the tag that scoped the range has no section of its own in the file, say so: its commits are before the range and nobody has written them up, and that section is not this skill's to create. Don't print the file unless asked.
