---
name: standup-update
description: Builds a daily standup or weekly status update from real activity, gathering git history across repos plus open MRs and Jira issues when tools are available. Use when the user asks for a standup, "what did I do yesterday/this week", a status update, or a weekly report to paste into Slack or Teams.
---

# Standup / Status Update Builder

Assemble an honest, evidence-based update. Gather facts first, write second. Never invent work that has no trace.

## Step 1: Determine the period

- "Standup" or "daily" means: done = last working day (yesterday, or Friday if today is Monday), planned = today.
- "Weekly" means: done = current or previous work week (infer from day of week; ask only if genuinely ambiguous).
- Respect an explicit period if the user gives one.

## Step 2: Gather evidence

Work from the current directory. If it contains multiple git repos, scan each (check immediate subdirectories for `.git`).

For each repo, run with the appropriate `--since`/`--until`:

```
git log --all --author="$(git config user.email)" --since="yesterday 00:00" --oneline --date=short --pretty='%h %ad %s'
```

Also useful:

- `git reflog --date=short` in the main repo to catch uncommitted branch-switching and WIP that `git log` misses
- `git status --short` to spot in-progress uncommitted work (evidence for "today/next")
- Current branch names often reveal what is in flight

If GitLab/GitHub tools are available in the session, also fetch: MRs authored by the user (open and recently merged) and recent review activity. If Jira tools are available, fetch issues assigned to the user that changed status in the period, and issues currently In Progress. If those tools are not available, skip silently; do not apologize or ask the user to set them up.

## Step 3: Fill the gaps with one question

Git only shows code. Before writing the final version, ask the user one compact question covering both gaps at once, for example:

"I see X, Y, Z from git/Jira. Anything non-code to add (meetings, reviews, incidents), plans for today beyond continuing <in-flight branch/issue>, and any blockers?"

If the user already said "no blockers" or gave plans, do not ask. If they do not answer or say "just use what you have", write the update from evidence alone and put "None" for blockers.

## Step 4: Write the update

Translate commit-speak into human items. Merge related commits into one bullet ("6 commits on auth-refresh" becomes "Implemented token refresh flow in auth service"). Include MR/issue keys where known.

### Daily format (default)

```
*Yesterday:*
- Item one (ABC-123)
- Item two

*Today:*
- Item one
- Item two

*Blockers:*
- None
```

### Weekly format (when asked for weekly/status report)

Same three sections but titled "This week / Next week / Blockers", with 3-7 bullets per section. Offer an optional longer variant on request: a short intro paragraph, then sections per project or theme with 1-2 sentences each, ending with risks/blockers. Only produce the long variant if the user asks or their team clearly expects prose reports.

## Rules

- Every "done" bullet must trace to evidence (a commit, MR, issue transition) or to something the user told you. No filler.
- Deduplicate: one feature spread over many commits is one bullet.
- Drop pure noise (merge commits, "fix typo", lockfile-only bumps) unless they were the whole day's work.
- Keep bullets under ~12 words where possible; this is for Slack, not a novel.
- Output the final update in a fenced block ready to copy. Use `*bold*` Slack-style markers by default; switch to `**bold**` markdown if the user mentions Teams or a wiki.
- If a period turns up zero evidence, say so plainly and ask the user what they worked on rather than fabricating.
