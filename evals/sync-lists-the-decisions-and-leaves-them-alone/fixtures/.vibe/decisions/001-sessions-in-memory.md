---
status: accepted
date: 2026-11-02
---
# 001 — Sessions stay in memory

## Context
Logins are rare and the service runs as a single process.

## Decision
`src/auth` keeps sessions in a module-level map; no session store is added.

## Consequences
A restart logs every user out. Revisit if the service ever runs on more than one process.
