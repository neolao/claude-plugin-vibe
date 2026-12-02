# 003 — Owners control the project lifecycle

## Status
Accepted (2026-08-14)

## Context
Members asked to delete projects they created; two shared projects were lost that way.

## Decision
Only a project's owners may change its lifecycle: archive it, restore it, delete it. Members never see these actions.

## Consequences
Every lifecycle action checks the `owner` role server-side; the buttons are hidden for members.
