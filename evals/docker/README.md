# Running evals in Docker

On a Mac with Docker Desktop, `~/.docker` holds symlinks (`cli-plugins/`,
`bin/lib/`). The eval sandbox then refuses every case that grants `Bash`:

> the Docker (~/.docker, DOCKER_CONFIG) credential store on this machine holds
> a symbolic link inside it … a Bash-granting evaluation cannot run here

The container has no `~/.docker`, so those cases run there. Cases without
`Bash` can still run on the host with the usual command.

## One-time setup

1. Docker Desktop running.
2. A long-lived token: run `claude setup-token` on the host and keep the
   token it prints. Never write it in a file of this repo.

The image builds itself on the first `run.sh` call. To rebuild it (new Claude
Code version): `docker build --no-cache -t vibe-eval evals/docker`.

## Running a case

From the repo root:

```bash
export CLAUDE_CODE_OAUTH_TOKEN=<token>   # or ANTHROPIC_API_KEY
evals/docker/run.sh <case-glob> [extra eval flags]
```

From a Claude Code session (desktop app, scheduled task), the variable does
not reach the environment of Bash commands: the app does not pass it on, only
`~/.zshrc` provides it. Go through an interactive shell instead:

```bash
zsh -ic 'cd ~/workspace/claude-plugin-vibe && evals/docker/run.sh <case-glob> --allow-tools <case tools>'
```

Without `zsh -ic`, `run.sh` stops on its "set CLAUDE_CODE_OAUTH_TOKEN…"
message.

`run.sh` adds the canonical flags (`--scaffold --judge-model claude-sonnet-5-5
--ablation none --keep-temp --trust-plugin --no-publish`). Pass the rest:
`--runs 1` for a validation run, the case's `--allow-tools`, and
`--model claude-sonnet-5-5` for an agent case.

```bash
evals/docker/run.sh review-tests-finds-violations --runs 1 --allow-tools Bash
```

It prints the eval table, then the `Tokens in/out` line of `tokens.py` for the
same run. The kept temp dirs live in the container's
`/tmp`, so `tokens.py` must run inside the same `docker run`: `run.sh` does
that. Results land in `evals/results/<timestamp>-<case>/` (gitignored).

## Notes

- `--security-opt seccomp=unconfined` is needed: the Bash sandbox uses
  bubblewrap, which needs user namespaces that Docker's default seccomp
  profile blocks.
- `--security-opt systempaths=unconfined` is needed too: without it,
  bubblewrap cannot mount `/proc` in its sandbox (`bwrap: Can't mount proc
  on /newroot/proc`) and every Bash call fails.
- The image pins Claude Code `2.1.290` (`ARG CLAUDE_CODE_VERSION` in the
  `Dockerfile`). From `2.1.305` on (checked 2026-10-29, `2.1.312` too), the Bash
  sandbox is read-only for the workspace: `touch ./x`, `git tag` or `sed -i` fail
  with "Read-only file system", and a file written to `/tmp` by one Bash call is
  gone in the next. Every case whose skill writes through Bash (`release-*`,
  `publish-*`, `usage-report-*`) then scores near 0 for a reason unrelated to the
  skill (`release-tags-the-release-commit`: 0.33 on `2.1.305`, 0.89 on `2.1.290`).
  Do not bump the pin without re-running one such case. To try another version
  without touching the default image: `docker build --build-arg
  CLAUDE_CODE_VERSION=<v> -t vibe-eval-<v> evals/docker`, then
  `VIBE_EVAL_IMAGE=vibe-eval-<v> evals/docker/run.sh …`.
- The repo is mounted at `/work`, not copied: edits on the host apply to the
  next run without rebuilding. They also reach a run already in progress: a skill
  or agent file edited on the host while a run is going is read by that run
  whenever it loads the file (a sub-agent's nested skill loads late). Wait for
  every run of a target to finish before editing the target for its next try.
- The container runs Linux: a fixture that assumes macOS tools (BSD `sed`,
  `open`) behaves differently there.
- The container sees only the case folders matching the glob under
  `evals/` (plus its shared files: `results/`, `tokens.py`…), not the whole
  `evals/`. The harness passes a `Read(...)` and an `Edit(...)` deny per case
  folder in one `--disallowed-tools` argument; past ~500 cases it went over
  Linux's 128 KB per-argument cap and every run failed in 4 s at $0 with
  `E2BIG: argument list too long, posix_spawn '…/claude.exe'` (seen
  2026-12-07, found with `strace -f -e trace=execve` in the container). macOS
  has no per-argument cap, so host runs are not affected. A side effect: the
  `✗ <case>: invalid YAML frontmatter` lines of unrelated cases no longer show
  in a Docker run; list them on the host with `--case zz-no-such-case`.
- The sandbox home (`/tmp/claude-eval-…/home`, parent of the run's `cwd`) is
  itself a git repo in the container: `git rev-parse --show-toplevel` run in
  `cwd` prints that home, and `cwd` shows as `?? ./` in its status (seen
  2026-12-10 on the `workspace-init-*` cases, every run). A skill that treats
  "inside a git work tree" as a reason to stop can then stop on 1 run of 3 for
  no reason in the case. `workspace-init` 1.3.1 ignores an enclosing repo that
  tracks nothing under `cwd` (`git ls-files -- .` empty), which is also the
  real-world dotfiles-repo-in-`$HOME` case; check the trace's first
  `rev-parse` before reading such a stop as a regression.
- Run one case per `run.sh` call when its cost goes into history.md. A grouped
  run (`run.sh 'usage-report-*' -j 5`, seen 2026-12-11) gave the same agent
  tokens and agent cost as single-case runs, but the sonnet judge cost 2 to 3
  times more per run ($0.20–0.56 instead of $0.10–0.20 on the same graders).
  Its totals are then higher for a reason unrelated to the target, and a
  cost-cut attempt measured that way is lost before it starts. Read
  `judgeCostUsd` per run in `aggregate-result.json` to tell the two apart.
