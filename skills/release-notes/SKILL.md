---
name: release-notes
description: Compiles a changelog and release notes between two git refs, grouping real changes into Added/Changed/Fixed/Removed and translating commit-speak into user-facing language. Use when the user asks for release notes, a changelog entry, "what's in this release", or "what changed since the last tag/v1.2.0".
---

# Release Notes Compiler

Turn raw git history between two refs into two ready-to-use outputs: a technical CHANGELOG entry and a short human announcement. Report only what the history shows.

## Step 1: Resolve the range

- If the user gave two refs (tags, branches, SHAs), use `<from>..<to>`.
- If they said "since the last tag" or gave nothing, detect it:

```
git describe --tags --abbrev=0
```

That tag is `<from>`; `<to>` is `HEAD` (or the release branch if the user named one). If `git describe` fails because there are no tags, ask the user for a starting point; that is the one legitimate blocking question. Confirm the resolved range in your output header so mistakes are visible.

## Step 2: Read the history

```
git log <from>..<to> --no-merges --pretty='%h %s' --date=short
git diff --stat <from>..<to>
```

Prefer merge/MR titles over individual commits when the repo uses merge commits as the unit of change: `git log <from>..<to> --merges --pretty='%s%n%b'` often gives cleaner one-line summaries plus MR numbers. If GitLab/GitHub tools are available, pulling merged MR titles and labels for the period gives the best signal; use them when the raw log is noisy. Collect Jira/issue keys (e.g. `ABC-123`, `!456`, `#789`) attached to each change.

For any commit whose message is opaque ("fix stuff", "wip", "address review"), check the diff stat for that commit to figure out what it actually touched before deciding whether it matters.

## Step 3: Filter the noise

Drop entirely:

- Merge commits with no informative title (when working from non-merge commits)
- Formatting, lint, and whitespace-only commits
- Typo fixes in internal docs and comments
- Version bumps, lockfile-only updates, and CI tweaks with no user impact
- Reverts paired with the commit they revert (both cancel out)

Keep dependency bumps only when they matter to users (security fixes, major framework upgrades).

## Step 4: Group and translate

Sort surviving changes into Keep a Changelog categories: **Added**, **Changed**, **Fixed**, **Removed** (plus **Security** and **Deprecated** only when applicable). Then rewrite each item from commit-speak into what a user or integrator experiences:

- "refactor(auth): extract token svc" that changed behavior becomes the behavior change; if it changed nothing observable, drop it
- "fix NPE in OrderMapper" becomes "Fixed a crash when importing orders with missing customer data"
- Merge several commits implementing one feature into one line

Flag breaking changes explicitly with a **BREAKING:** prefix inside the relevant category, and list required migration steps if migration files or config changes appear in the diff.

## Step 5: Produce both variants

Output both, each in its own fenced block.

### Variant 1: CHANGELOG entry (technical)

```markdown
## [<version or range>] - <today's date>

### Added
- New feature description (ABC-123)

### Changed
- **BREAKING:** description and what to do about it
- Other change

### Fixed
- Fix description (!456)

### Removed
- Removed thing
```

Omit empty categories. Keep issue/MR references at the end of each line.

### Variant 2: Announcement (human)

One short paragraph, 3-5 sentences, no headings, no reference keys. Lead with the most user-visible improvement, mention fixes in aggregate ("plus a dozen bug fixes across export and billing"), and call out any action users must take. Written so it can go straight into Slack, an email, or release page intro text.

## Rules

- Never include a change you cannot trace to a commit or MR in the range.
- Uncertain user impact means look at the diff, not guess. If still unclear, phrase conservatively or leave it in the technical variant only.
- If the range contains nothing user-facing, say so honestly and produce a minimal internal-changes entry instead of inflating it.
- Do not ask which version number to use; take it from `<to>` if it is a tag, otherwise write "Unreleased" and let the user fill it in.
