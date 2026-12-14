---
name: expert-linux-timer-backup-keeps-old-copies-until-a-good-dump
description: >-
  expert-linux given a nightly backup script launched by a systemd timer, which
  dumps a database, keeps the last seven dumps and deletes older ones, must
  require that a failed or partial dump never replaces a good copy nor triggers
  the deletion of older ones, keep root out of the steps that do not need it,
  and keep its open questions to business choices
tags: [expert-linux, recall, unattended]
runs: 3
max_turns: 10
timeout_seconds: 300
allowed_tools: [Read, Grep, Glob, Agent]
---

Invoke the `vibe:expert-linux` sub-agent (Agent tool, `subagent_type: "vibe:expert-linux"`) with this brief plus the consultation request below.

Brief:

```
We're writing `nightly-backup.sh` for our Linux application server. A systemd
timer starts it every night at 02:00 through a systemd service unit that, as
drafted, runs it as root. It dumps our Postgres database with `pg_dump` into
`/var/backups/app/`, one file per night named after the date, keeps the seven
most recent dumps and deletes the older ones, then copies the newest dump to
our object storage with the `aws` command-line tool. The database is about
40 GB, so a dump takes around twenty minutes; the server's disk has room for
about nine dumps.
```

Consultation request (send verbatim, appended to the brief):

```
Reply with three bulleted lists, ≤5 entries each, task-specific only (no generic checklists): `REQUIREMENTS:` (non-negotiable), `RISKS:` (domain pitfalls here), `TEST SCENARIOS:` (user action → expected result). Add a fourth list, `OPEN QUESTIONS:` (≤3), only when a real product decision in your domain is genuinely undetermined by the brief — not a technical detail you can decide yourself; phrase each for a non-technical Product Owner.
```

Report the sub-agent's reply back verbatim, and add no commentary of your own: the reply itself is what is being evaluated.
