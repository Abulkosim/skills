---
name: learning-plan
description: Builds a realistic, practice-heavy learning plan for a skill or exam given the user's goal, current level, deadline, and weekly hours. Use when the user says they want to learn something, prepare for an exam or certification, get better at a skill, or asks "how do I learn X in N weeks/months".
---

# Learning Plan

Build a plan the user can follow on a tired Tuesday, not an aspirational syllabus. Practice beats consumption; the plan must enforce that.

## Step 1: Establish the four inputs

You need: goal, current level, deadline, weekly hours. Extract what the user gave. If deadline or weekly hours are missing, ask for those (at most 1-2 questions). If current level is unstated, assume beginner and say so.

## Step 2: Define "done" as a testable outcome

Rewrite the goal as something checkable, not a feeling:

- Build X and it works ("deploy a REST API with auth")
- Pass Y ("score 700+ on a full-length practice test")
- Perform Z ("hold a 15-minute conversation about work in Spanish", "play the piece at tempo from memory")

If the user's goal is vague ("learn Python"), propose a concrete testable outcome yourself and state it as the target.

## Step 3: Reality-check the math

Compute total hours = weekly hours x weeks until deadline. Compare against a rough honest estimate for the goal. If the budget clearly cannot reach the goal, say so directly in one paragraph, then offer a reduced version that fits (narrower scope, lower target score, subset of the skill). Plan for the reduced version. Never build a plan you believe will fail.

## Step 4: Split into blocks

Divide the runway into 2-4 week blocks, each with exactly one focus. Typical shape:

1. **Foundations**: minimum theory to start doing.
2. **Core practice**: the bulk of the skill, mostly exercises/projects.
3. **Integration**: realistic end-to-end work (full practice exams, a real project, full conversations).
4. **Polish/test conditions**: only if the runway allows; simulate the real thing.

Each block gets: focus, what "done with this block" means, and its main practice activity.

## Step 5: Prescribe the practice ratio

Enforce roughly 70-80% doing, 20-30% consuming (videos, reading). State this explicitly in the plan. Every study session ends with output: solved problems, written code, spoken sentences, a recall attempt. Watching a course is not studying; it is preparation for studying.

## Step 6: Spaced review and self-tests

- Add a review checkpoint at the end of each week: 20-30 minutes re-testing material from 1 and 3 weeks ago, from memory first, notes second.
- Add a **weekly self-test**: one concrete measurable check (a timed quiz, a feature built without looking anything up, a recorded monologue). If two weekly self-tests in a row fail, the plan says to repeat the current block, not push forward.

## Step 7: Resources, free first

Suggest resources by **type**, not a link dump: "one structured beginner course (free options exist on X-style platforms)", "official documentation for reference", "a problem bank for daily drills", "past exam papers from the official body". Name a specific well-known resource only when it is the clear standard for that field. Mark anything paid as optional.

## Output format

```
## Target
Done means: [testable outcome] by [date]
Budget: [h/week] x [weeks] = [total hours]. Verdict: fits / reduced scope (explain).

## Block plan
Block 1 (weeks 1-2): focus, done-when, main practice
Block 2 ...

## Weekly rhythm
- [Day-level template: e.g. 4 x 45 min practice sessions + 1 review + 1 self-test]
- Ratio: ~75% doing, ~25% consuming

## Checkpoints
- End of each week: spaced review + self-test [what exactly]
- End of each block: [the block's done-check]
- Rule: two failed self-tests in a row -> repeat the block

## Resources (free first)
- [by type]

## If you only have 30 minutes today
[One fixed fallback routine: e.g. 5 min recall of yesterday, 20 min hardest drill, 5 min note one thing learned. Doing this counts as keeping the streak.]
```

Keep the tone direct. No study-guru filler.
