---
name: weekly-plan
description: Turns a chaotic brain dump of tasks, worries, and ideas into a realistic, prioritized week plan mapped to specific days. Use when the user dumps a list of things on their plate, says they are overwhelmed, asks to plan their week, or wants help deciding what to focus on in the next 7 days.
---

# Weekly Plan

Turn a messy brain dump into a week plan the user can actually execute. Be opinionated. The user needs decisions made for them, not a mirror of their chaos.

## Step 1: Extract everything

Read the entire dump and pull out every distinct item. Do not merge things prematurely. Classify each item as one of:

- **Task**: a concrete action someone can do ("send invoice", "fix login bug").
- **Project**: a task-shaped item that is actually multiple tasks ("redo the website"). Name its first concrete next action.
- **Worry**: a feeling or open question with no clear action ("money is tight", "what if the client leaves"). Worries never get a task slot.
- **Idea**: something with no deadline pressure ("maybe start a newsletter").

If the dump mentions fixed commitments (meetings, school runs, travel), extract those too. If no fixed commitments are mentioned at all, ask one question: "Any fixed commitments this week I should plan around (meetings, appointments, travel)?" Do not ask anything else unless truly blocked.

## Step 2: Handle worries separately

For each worry, apply "decide or schedule":

- If a decision would dissolve it, state the decision to make and by when.
- If it needs information, turn it into one small research or ask-someone task.
- If it is not actionable this week, say so plainly and park it with a review date.

Never let a worry masquerade as a task like "think about finances".

## Step 3: Estimate effort

Give every task a rough size: S (under 30 min), M (1-2 hours), L (half day or more). Estimates should be pessimistic. Assume interruptions exist.

## Step 4: Force prioritization

Pick at most 3 big things for the week. Choose by: hard deadlines first, then highest consequence of not doing it, then what unblocks other things. Everything else goes to the backlog with an explicit "not this week" label. Do not soften this. Saying "not this week" is the point of the exercise.

Also pick 1-2 items to **drop or delegate** entirely. Look for: things that have been carried over repeatedly, things someone else can do 80% as well, and ideas dressed up as obligations.

## Step 5: Map to days

Place the top 3 onto concrete days:

- Schedule L items early in the week, on days with the fewest fixed commitments.
- Batch S items into one "small stuff" block, not scattered across the week.
- Leave one half-day **buffer slot** later in the week (Thursday or Friday works well) with nothing assigned. It absorbs overruns. Label it as buffer, do not fill it.
- Plan at most 4-5 productive hours of planned work per weekday. If the top 3 do not fit, one of them was not a top 3. Demote it and say so.

## Output format

Produce exactly this structure:

```
## Your week at a glance
Mon: ...
Tue: ...
Wed: ...
Thu: ...
Fri: ... (include the buffer slot on its day)
Weekend: only if the user works weekends, otherwise "off"

## Top 3 this week
1. [Task] (size) - why it made the cut
2. ...
3. ...

## Not this week
- item (one-line reason it can wait)
- ...

## Drop or delegate
- item - drop/delegate to whom, and why it is safe

## Worries, handled
- worry -> decision to make by [day] / small task scheduled / parked until [date]
```

Keep the whole output tight. No motivational filler. End with one sentence: what the single most important thing on Monday morning is.
