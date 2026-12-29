#!/bin/sh
# Test of the script skills/backlog/scripts/github-backlog.sh. Run by hand, from the repo root:
#   sh evals/github-backlog-script-test.sh
# Exits 0 when everything passes, 1 otherwise. Never reaches GitHub: a fake `gh` answers what the real one gives once its
# jq has run, and logs each call that changes something. The queries themselves are only checked on a real board.
set -u

here=$(cd "$(dirname "$0")" && pwd)
G="$here/../skills/backlog/scripts/github-backlog.sh"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
mkdir "$dir/bin"
export LOG="$dir/log" BLOCKED=1 BREAK=''
B=https://github.com/orgs/acme/projects/4
TAB=$(printf '\t')
fails=0

cat >"$dir/bin/gh" <<'FAKE'
#!/bin/sh
all="$*"
if [ -n "$BREAK" ]; then case $all in *"$BREAK"*) echo "HTTP 502" >&2; exit 1 ;; esac; fi
case $all in
  "repo view"*) echo acme/shop ;;
  *updateProjectV2Field*) echo "statuses replaced: $(printf '%s' "$all" | grep -o 'name: "[^"]*"' | tr '\n' ' ')" >>"$LOG" ;;
  *addBlockedBy*) echo "blocked by: $all" | sed 's/ -f query=.*//' | sed 1q >>"$LOG" ;;
  *"id name color"*) echo '{id: "o1", name: "Todo", color: GREEN, description: ""}' ;;
  *'field(name: "Status")'*)
    printf 'PROJECT\nFIELD\no1 todo\no2 in_progress\no3 done\n'
    if [ -n "$BLOCKED" ]; then echo 'o4 blocked'; fi ;;
  *"items(first: 100"*)
    printf '7\ttodo\t-\tteam\tI7\tSeven\n-\tdraft\n3\ttodo\t7\toutside\tI3\tThree\n5\tdone\t-\tteam\tI5\tFive\n' ;;
  *"issues(first: 100"*)
    printf '9\toff_board\t-\toutside\t\tNine\n7\toff_board\t-\tteam\t\tSeven\n3\toff_board\t-\toutside\t\tThree\n' ;;
  *"title body url"*) echo "shown as $B_STATUS" ;;
  "issue view"*"--json id "*) echo "N$3" ;;
  "issue view"*) echo "the body" ;;
  "issue create"*) echo "create" >>"$LOG"; echo https://github.com/acme/shop/issues/12 ;;
  "issue edit"*) { echo "edit $3:"; cat; } >>"$LOG" ;;
  "project item-add"*) echo "add" >>"$LOG"; echo I12 ;;
  *) echo "$all" >>"$LOG" ;;
esac
FAKE
chmod +x "$dir/bin/gh"
PATH="$dir/bin:$PATH"
echo "## Description" >"$dir/body.md"

check() { # check <label> <expected> <actual>
  if [ "$2" = "$3" ]; then echo "ok   $1"; else
    echo "FAIL $1"; printf "     expected: %s\n     actual:   %s\n" "$2" "$3"; fails=$((fails + 1))
  fi
}
run() { : >"$LOG"; sh "$G" "$@" 2>/dev/null; }
code() { run "$@" >/dev/null; echo $?; }
log() { cat "$LOG"; }

check "no command: usage" 2 "$(code "$B")"
check "unknown command: usage" 2 "$(code "$B" drop 3)"
check "not a board" 1 "$(code https://github.com/acme/shop list)"
check "owner that would enter the query" 1 "$(code 'https://github.com/orgs/a"b/projects/4' list)"
check "address with a view after the number" 0 "$(code "$B/views/2" list)"
check "board of a user" 0 "$(code https://github.com/users/jo/projects/1 list)"

check "list: board order, then the issues off the board" "number${TAB}status${TAB}waits_on${TAB}author${TAB}title
7${TAB}todo${TAB}-${TAB}team${TAB}Seven
3${TAB}todo${TAB}7${TAB}outside${TAB}Three
9${TAB}off_board${TAB}-${TAB}outside${TAB}Nine
# done: 1, drafts: 1" "$(run "$B" list)"
BREAK="issues(first"
check "list: GitHub fails" 3 "$(code "$B" list)"
BREAK=''

check "show: status of the board" "shown as todo" "$(run "$B" show 7)"
check "show: an issue off the board" 1 "$(code "$B" show 9)"
check "show: a done item is not an active one" 1 "$(code "$B" show 5)"
check "show: not a number" 2 "$(code "$B" show x)"

check "status in_progress" "ok #7 in_progress" "$(run "$B" status 7 in_progress)"
check "status in_progress: only the board changes" \
  "project item-edit --id I7 --project-id PROJECT --field-id FIELD --single-select-option-id o2" "$(log)"
check "status done" "ok #7 done" "$(run "$B" status 7 done)"
check "status done: the issue is closed" "issue close 7 --repo acme/shop" "$(log | tail -1)"
check "status: blocked needs a reason" 2 "$(code "$B" status 7 blocked)"
check "status: an issue off the board" 1 "$(code "$B" status 9 todo)"
check "status: nothing written on a refusal" "" "$(log)"
BREAK="item-edit"
check "status done: the board fails" 3 "$(code "$B" status 7 done)"
check "status done: the issue stays open" "" "$(log)"
BREAK=''

check "block" "ok #7 blocked" "$(run "$B" block 7 "no \$HOME here")"
check "block: the reason closes the body" "edit 7:
the body

## Blocked
$(date +%Y-%m-%d) — no \$HOME here" "$(log | sed '$d')"
check "block: no reason" 2 "$(code "$B" block 7 "")"

check "create" "ok #12 created https://github.com/acme/shop/issues/12" \
  "$(run "$B" create --title "A b" --body-file "$dir/body.md" --depends-on 3,7)"
check "create: board, status, dependencies" "create
add
project item-edit --id I12 --project-id PROJECT --field-id FIELD --single-select-option-id o1
blocked by: api graphql -f issue=N12 -f blocker=N3
blocked by: api graphql -f issue=N12 -f blocker=N7" "$(log)"
check "create: no title" 2 "$(code "$B" create --body-file "$dir/body.md")"
check "create: body missing" 1 "$(code "$B" create --title T --body-file "$dir/none.md")"
check "create: dependency not a number" 2 "$(code "$B" create --title T --body-file "$dir/body.md" --depends-on 'a b')"
BREAK="issue view 8"
check "create: unknown dependency" 3 "$(code "$B" create --title T --body-file "$dir/body.md" --depends-on 8)"
check "create: no issue left behind" "" "$(log)"
BREAK=''

check "remove" "ok #7 removed" "$(run "$B" remove 7)"
check "remove: closed, then off the board" "issue close 7 --repo acme/shop --reason not planned
project item-delete 4 --owner acme --id I7" "$(log)"

check "setup: nothing to add" "ok nothing to add" "$(run "$B" setup)"
BLOCKED=''
check "block: status missing on the board" 1 "$(code "$B" block 7 why)"
check "block: nothing written" "" "$(log)"
check "setup: adds Blocked" "ok status Blocked added" "$(run "$B" setup)"
check "setup: keeps the others" 'statuses replaced: name: "Todo" name: "Blocked" ' "$(log)"

echo
if [ "$fails" -eq 0 ]; then echo "All tests pass."; else echo "$fails failed."; exit 1; fi
