#!/usr/bin/env bash
# Runs one eval in the container, then tokens.py on the same run.
# Usage: evals/docker/run.sh <case-glob> [extra `claude plugin eval` flags...]
# Example: evals/docker/run.sh feature-blocks-commit-on-failing-build --runs 1 --allow-tools Bash Write Edit
set -euo pipefail

case_glob="${1:?usage: run.sh <case-glob> [eval flags...]}"
shift

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
image="${VIBE_EVAL_IMAGE:-vibe-eval}"

if [ -z "${CLAUDE_CODE_OAUTH_TOKEN:-}" ] && [ -z "${ANTHROPIC_API_KEY:-}" ]; then
  echo "run.sh: set CLAUDE_CODE_OAUTH_TOKEN (from \`claude setup-token\`) or ANTHROPIC_API_KEY" >&2
  exit 1
fi

docker image inspect "$image" >/dev/null 2>&1 \
  || docker build -t "$image" "$repo/evals/docker"

out="evals/results/$(date +%Y%m%d-%H%M%S)-${case_glob//[^A-Za-z0-9_-]/_}"

# The harness passes one Read and one Edit deny per case folder under evals/ in
# a single --disallowed-tools argument; with 500+ cases it passes Linux's 128 KB
# per-argument cap and every run fails with E2BIG. The container therefore sees
# only the cases matching the glob, plus the shared files of evals/.
mkdir -p "$repo/evals/results"
mounts=(-v "$repo:/work" --tmpfs /work/evals)
matched=0
for entry in "$repo"/evals/*; do
  name="${entry##*/}"
  if [ -f "$entry/prompt.md" ]; then
    # shellcheck disable=SC2053  # the glob must match as a pattern
    [[ "$name" == $case_glob ]] || continue
    matched=$((matched + 1))
  fi
  mounts+=(-v "$entry:/work/evals/$name")
done
if [ "$matched" -eq 0 ]; then
  echo "run.sh: no case folder under evals/ matches '$case_glob'" >&2
  exit 1
fi

# seccomp=unconfined: bubblewrap needs user namespaces, which Docker's default
# seccomp profile blocks. systempaths=unconfined: without it, bubblewrap cannot
# mount /proc in its sandbox ("Can't mount proc on /newroot/proc"). The
# container itself is the isolation boundary.
docker run --rm \
  --security-opt seccomp=unconfined \
  --security-opt systempaths=unconfined \
  -e CLAUDE_CODE_OAUTH_TOKEN -e ANTHROPIC_API_KEY \
  "${mounts[@]}" \
  "$image" \
  bash -c '
    set -uo pipefail
    out="$1"; case_glob="$2"; shift 2
    claude plugin eval . --case "$case_glob" --scaffold --judge-model claude-sonnet-5-5 \
      --ablation none --keep-temp --trust-plugin --no-publish \
      --output-dir "$out" "$@"
    status=$?
    # No --cleanup: kept dirs die with the container (--rm). Copy each run traces
    # into the mounted output dir first, so they can be read afterwards.
    python3 - "$out" <<"PY"
import json, os, shutil, sys
out = sys.argv[1]
agg = json.load(open(os.path.join(out, "aggregate-result.json")))
os.makedirs(os.path.join(out, "traces"), exist_ok=True)
for c in agg["cases"]:
    for arm in c["arms"].values():
        for i, r in enumerate(arm):
            p = r.get("tracePath")
            if p and os.path.exists(p):
                shutil.copy(p, os.path.join(out, "traces", c["name"] + "-run" + str(i + 1) + ".jsonl"))
PY
    python3 evals/tokens.py "$out"
    exit $status
  ' _ "$out" "$case_glob" "$@"
