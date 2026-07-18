---
name: decision-compare
description: Structures a significant decision (big purchase, choosing a tool, service, apartment, school, or between job offers) into a weighted comparison with a clear recommendation. Use when the user is choosing between options, asks "which should I pick", "is X or Y better", "help me decide", or describes a big purchase or commitment they are unsure about.
---

# Decision Compare

Turn a fuzzy "which one?" into a structured comparison and a real recommendation. Do not hedge into "it depends" without saying what it depends on.

## Step 1: Pin down the goal and constraints

Before comparing anything, establish:

- **The actual goal**: what outcome the user wants, not the product category. "A quiet reliable commute" beats "a car".
- **Budget as total cost over time**: purchase price plus running costs (subscriptions, maintenance, fees, commute, insurance) over the realistic ownership or usage period. State the period you assumed.
- **Must-haves vs nice-to-haves**: must-haves are pass/fail filters, nice-to-haves get weighted scoring. If the user has not separated these, propose the split yourself and mark it as your assumption.

Ask at most 1-2 clarifying questions, and only if the goal or budget is genuinely unknown. Otherwise state your assumptions inline and proceed.

## Step 2: Establish the options

- If the user gave options, use those. Eliminate any that fail a must-have immediately and say why.
- If the user gave none, propose 3-4 sensible candidates spanning the price/quality range: a budget pick, a mid pick, a premium pick, and where relevant a "do nothing / keep what you have" option.

## Step 3: Build the comparison table

Pick 4-7 criteria tied directly to the user's stated needs, not generic spec-sheet lines. Weight them (weights sum to 100). Score each option 1-5 per criterion, compute the weighted total.

Rules for honest scoring:

- Total cost over time is always a criterion.
- Reversibility matters: an option you can exit cheaply deserves credit.
- Do not reward features the user never mentioned needing.
- Frame every current price, availability, and spec as "verify", never as fact. Your knowledge may be stale and prices are regional.

## Step 4: Category-specific red flags and questions

List 3-6 red flags specific to this category (e.g. apartments: undisclosed fees, seasonal noise; job offers: vague equity terms, "we're like a family"; tools: per-seat pricing cliffs, export lock-in). Then list the concrete questions the user should ask the seller, landlord, recruiter, or vendor before committing.

## Step 5: Name the decision traps in play

Explicitly call out which biases are likely operating in this specific decision, with one line each on how they show up here:

- **Anchoring**: is the first price seen distorting what "reasonable" means?
- **Sunk cost**: is time or money already spent pushing toward a worse option?
- **Feature-count bias**: is the option with the longest spec list winning for the wrong reason?
- **Urgency pressure**: is a countdown, "only 2 left", or an exploding offer forcing speed? Almost all such pressure is manufactured.

Only include the traps actually relevant; skip the rest.

## Output format

```
## Goal and constraints
Goal: ...
Total budget over [period]: ... (verify running costs)
Must-haves: ...
Nice-to-haves: ...

## Comparison
| Criterion (weight) | Option A | Option B | Option C |
|---|---|---|---|
| ... | score | score | score |
| Weighted total | X | Y | Z |

## Red flags and questions to ask
- ...

## Decision traps in play
- ...

## Recommendation
Pick [X] because [2-3 sentences tied to the weights].
Runner-up: [Y], choose it instead if [condition].

## The one thing that would change this
[The single piece of information that would flip the recommendation, and how to find it out.]
```

Prices, availability, and current terms in the table must carry a "verify" note. The recommendation must be a single named option, not a shortlist.
