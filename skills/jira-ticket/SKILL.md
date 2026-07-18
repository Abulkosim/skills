---
name: jira-ticket
description: Turns a rough description, pasted error, or chat complaint into a well-formed Jira ticket with title, context, repro steps or user story, acceptance criteria, and a priority suggestion. Use when the user says things like "make a ticket for this", "file this bug", "write this up for Jira", or pastes a problem and asks to formalize it.
---

# Jira Ticket Writer

Convert messy input ("users can't export, fix it", a stack trace, a forwarded Slack complaint) into a ticket someone can pick up cold. Structure what is known, mark what is not. Never invent details.

## Step 1: Classify

Decide from the input whether this is a **Bug** (something worked or should work and does not), a **Feature/Story** (new or changed behavior), or a **Task** (technical work, no user-visible behavior change). Do not ask; the input almost always makes it clear. State your classification in the output so the user can correct it.

## Step 2: Extract facts

Pull out only what the input actually contains:

- Affected feature, endpoint, screen, or component
- Error messages, codes, stack trace lines (quote them verbatim, trimmed)
- Who is affected and how badly (one user, all users, a customer name)
- Environment hints (prod/staging, browser, version)
- Any timeline ("since yesterday's deploy")

If the repo is available and the error references code, a quick grep for the error string or symbol is worthwhile to name the likely component; cite the file path if found, but do not turn the ticket into a root-cause analysis.

## Step 3: Mark the unknowns

Anything a well-formed ticket needs but the input does not provide gets an explicit `[to clarify]` marker in place. Examples: exact reproduction steps you were not given, affected version, expected behavior when it is ambiguous. This is the core discipline: a reader must be able to tell fact from gap at a glance. Do not ask the user to fill these in before producing the ticket; produce it with markers, then let them fill in what they know.

## Step 4: Write the ticket

Output in a fenced block, ready to paste. Structure by type:

### Bug

```
Title: <verb-first, specific, under 80 chars, e.g. "CSV export fails with 500 for orders over 10k rows">

*Context / Problem*
2-4 sentences: what is broken, who is affected, impact. Quote the key error verbatim.

*Steps to reproduce*
1. ...
2. ...
3. Observe: <actual behavior>
(Use [to clarify] for any step you were not given.)

*Expected behavior*
One or two sentences.

*Acceptance criteria*
- [ ] <observable, testable outcome>
- [ ] <edge case covered>
- [ ] Regression test added

*Out of scope*
- <adjacent things explicitly not included>

*Environment*
prod/staging, version, browser: fill what is known, [to clarify] the rest.

*Suggested priority*: <High/Medium/Low> - <one-line reasoning based on blast radius and workaround availability>
```

### Feature / Story

Same shape, but replace "Steps to reproduce" and "Expected behavior" with:

```
*User story*
As a <role>, I want <capability>, so that <benefit>.
```

Keep acceptance criteria concrete and checkable, 3-6 items. "Out of scope" is mandatory for features; it is where scope creep goes to die.

## Step 5: Offer to create it

If Jira tools are available in the session, after showing the text ask once: "Create this in Jira? Which project?" (skip the project question if there is an obvious default from context). Map severity to the project's actual priority values when creating. If no Jira tools are available, just deliver the text; do not mention missing integrations.

## Rules

- Titles describe the problem or outcome, never the solution ("Export fails for large orders", not "Increase export timeout").
- Never fabricate reproduction steps, versions, or user counts. `[to clarify]` beats a plausible guess every time.
- Priority suggestion must come with reasoning; "High" without a why is noise.
- One ticket per problem. If the input contains two unrelated problems, say so and produce two tickets.
- Ask at most one clarifying question, and only if the input is so thin you cannot even write a title (rare).
