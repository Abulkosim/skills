#!/usr/bin/env bash
# What one person did on GitLab in one day, across every project: their merge requests touched
# that day (open, merged or closed) and the lines of their commits that day, plus branches they
# pushed with no merge request. Read only.
#
# usage: gitlab-day.sh [<username or name>] [<YYYY-MM-DD | today | yesterday>]
#   default: the glab user, today in the local time zone
# output: tab-separated lines, "mr" / "branch" / "total"; exit 1 when GitLab cannot be read.
set -euo pipefail

# GNU date is needed; macOS ships BSD date, so prefer gdate (coreutils) when present.
command -v gdate >/dev/null && date() { gdate "$@"; }

who="${1:-}"
day="$(date -d "${2:-today}" +%F)"
from="$(date -d "$day 00:00" +%s)"
to="$(date -d "$day + 1 day" +%s)"
since="$(date -u -d "@$from" +%FT%TZ)"

api() { glab api "$1"; }
# Every page of a list, as one JSON array.
list() { glab api --paginate "$1" | jq -s 'add // []'; }

if [[ -z "$who" ]]; then
  user="$(api user)"
else
  user="$(api "users?username=$who" | jq '.[0] // empty')"
  [[ -n "$user" ]] || user="$(api "users?search=$(jq -rn --arg s "$who" '$s|@uri')" | jq '.[0] // empty')"
fi
[[ -n "$user" ]] || { echo "no GitLab user matches '$who'" >&2; exit 1; }
uid="$(jq -r .id <<<"$user")"
printf 'user\t%s\t%s\t%s\n' "$(jq -r .username <<<"$user")" "$(jq -r .name <<<"$user")" "$day"

in_day() { local t; t="$(date -d "$1" +%s)"; (( t >= from && t < to )); }

# Sum the non-merge commits of the day among the given commit list (JSON array on stdin).
# The stats need one call per commit: 8 at a time, or a busy day takes minutes.
count() { # $1 = project id
  local sha date parents shas=()
  while IFS=$'\t' read -r sha date parents; do
    (( parents > 1 )) && continue
    in_day "$date" || continue
    shas+=("$sha")
  done < <(jq -r '.[] | "\(.id)\t\(.committed_date)\t\(.parent_ids | length)"')
  (( ${#shas[@]} )) || { printf '0\t0\t0\n'; return; }
  printf '%s\n' "${shas[@]}" \
    | xargs -P 8 -I{} bash -o pipefail -c "glab api \"\$1\" | jq -ce .stats" _ "projects/$1/repository/commits/{}" \
    | jq -rs '"\(length)\t\(map(.additions) | add)\t\(map(.deletions) | add)"'
}

tn=0 ta=0 td=0
declare -A seen=()
# No updated_before: a merge request merged that day and commented on later would be lost. A row is kept
# only when it was opened, merged or closed that day, or got commits that day.
mrs="$(list "merge_requests?scope=all&state=all&author_id=$uid&updated_after=$since&per_page=100")"
while IFS=$'\t' read -r pid iid ref state branch created merged closed title url; do
  seen["$pid:$branch"]=1
  totals="$(list "projects/$pid/merge_requests/$iid/commits?per_page=100" | count "$pid")" || exit 1
  read -r n a d <<<"$totals"
  event=updated
  [[ "$created" != null ]] && in_day "$created" && event=opened
  [[ "$merged" != null ]] && in_day "$merged" && event=merged
  [[ "$closed" != null ]] && in_day "$closed" && event=closed
  [[ "$event" == updated && "$n" == 0 ]] && continue
  tn=$((tn + n)); ta=$((ta + a)); td=$((td + d))
  printf 'mr\t%s\t%s\t%s\t%d commits\t+%d -%d\t%s\t%s\n' "$ref" "$state" "$event" "$n" "$a" "$d" "$title" "$url"
done < <(jq -r '.[] | [.project_id, .iid, .references.full, .state, .source_branch, .created_at, .merged_at, .closed_at, .title, .web_url] | map(tostring) | @tsv' <<<"$mrs")

# Branches pushed that day with no merge request yet: their own commits against the default branch.
events="$(list "users/$uid/events?action=pushed&after=$(date -d "$day - 3 days" +%F)&before=$(date -d "$day + 3 days" +%F)&per_page=100")"
while IFS=$'\t' read -r pid branch pushed; do
  [[ -n "${seen["$pid:$branch"]:-}" ]] && continue
  in_day "$pushed" || continue
  seen["$pid:$branch"]=1
  project="$(api "projects/$pid")"
  base="$(jq -r .default_branch <<<"$project")"
  [[ "$branch" == "$base" || "$branch" =~ ^(develop|master|main)$ ]] && continue
  branch_mrs="$(api "projects/$pid/merge_requests?source_branch=$(jq -rn --arg s "$branch" '$s|@uri')" | jq length)"
  [[ "$branch_mrs" == 0 ]] || continue
  cmp="$(api "projects/$pid/repository/compare?from=$base&to=$(jq -rn --arg s "$branch" '$s|@uri')" 2>/dev/null)" || continue
  totals="$(jq '.commits' <<<"$cmp" | count "$pid")" || exit 1
  read -r n a d <<<"$totals"
  (( n > 0 )) || continue
  tn=$((tn + n)); ta=$((ta + a)); td=$((td + d))
  printf 'branch\t%s\t%s\t%d commits\t+%d -%d\n' "$(jq -r .path_with_namespace <<<"$project")" "$branch" "$n" "$a" "$d"
done < <(jq -r '.[] | select(.push_data.ref_type == "branch" and .push_data.ref != null) | [.project_id, .push_data.ref, .created_at] | @tsv' <<<"$events" | sort -u)

printf 'total\t%d commits\t+%d -%d\n' "$tn" "$ta" "$td"
