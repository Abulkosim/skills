# /ship-mr notes: <repo folder name>

Repo-specific details for the shared pipeline in `../SKILL.md`. Copy this file to
`repos/<repo folder name>.md` and fill every section. Same sections in every repo
file. Source of truth when they disagree: the repo's `AGENTS.md` and `CLAUDE.md`.

## Jira

- Project key, component, sprint (the active one, or none).
- Title convention, for example `[Mobile][TYPE] Verb - Title`.
- When the status moves (for example: stays To Do while the MR is open, moves after
  the merge).

## Branch

- Base branch (for example an up-to-date `develop`) and the naming rule, for
  example `feature/KEY-123-short-slug`, `fix/KEY-123-...`.
- Submodules or nested checkouts that `git pull` also moves, and how to put them back.

## Code

- Docs to follow (`CLAUDE.md`, `docs/ARCHITECTURE.md`, a style guide, a design system).
- Areas that need a plan and a yes before changing (auth, build config, ...).

## Checks before each push

- The exact commands that must pass (for example `npm run check`), and how to read
  their result.

## Commit

- Hooks or commitlint rules that enforce a format.
- Paths never to commit (submodule pointers, generated native folders, local config).

## MR

- How to open it (CLI, script or the GitLab API), target branch, squash, delete
  source branch on merge.
- Assignee and reviewer at creation, or only right before the merge.
- The MR template and its headings.
- Sibling MRs (translations, backend) and how to link them.
- CI jobs that must be green.

## Device run

- How to build in a throwaway copy, install, drive and screenshot the app
  (emulator, simulator, browser, desktop build), or the repo's `verify-<app>` skill.
- Test accounts or badges that may be typed without asking.
- What the run cannot prove (real hardware, printers, other OSes, production data).
- Shared test data: what a run may change, and what to name in the report.

## Hard stops

Never run, whatever the request wording, unless the user asks for that exact thing
this time:

- Publish, deploy and release commands.
- CI jobs that publish.
- Any merge into the integration or release branch.

## Paths never to commit

- Secrets, tokens, webhook URLs, recordings of real traffic, build output.
