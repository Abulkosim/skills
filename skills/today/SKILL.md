---
name: today
description: What one teammate did in one day, from GitLab (every project, merge requests open or merged, +/- lines) and Jira, summed up in caveman voice. Use for /today, "what did I do today", "lines since", "what did <name> do yesterday".
disable-model-invocation: true
argument-hint: "[name or GitLab username] [today | yesterday | YYYY-MM-DD]"
---

# /today

"What did I do today" comes up almost daily. This answers it the same way every time, for whoever
runs it or for a teammate they name.

Needs `glab` (logged in to your GitLab host), `jq`, bash 4+ and GNU `date` (on macOS:
`brew install bash coreutils`; the script uses `gdate` when present).

## Arguments

- No name: the person logged in to `glab` and to the Atlassian MCP, so each developer gets their own day.
- A name or a GitLab username (`jane.doe`, `Jane`): that teammate.
- A day: `today` (default), `yesterday` or `YYYY-MM-DD`, in the local time zone.

## 1. GitLab

Run the script, from any folder:

```bash
<this skill dir>/gitlab-day.sh [<name>] [<day>]
```

It covers every project the token can read. A `mr` line is a merge request the person opened, with
its state, what happened that day (`opened`, `merged`, `closed`, `updated` for commits only), and
the commits and +/- lines committed that day. A `branch` line is a branch pushed that day with no
merge request yet. `total` sums both. Merge commits are not counted.

Exit 1 means no GitLab user matched the name, or GitLab could not be read: say so in one line, and
stop.

## 2. Jira

With the Atlassian MCP (`searchJiraIssuesUsingJql`, the site from `getAccessibleAtlassianResources`):

- The person: `currentUser()` when no name was given; otherwise look up their account id (the MCP's
  user lookup through `discover`). Two matches: ask which one.
- The JQL, with `<u>` the person and `<d>`/`<d+1>` the day:

```
(status CHANGED BY <u> DURING ("<d>", "<d+1>")) OR (reporter = <u> AND created >= "<d>" AND created < "<d+1>")
```

- Fields `summary` and `status` only. Do not count tasks someone else bulk-edited.

## 3. The answer

Write in the caveman voice: rules 1 to 9 of the `caveman` skill's `SKILL.md`. Read that file if
its rules are not in your context. The voice holds for this answer only: do not turn caveman mode on.

Exactly this shape:

```
<Name>, <day>: <N> commits, +<added> -<deleted>

- <merge request: !NNN and project, what it does in a few words, state, +/- lines>
- ...
- Jira: <KEY> <new status>, <KEY> created, ...
- <one bullet per branch with no merge request>
```

- Group merge requests of the same Jira key in one bullet. At most 8 bullets; past that, keep the
  merged ones and the biggest, and end with "+N more".
- Link each merge request (`[!NNN](url)`).
- Say nothing about how you collected it.
