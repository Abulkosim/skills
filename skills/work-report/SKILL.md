---
name: work-report
description: Assembles a clean weekly, monthly, or quarterly work report from scattered raw inputs such as bullet fragments, chat messages, ticket lists, and numbers. Use when the user needs to write a status report, progress update, or period summary for a manager, client, or leadership, or says things like "help me write my weekly report" or "turn these notes into a monthly report".
---

# Work Report

Turn messy raw notes into a report the user can paste into a doc or email without further editing. The user's time is the point: do not send them back to rewrite things you could have written.

## Step 1: Establish period and audience

Determine two things:

1. Period: weekly, monthly, or quarterly, and the actual dates if stated.
2. Audience: this changes everything about the output.
   - Manager: task-level detail, ticket references, honest blockers.
   - Client: outcome-level, deliverables and dates, no internal noise, careful wording on problems (state them with the fix, never raw venting).
   - Top management: 5-10 lines total, results and money/metrics first, risks that need a decision, nothing operational.

If the audience is unclear and it would change the output, ask which one. That is usually the only question worth asking. Default language is the language the inputs are written in.

## Step 2: Sort the raw inputs

Take everything the user gave (fragments, pasted chats, ticket IDs, numbers) and sort each item into exactly one bucket:

1. **Accomplishments** - finished this period. Attach measurable results wherever the input contains data (counts, percentages, money, time saved, tickets closed). Merge duplicates and fragments describing the same work into one line.
2. **In progress** - started, not finished. Each line gets a state: percent done, current stage, or expected completion date if the input supports one.
3. **Problems and risks** - each stated with proposed handling: what is blocked, what is the impact, what you propose or need (a decision, access, another team's input). A problem without a proposed next step is not ready to report; if the input has no handling, write "proposed handling: [fill in]" so the user notices.
4. **Next period plan** - concrete items, ideally 3-6. Derive from in-progress items plus anything the input marks as upcoming.

Items that fit nowhere (FYI notes, ideas) go into an optional final "Notes" line or get dropped; say which ones you dropped.

## Step 3: Convert fragments into statements, honestly

- Upgrade vague fragments to concrete statements only when the input supports it. "fixed login stuff" plus a ticket list showing 4 auth bugs becomes "Fixed 4 authentication bugs (PROJ-101..104)". Without the ticket list it stays "Fixed login issues".
- Never invent numbers, dates, or outcomes. If a metric is clearly expected but missing, insert [fill in: metric] rather than guessing.
- Lead each accomplishment with the result, not the activity: "Reduced report generation from 40 to 6 minutes by caching X", not "Worked on caching".
- Strip filler: "various", "some", "worked on", "dealt with" are banned unless nothing better is supported.
- Keep the user's terminology for systems and projects exactly as given.

## Step 4: Output format

Produce the report in one fenced block, ready to paste:

```
[Weekly/Monthly/Quarterly] Report - [Name / Team] - [period dates]

Summary
One to three sentences: the headline of the period. (Skip for manager-level weekly reports if the user prefers; always include for client and top management.)

Accomplishments
- Result-first bullet with metric and reference
- ...

In progress
- Item - state / ETA
- ...

Problems and risks
- Problem - impact - proposed handling / decision needed
- ...

Plan for next [week/month/quarter]
- ...
```

For top management, collapse to: Summary, 3-5 key results, risks needing a decision, next-period focus. For clients, rename "Problems and risks" to "Issues and how we are handling them".

After the block, add a short list of every [fill in] placeholder and any inputs you dropped or could not place, so the user can resolve them in seconds.

## Do not

- Do not editorialize or add self-praise the input does not support.
- Do not hide problems; reposition them constructively, never delete them.
- Do not pad a thin week; a short honest report beats an inflated one.
- Do not use the em dash character anywhere.
