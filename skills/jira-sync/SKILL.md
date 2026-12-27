---
name: jira-sync
description: >-
  For the merge requests I authored that merged since a date, in every GitLab
  project, post a short non-technical comment on each Jira ticket and move its
  card, skipping what is already done. Also moves to the released status every
  ticket whose merged work is now in a release tag on the release branch. Shows
  one plan table and writes nothing until I say yes. Use for /jira-sync,
  "update jira for what I merged", "sync jira", "post on the tasks", "change
  their status".
disable-model-invocation: true
argument-hint: "[today | yesterday | YYYY-MM-DD]"
---

# /jira-sync

Merged MRs → ticket comment + card move. Plan first, write after yes.

```
list my merged MRs → key per MR → decide each row → ONE table → wait for yes → comment, transition → same table, done
```

## Setup (find once per session, never guess)

- **GitLab host:** from `git remote get-url origin`, or `$GITLAB_HOST`, or ask.
  Default `https://gitlab.com`.
- **GitLab token:** `$GITLAB_TOKEN`, else `glab api` when
  `glab` is installed, else the GitLab MCP for single reads. Never print a token.
- **Jira:** the Atlassian MCP. Site from `getAccessibleAtlassianResources`; the
  current user from `atlassianUserInfo`.
- **Ticket keys:** the project keys this sync handles, from the user or from the
  keys found in branch names (pattern `[A-Z][A-Z0-9]+-[0-9]+`). Ask once which
  keys to **never** touch (for example client or service desk projects) and
  skip those: no comment, no move.
- **Branches per project:**
  - project has `develop`: `develop` = integration; `master` or `main` = release.
  - project has no `develop`: its default branch = integration, and it has no
    separate release branch.
- **Status flow:** ask once, or read the board's transitions. Default: integration
  merge → **Ready for deployment**; release → **Deployed**. Already done = those
  two and any "Won't do" / "Done" status. Deployed is past Ready for deployment.
- A release often reaches the release branch with no MR (`git flow release
  finish` pushes `master` and the tags directly). Step 2 never sees it; step 2b
  finds released work by its tag instead:
  `GET /projects/:id/repository/commits/<merge sha>/refs?type=tag` lists the
  tags that contain the merge, `?type=branch` the branches.

## 1. Window

Argument: `today` (default), `yesterday`, or `YYYY-MM-DD` (from that day to now).
Local time zone. Start = 00:00 local of that day, with its UTC offset.

## 2. List my merged MRs, all projects

```bash
H=${GITLAB_HOST:-https://gitlab.com}; T=$GITLAB_TOKEN
# ARG = today | yesterday | YYYY-MM-DD → local midnight with offset
since=$(python3 -c 'import sys,datetime as d;a=sys.argv[1];t=d.date.today();day=t if a=="today" else t-d.timedelta(1) if a=="yesterday" else d.date.fromisoformat(a);print(d.datetime.combine(day,d.time()).astimezone().isoformat())' "${ARG:-today}")
curl -sS -G -H "PRIVATE-TOKEN: $T" "$H/api/v4/merge_requests" \
  --data-urlencode scope=created_by_me --data-urlencode state=merged \
  --data-urlencode "updated_after=$since" --data-urlencode per_page=100
```

With `glab`: `glab api --method GET merge_requests -f scope=created_by_me -f state=merged -f "updated_after=$since" -f per_page=100`.

`scope=created_by_me` = only MRs I authored, every project. `updated_after` is wide;
keep only rows with `merged_at >= since`. Fields used: `references.full`, `web_url`,
`source_branch`, `target_branch`, `title`, `merged_at`, `project_id`.
Page with `page=2...` while 100 rows come back.

## 2b. Released work, any window

Runs every time, whatever the argument: a release can land days after the merge.
Skip it for projects with no release branch.

1. **Candidates:** the same query with `updated_after` = 60 days ago, keeping MRs whose
   `target_branch` is the project's integration branch. Key per MR as in step 3.1;
   no key → drop silently.
2. **Not yet released:** one JQL over the keys,
   `key in (KEY-1, KEY-2, ...) AND status not in ("Deployed", "Won't do")` (use the
   real status names). Keys not returned are done; drop them.
3. **Released?** For each remaining MR, `sha` = `merge_commit_sha`, else
   `squash_commit_sha`, else `sha`. Then:
   - `GET /projects/:id/repository/commits/<sha>/refs?type=branch&per_page=100` must
     list the release branch. Not there → not released, drop.
   - `GET .../refs?type=tag&per_page=100`. Release tag = a name like
     `YYYY.MM.DD.N`, else like `vX.Y.Z` or `X.Y.Z`. Several release-like tags →
     the oldest one (`GET /projects/:id/repository/tags/<name>`, `created_at`, else
     `commit.committed_date`). A `vX.Y.Z` tag next to it gives the version. No tag but
     on the release branch → still released; the comment names no tag.
4. Released → a row with the released status as target. Same key also in a step 2
   row → one row per MR as usual, one comment, one move to the furthest status.
5. **Partly released:** a key moves to released only when every candidate MR of that
   key is released. One is not → its rows stay in the table, move skipped, reason
   "partly released (!NNN not yet)", no comment. MRs into a project with no release
   branch (for example a translations repo that ships with the app) do not count.
6. **Parked card:** a card in a status outside the normal flow (for example
   "Waiting for decision") → move skipped, reason "parked: <status>", no comment.

## 3. Decide each row

1. **Key:** the ticket key from `source_branch`, else from `title`. None → skip "no key".
   A key in a never-touch project → skip "excluded project".
2. **Target status:** integration branch → Ready for deployment; release branch →
   Deployed; any other branch → skip "slice" (merged into a feature branch). A step
   2b row → Deployed.
3. **Slices left:** another **open** MR of mine with the same key
   (`GET /merge_requests?scope=created_by_me&state=opened&search=<KEY>`, match key
   in branch or title) → no move, reason "slices left"; the comment still goes.
4. **Move:** read the card (`getJiraIssue`). Already at the target or past it →
   skip the move, "already <status>".
5. **Comment:** list the issue's comments, newest first. A comment of mine already
   naming this MR (`!NNN` or its URL) → skip the comment, "already posted". For a
   step 2b row, the check is a comment of mine naming the release tag (or saying
   "Released" when there is no tag).
6. Several MRs, one key → one row per MR in the table, but one comment naming all
   of them, and one move to the furthest status.

## 4. Comment text

For a product owner. Caveman voice when the `caveman` skill is installed (read its
`SKILL.md`). 2 or 3 lines. No bold, no em or en dashes, no file names, no code words.

```
Merged in !NNN into <branch> on <d Mon>. Goes out with the next release.
<what changed for the user, one or two short lines>
```

Release branch: `Merged in !NNN into <branch> on <d Mon>. Released.` Step 2b row:
`Released in <tag> (version <X.Y.Z>) on <d Mon>.`, the date from the tag, the version
part only when a `vX.Y.Z` tag exists, then one short line on what changed for the user.
Add the MR URL on its own last line. Read the MR description (and the diff only if it
is thin) to say what changed for the user; if nothing visible changed, say "No change
for users."

## 5. Plan: one table, then stop

| task | MR | now | then | comment |
|---|---|---|---|---|
| [KEY-2760](https://<site>/browse/KEY-2760) | [app !235](url) | Code Review | Ready for deployment | "Merged in !235 into develop on 11 Nov. ..." |
| KEY-1952 | [i18n !552](url) | In Progress | (skip: slices left) | "..." |
| none | [mobile !261](url) | | (skip: no key) | |

- Skipped rows stay in the table with their reason.
- Under the table, one line when any row moves forward:
  "Moving may lock the description on these cards; edit it first if needed."
  (The MCP cannot tell which statuses lock it, so always warn.)
- Write nothing. Wait for yes. A partial yes ("only KEY-2760") narrows the rows.

## 6. After yes

For each row: comment first (markdown), then the move (list the issue's transitions,
match the target status by name, then `transitionJiraIssue`). One fails → say which
row and the error, keep going.

## 7. End

The same table again, each row with links and what was done: "commented + moved",
"commented, move skipped (slices left)", "failed: <error>", "skipped: <reason>".
Nothing after the table.

## Never

- Post before the yes, or post twice.
- Comment on or move tickets in a never-touch project.
- Move a card backwards.
- Merge, approve or edit an MR. This skill only reads GitLab.
- An AI footer or "Generated with" line.
