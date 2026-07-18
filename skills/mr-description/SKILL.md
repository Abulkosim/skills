---
name: mr-description
description: Generates a merge request or pull request description from the actual branch diff against the target branch. Use when the user asks to write, draft, or improve an MR/PR description, or says things like "describe this branch", "write the MR text", or "what should I put in this pull request".
---

# MR/PR Description Generator

Produce a ready-to-paste merge request description based only on what the diff actually shows. Never speculate about intent that the code does not support.

## Step 1: Detect the target branch

Run these in the repo root:

```
git remote show origin | grep 'HEAD branch'
```

If that fails (no remote or offline), fall back to checking which of `main`, `master`, `develop` exists locally: `git branch --list main master develop`. If the user named a target branch, use that instead. Do not ask which branch to target unless detection fails entirely.

## Step 2: Gather evidence

Use the merge-base so you only see this branch's changes:

```
git branch --show-current
git log --oneline <target>..HEAD
git diff --stat <target>...HEAD
git diff <target>...HEAD
```

If the full diff is very large (over ~2000 lines), read the `--stat` output first, then diff the most significant files individually. Also check for a Jira or issue key: look for patterns like `ABC-123` or `#123` in the branch name and commit messages. If found, include it; if not, omit the reference silently.

## Step 3: Understand the change

Read the diff, not just the commit messages. Commit messages lie or go stale; the diff is the truth. Identify:

- The core purpose (one change usually dominates; name it)
- Which areas of the codebase are touched (group files logically: API, frontend, DB, config, tests, CI)
- Breaking changes: removed or renamed public functions/endpoints/env vars, changed response shapes, changed defaults
- Migrations: new migration files, schema changes, data backfills
- Anything risky: dependency bumps, feature flags, permission changes

## Step 4: Write the description

Output in this exact structure, in a fenced markdown block so the user can copy it:

```markdown
## Summary

One paragraph, 2-4 sentences: what this MR does and why, in plain language. Mention the issue key inline if one was found (e.g. "Fixes ABC-123 where ...").

## What changed

- **Area 1** (e.g. API): bullet per meaningful change
- **Area 2** (e.g. Frontend): ...
- **Tests**: what coverage was added or changed

## How to test

1. Concrete steps a reviewer can follow: commands to run, endpoints to hit, UI flows to click through
2. Expected result for each step

## Breaking changes / migrations

- List them, or write "None."
```

## Rules

- Describe only what the diff shows. If a commit message claims something the diff does not contain, trust the diff.
- Keep "What changed" bullets short and specific: "Add retry with backoff to `PaymentClient.charge`" not "Improve payment reliability".
- "How to test" must be actionable. If the change is only testable via automated tests, say which test command to run.
- Skip empty sections only for "Breaking changes" when there are none and the project convention clearly omits it; otherwise write "None."
- Do not pad. A small fix gets a short description.
- If GitLab or GitHub tools are available in the session and the MR/PR already exists, offer to update its description directly after showing the text. Do not create or modify anything without the user confirming.

## Clarifying questions

Ask at most one question, and only if truly blocked: for example, the branch has no commits against the detected target, or two plausible target branches exist and the diff differs wildly between them. Otherwise just produce the description.
