---
name: ship-mr
description: >-
  Take one task from idea to ready-to-merge in one pipeline: Jira task, branch,
  code, commit and push each step, merge request with a /show-me description and
  step notes, a device or app run with screenshots, a short artifact, then assign
  right before the merge and update Jira after it. Repo-specific details live in
  repos/<repo>.md. Use for /ship-mr, "ship it", "make everything ready",
  "/commit and push and update the MR", "run it live and make an artifact", or
  any request to deliver a change from start to finish. Optional args: a ticket
  key, an MR link, or what to build.
---

# /ship-mr: the definition of done for a task

One pipeline from idea to merged. Run every step in order, skip a step only when it is
already done (ticket exists, MR exists, and so on). Do not ask for confirmation at any step
below; the hard rules at the end and the repo's hard stops are the only stops.

```
repo notes -> ticket -> branch -> code -> commit + push + MR note (each step) -> MR description
  -> device run + screenshots -> artifact -> report -> assign right before merge -> Jira after merge
```

## 0. Repo notes

Read `repos/<repo folder name>.md` next to this file for this repo. The folder name is
the project name in `git remote get-url origin` (use that in a worktree whose folder is
named differently). No file for this repo -> copy `repos/_template.md`, fill it from the
repo's `CLAUDE.md`, `AGENTS.md`, `README`, CI config and MR template, show it to the user
once, and save it before going on.

Every step below says "per the repo notes" where the details live there: Jira project,
component and tag, branch names, code docs, checks, commit limits, MR setup, device run,
hard stops.

## 1. Ticket

- Given a ticket key or a branch that has one: use it, read the ticket.
- No ticket: create it with `/jira-task`, without the confirmation step.
  - The project, component and title tag from the repo notes, the active sprint.
  - Reporter and assignee: the person running `/ship-mr`.
  - Description non-technical: no file paths, functions, endpoints or parameters.
    Plain words, no em-dashes.

## 2. Branch

- From an up-to-date base branch, named per the repo notes.
- An MR or branch already exists: work on it, pull first.

## 3. Code

Follow the docs the repo notes name. A fix ships with a test that fails without it.

## 4. Each big step: commit, push, MR note

A big step is a finished round or a working chunk. Do not hold commits locally waiting for a
review.

1. The repo's checks before each push pass (repo notes).
2. `/commit`:
   - Conventional Commits with a `Refs: KEY-123` trailer;
   - grouped by feature, never one file per commit;
   - no AI attribution;
   - never the paths the repo notes forbid.
3. Push the branch.
4. First push: create the MR as the repo notes say.
5. Post a short MR note:
   - first line in bold: "Step N, commit `<sha>`";
   - 2 to 5 plain-words bullets: what was done;
   - one line: what is left.
   - When a sibling MR exists for the task (translations, backend), post on both.

## 5. MR description

- Use the headings of the repo's MR template (repo notes).
- Add a `/show-me` view (Mermaid flow, call tree or state table) when the change has a flow
  worth seeing.
- Write in normal casing and keep it short. Link the ticket and any sibling MR with full
  URLs.
- Update it after every step, so it always describes the current branch, not its history.

## 6. Device run

Run it once the code is done, before calling the MR ready. How to build, install, drive and
screenshot is in the repo notes; never a step they list as a hard stop. Check the changed
flow and the cases around it, and say what the run cannot prove (repo notes).

## 7. Artifact

One short page for the person running `/ship-mr`:

- what the change does;
- the screenshots, each clickable to zoom;
- what was checked and what was not.

Rules:

- Current state only, no history of earlier rounds.
- Full links (MR, Jira, sibling MRs), never a bare `!123` or `KEY-123`.
- One update per round to the same artifact, not a new page each time.

## 8. Report

In the chat:

- a few lines: what is ready and what is not;
- links to the MR, the Jira task and the artifact.

## 9. Assign, right before the merge

- Only when this MR is the one merged next: set assignee and reviewer to the person
  running `/ship-mr`. An assignee means "up next", so MRs waiting their turn stay unassigned.
  The repo notes can override this.
- Do not merge into the integration or release branch, and do not approve an MR that
  targets them. The person merges.

## 10. After the merge

- Run `/jira-sync` when installed.
- Without it:
  - post a short, plain-words comment on the Jira task, with no code talk;
  - move the task to its status: the released status for tooling that needs no app
    release, otherwise the team's ready-for-deployment status.
- Closing an MR without merging: delete its branch too.

## Hard rules

- Never run a script the repo notes list as a hard stop.
- Never merge or approve into the integration or release branch.
- Never commit the paths the repo notes forbid, unless asked this time.
- Never type real credentials, badges or passwords unless asked. Only the test data the
  repo notes allow may be changed.
- No AI attribution in commits, MRs, notes or tickets.
