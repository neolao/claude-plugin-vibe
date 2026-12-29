#!/bin/sh
# Backlog kept in GitHub issues, ordered by a GitHub Projects board (see ../storage.md).
# POSIX sh + the GitHub CLI, whose built-in jq reads the answers: no jq to install.
#
#   github-backlog.sh <board URL> list
#   github-backlog.sh <board URL> show <n>
#   github-backlog.sh <board URL> create --title T --body-file F [--depends-on 3,5]
#   github-backlog.sh <board URL> status <n> todo|in_progress|done
#   github-backlog.sh <board URL> block <n> <reason>
#   github-backlog.sh <board URL> remove <n>
#   github-backlog.sh <board URL> setup
#
# The repository is the one of the current directory.
# Exit: 0 = done, 1 = refused (nothing changed), 2 = usage error, 3 = GitHub did not do it (its message is above).
set -u
export GH_PROMPT_DISABLED=1 NO_COLOR=1

usage() {
  echo "usage: github-backlog.sh <board URL> list|show|create|status|block|remove|setup … (see the header of the script)" >&2
  exit 2
}
refuse() { echo "refused: $*" >&2; exit 1; }
failed() { echo "failed: $*" >&2; exit 3; }
is_number() { case $1 in '' | *[!0-9]*) return 1 ;; esac; }

[ $# -ge 2 ] || usage
BOARD=${1%/}
CMD=$2
shift 2

# https://github.com/orgs/<owner>/projects/<n> or https://github.com/users/<owner>/projects/<n>
rest=${BOARD#https://github.com/}
case $rest in
  orgs/*/projects/*) OWNER_KIND=organization rest=${rest#orgs/} ;;
  users/*/projects/*) OWNER_KIND=user rest=${rest#users/} ;;
  *) refuse "not the address of a GitHub Projects board: $BOARD" ;;
esac
OWNER=${rest%%/*}
rest=${rest#*/projects/}
BOARD_NUMBER=${rest%%/*}
case $OWNER in '' | *[!A-Za-z0-9-]*) refuse "not the address of a GitHub Projects board: $BOARD" ;; esac
is_number "$BOARD_NUMBER" || refuse "not the address of a GitHub Projects board: $BOARD"

command -v gh >/dev/null 2>&1 || refuse "the GitHub CLI (gh) is not installed"
B_REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner) || failed "no GitHub repository found for the current directory"
export B_REPO

# The four statuses, in the words of the backlog; any other column of the board keeps its own name.
STATUS_WORD='def word: if . == null then "none" else (ascii_downcase | if . == "in progress" then "in_progress" else . end) end;'
# An issue of the same repository is `3`, one of another repository `owner/name#3`.
REFERENCE='def ref: if .repository.nameWithOwner == env.B_REPO then "\(.number)" else "\(.repository.nameWithOwner)#\(.number)" end;'
AUTHOR='def author: if IN("OWNER", "MEMBER", "COLLABORATOR") then "team" else "outside" end;'

# Sets PROJECT_ID, FIELD_ID and OPTIONS (one `<option id> <status word>` per line).
read_board() {
  board=$(gh api graphql -f owner="$OWNER" -F number="$BOARD_NUMBER" -f query="
    query(\$owner: String!, \$number: Int!) { $OWNER_KIND(login: \$owner) { projectV2(number: \$number) {
      id field(name: \"Status\") { ... on ProjectV2SingleSelectField { id options { id name } } } } } }" \
    --jq "$STATUS_WORD .data.$OWNER_KIND.projectV2 | .id, .field.id, (.field.options[]? | \"\(.id) \(.name | word)\")") ||
    failed "the board $BOARD cannot be read (access to boards: gh auth refresh -s project)"
  PROJECT_ID=$(printf '%s\n' "$board" | sed -n 1p)
  FIELD_ID=$(printf '%s\n' "$board" | sed -n 2p)
  OPTIONS=$(printf '%s\n' "$board" | sed 1,2d)
  [ -n "$FIELD_ID" ] || refuse "the board has no Status field"
}

option_of() { # option_of <status word>
  option=$(printf '%s\n' "$OPTIONS" | sed -n "s/^\([^ ]*\) $1\$/\1/p" | sed 1q)
  if [ -z "$option" ]; then
    case $1 in
      todo) refuse "the board has no status named Todo: rename one of its statuses" ;;
      in_progress) refuse "the board has no status named In Progress: rename one of its statuses" ;;
      done) refuse "the board has no status named Done: rename one of its statuses" ;;
      *) refuse "the board has no status named Blocked: run setup" ;;
    esac
  fi
  printf '%s' "$option"
}

# Sets ITEMS: `number status waits_on author item_id title`, tab-separated, in the order of the board. A draft has no number.
# Read from the board, never from the issue: GitHub leaves out the boards of another owner there.
read_items() {
  ITEMS=$(gh api graphql --paginate -f owner="$OWNER" -F number="$BOARD_NUMBER" -f query="
    query(\$owner: String!, \$number: Int!, \$endCursor: String) { $OWNER_KIND(login: \$owner) { projectV2(number: \$number) {
      items(first: 100, after: \$endCursor) { pageInfo { hasNextPage endCursor } nodes { id isArchived
        fieldValueByName(name: \"Status\") { ... on ProjectV2ItemFieldSingleSelectValue { name } }
        content { __typename ... on Issue { number title state authorAssociation repository { nameWithOwner }
          blockedBy(first: 50) { nodes { number state repository { nameWithOwner } } } } } } } } } }" \
    --jq "$STATUS_WORD $REFERENCE $AUTHOR .data.$OWNER_KIND.projectV2.items.nodes[] | select(.isArchived | not)
      | .id as \$id | (.fieldValueByName.name | word) as \$status | .content
      | if .__typename == \"DraftIssue\" then [\"-\", \"draft\"]
        elif .__typename != \"Issue\" or .repository.nameWithOwner != env.B_REPO then empty
        else [.number, (if .state == \"CLOSED\" then \"done\" else \$status end),
          ([.blockedBy.nodes[] | select(.state == \"OPEN\") | ref] | join(\",\") | if . == \"\" then \"-\" else . end),
          (.authorAssociation | author), \$id, .title] end | @tsv") ||
    failed "the board $BOARD cannot be read (access to boards: gh auth refresh -s project)"
}

item_field() { # item_field <n> <column>
  printf '%s\n' "$ITEMS" | awk -F '\t' -v n="$1" -v column="$2" '$1 == n { print $column; exit }'
}

find_item() { # sets ITEM_ID
  is_number "$1" || usage
  read_items
  ITEM_ID=$(item_field "$1" 5)
  [ -n "$ITEM_ID" ] || refuse "issue #$1 is not on the board"
}

issue_id() { # issue_id <n>
  gh issue view "$1" --repo "$B_REPO" --json id --jq .id
}

set_status() { # set_status <item id> <option id>
  gh project item-edit --id "$1" --project-id "$PROJECT_ID" --field-id "$FIELD_ID" --single-select-option-id "$2" >/dev/null
}

cmd_list() {
  [ $# -eq 0 ] || usage
  read_items
  issues=$(gh api graphql --paginate -f owner="${B_REPO%/*}" -f name="${B_REPO#*/}" -f query='
    query($owner: String!, $name: String!, $endCursor: String) { repository(owner: $owner, name: $name) {
      issues(first: 100, after: $endCursor, states: OPEN) { pageInfo { hasNextPage endCursor } nodes {
        number title authorAssociation } } } }' \
    --jq "$AUTHOR"' .data.repository.issues.nodes[] | [.number, "off_board", "-", (.authorAssociation | author), "", .title] | @tsv') ||
    failed "the issues of $B_REPO cannot be read"
  printf 'number\tstatus\twaits_on\tauthor\ttitle\n'
  # The board comes first: an open issue it already showed is not off the board.
  printf '%s\n%s\n' "$ITEMS" "$issues" | awk -F '\t' -v OFS='\t' '
    $2 == "draft" { drafts++; next }
    !NF || ($1 in shown) { next }
    { shown[$1] = 1 }
    $2 == "done" { done++; next }
    { print $1, $2, $3, $4, $6 }
    END { printf "# done: %d, drafts: %d\n", done, drafts }'
}

cmd_show() {
  [ $# -eq 1 ] || usage
  is_number "$1" || usage
  read_items
  status=$(item_field "$1" 2)
  [ -n "$status" ] || refuse "issue #$1 is not on the board: it has to be placed there first"
  [ "$status" != done ] || refuse "issue #$1 is already done"
  B_STATUS=$status gh api graphql -f owner="${B_REPO%/*}" -f name="${B_REPO#*/}" -F number="$1" -f query='
    query($owner: String!, $name: String!, $number: Int!) { repository(owner: $owner, name: $name) { issue(number: $number) {
      title body url authorAssociation
      blockedBy(first: 50) { nodes { number state repository { nameWithOwner } } } } } }' \
    --jq "$REFERENCE $AUTHOR"' .data.repository.issue
      | "---", "status: \(env.B_STATUS)",
        "depends_on: [\([.blockedBy.nodes[] | ref] | join(", "))]",
        "waits_on: [\([.blockedBy.nodes[] | select(.state == "OPEN") | ref] | join(", "))]",
        "author: \(.authorAssociation | author)", "url: \(.url)", "---", "# \(.title)", "", (.body | gsub("\r"; ""))' ||
    failed "issue #$1 of $B_REPO cannot be read"
}

cmd_create() {
  title='' body_file='' depends_on=''
  while [ $# -gt 0 ]; do
    [ $# -ge 2 ] || usage
    case $1 in
      --title) title=$2 ;;
      --body-file) body_file=$2 ;;
      --depends-on) depends_on=$2 ;;
      *) usage ;;
    esac
    shift 2
  done
  [ -n "$title" ] && [ -n "$body_file" ] || usage
  [ -r "$body_file" ] || refuse "cannot read $body_file"
  case $depends_on in *[!0-9,]*) usage ;; esac
  read_board
  todo=$(option_of todo) || exit 1
  # Read first: an unknown dependency must not leave an issue behind.
  blockers=''
  for number in $(printf '%s' "$depends_on" | tr ',' ' '); do
    blocker=$(issue_id "$number") || failed "issue #$number of $B_REPO cannot be read: nothing was created"
    blockers="$blockers $blocker"
  done
  url=$(gh issue create --repo "$B_REPO" --title "$title" --body-file "$body_file") || failed "the issue was not created"
  number=${url##*/}
  echo "ok #$number created $url"
  item=$(gh project item-add "$BOARD_NUMBER" --owner "$OWNER" --url "$url" --format json --jq .id) ||
    failed "#$number exists but is not on the board: add it there by hand"
  set_status "$item" "$todo" || failed "#$number is on the board without a status"
  [ -n "$blockers" ] || return 0
  issue=$(issue_id "$number") || failed "#$number exists but what it depends on is not recorded"
  for blocker in $blockers; do
    gh api graphql -f issue="$issue" -f blocker="$blocker" -f query='
      mutation($issue: ID!, $blocker: ID!) { addBlockedBy(input: { issueId: $issue, blockingIssueId: $blocker }) { clientMutationId } }' \
      >/dev/null || failed "#$number exists but not all it depends on is recorded"
  done
}

cmd_status() {
  [ $# -eq 2 ] || usage
  case $2 in todo | in_progress | done) ;; *) usage ;; esac
  read_board
  option=$(option_of "$2") || exit 1
  find_item "$1"
  set_status "$ITEM_ID" "$option" || failed "the status of #$1 did not change"
  if [ "$2" = done ]; then
    gh issue close "$1" --repo "$B_REPO" >/dev/null || failed "#$1 is done on the board but still open"
  fi
  echo "ok #$1 $2"
}

cmd_block() {
  [ $# -eq 2 ] && [ -n "$2" ] || usage
  read_board
  option=$(option_of blocked) || exit 1
  find_item "$1"
  body=$(gh issue view "$1" --repo "$B_REPO" --json body --jq .body) || failed "issue #$1 of $B_REPO cannot be read"
  printf '%s\n\n## Blocked\n%s — %s\n' "$body" "$(date +%Y-%m-%d)" "$2" |
    gh issue edit "$1" --repo "$B_REPO" --body-file - >/dev/null || failed "the reason was not written on #$1"
  set_status "$ITEM_ID" "$option" || failed "the reason is written on #$1 but its status did not change"
  echo "ok #$1 blocked"
}

cmd_remove() {
  [ $# -eq 1 ] || usage
  read_board
  find_item "$1"
  # Closed as not planned rather than deleted: the discussion stays, and nothing waits on a closed issue.
  gh issue close "$1" --repo "$B_REPO" --reason "not planned" >/dev/null || failed "#$1 was not closed"
  gh project item-delete "$BOARD_NUMBER" --owner "$OWNER" --id "$ITEM_ID" >/dev/null || failed "#$1 is closed but still on the board"
  echo "ok #$1 removed"
}

cmd_setup() {
  [ $# -eq 0 ] || usage
  read_board
  for status in todo in_progress done; do
    option_of "$status" >/dev/null || exit 1
  done
  if printf '%s\n' "$OPTIONS" | grep -q ' blocked$'; then
    echo "ok nothing to add"
    return 0
  fi
  # The list of statuses is replaced as a whole: each one is sent back with its id, or its items would lose it.
  statuses=$(gh api graphql -f id="$FIELD_ID" -f query='
    query($id: ID!) { node(id: $id) { ... on ProjectV2SingleSelectField { options { id name color description } } } }' \
    --jq '[.data.node.options[] | "{id: \(.id | tojson), name: \(.name | tojson), color: \(.color), description: \(.description | tojson)}"] | join(", ")') ||
    failed "the statuses of the board cannot be read"
  gh api graphql -f id="$FIELD_ID" -f query="
    mutation(\$id: ID!) { updateProjectV2Field(input: { fieldId: \$id, singleSelectOptions: [$statuses,
      {name: \"Blocked\", color: RED, description: \"Set aside with its reason\"}] }) { clientMutationId } }" >/dev/null ||
    failed "the status Blocked was not added"
  echo "ok status Blocked added"
}

case $CMD in
  list | show | create | status | block | remove | setup) "cmd_$CMD" "$@" ;;
  *) usage ;;
esac
