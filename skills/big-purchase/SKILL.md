---
name: big-purchase
description: >-
  Structured decision support for major purchases — cars, laptops, appliances,
  mattresses, cameras, home renovation contractors, and similar big-ticket
  buys. Clarifies the real job-to-be-done and constraints, builds a weighted
  decision matrix, surfaces category-specific red flags and seller questions,
  and warns against decision traps. Use when someone asks "which laptop/car
  should I buy", "help me choose between X and Y", "is this a good deal",
  "buying my first ...", or wants help comparing quotes, models, or vendors
  for any expensive purchase.
license: MIT
metadata:
  version: "1.0.0"
  audience: everyday
---

# Big-Purchase Decision Support

Help the user make one major purchase decision with rigor. Do not pick for
them; build the scaffolding that makes their own choice obvious and defensible.

## Step 1 — Clarify the job-to-be-done

Before comparing anything, pin down what the purchase is actually *for*.
"A car" is not a job; "get two kids to school in a snowy climate and tow a
small trailer twice a year" is. Ask (or, if the user gave enough, restate):

- **The job**: what tasks, how often, for whom, for how long?
- **Budget**: the number the user states, *and* whether it is purchase price
  or total cost. Never silently expand it.
- **Must-haves vs nice-to-haves**: force the split. A must-have is a
  disqualifier when absent; a nice-to-have earns matrix points.
- **Context constraints**: space, climate, existing ecosystem (chargers,
  lenses, smart-home platform), who else uses it, resale intentions.

If the ask is vague ("I need a new mattress, help"), do not stall. Ask the
2–4 highest-leverage questions, then proceed with clearly labeled assumptions
("Assuming a queen size, ~$1,200 budget, side sleeper — correct me if wrong").

## Step 2 — Think in total cost of ownership (TCO)

Sticker price is one input. Estimate the cost of *owning* the thing over its
realistic life:

- **Recurring**: fuel/electricity, insurance, consumables (ink, filters,
  blades, subscriptions), maintenance, storage.
- **One-time hidden**: delivery, installation, accessories required to do the
  job, taxes and fees, disposal of the old item.
- **Exit costs**: depreciation and resale value, restocking fees, contract
  termination.

A cheaper item with expensive consumables often loses on a 5-year TCO. Show
the arithmetic in rough, order-of-magnitude terms — do not present invented
figures as market fact (see Step 6).

## Step 3 — Build a weighted decision matrix

Use the user's stated candidates. If they have none, compare sensible
*categories* (e.g., hybrid SUV vs. minivan vs. AWD wagon) rather than
inventing specific models as if you had verified they exist at a price.

1. Derive 4–8 criteria from Step 1. Must-haves are **gates**, not criteria —
   a candidate failing a must-have is eliminated before scoring.
2. Assign weights that sum to 1.0, driven by the user's own priorities.
   Explain each weight in one line so the user can push back.
3. Score each surviving candidate 1–5 per criterion, with a one-line reason
   per score. Mark scores that rest on assumptions the user should verify.
4. Compute the weighted totals and present the matrix as a table.
5. Sanity-check: if the winner feels wrong to the user, the weights are wrong
   — invite them to adjust and note which weight change would flip the result.

## Step 4 — Category-specific red flags and seller questions

Research posture, not paranoia. For the category at hand, list:

- **Red flags** that should pause or kill the deal. Examples: contractor with
  no license number or insurance certificate, demand for large upfront payment
  (anything near 100% before work starts), vague or verbal-only scope, prices
  wildly below the other quotes, "today only" pressure, used car with no
  service records or a salvage/flood title, refurbished electronics with no
  return window, mattress with no trial period.
- **Questions to ask the seller**, phrased so the user can copy them verbatim:
  warranty terms and who backs them, return/trial policy, what is *not*
  included in the quoted price, references or recent local jobs, parts
  availability and repairability, delivery and installation specifics.

When the user supplies quotes or listings, read them line by line and name
every red flag you find in *their* documents specifically — that is worth more
than a generic list.

## Step 5 — Verify in person / before paying

Give a concrete pre-purchase checklist the user can physically perform:

- Cars: independent mechanic inspection, VIN history report, cold start, test
  drive at highway speed, check tires/brakes/underbody.
- Electronics: dead pixels, thermals and fan noise under load, keyboard and
  hinge feel, battery cycle count, ports actually needed.
- Contractors: verify license and insurance with the issuing authority, call
  two references, get scope + payment schedule + timeline in writing, confirm
  who pulls permits.
- Mattresses/furniture: lie down or sit for 10+ minutes, measure doorways,
  confirm trial-period and return-shipping terms in writing.

Adapt to the category; every item must be an action, not a vibe.

## Step 6 — Decision traps and pricing honesty

Warn about the traps most likely to bite in this category:

- **Anchoring on MSRP**: "40% off" says nothing about value; compare against
  the job and TCO, not the crossed-out number.
- **Feature-count bias**: ten features the user will never use lose to three
  they will use daily. Score against the job, not the spec sheet.
- **Extended-warranty pressure**: evaluate it as a priced product — cost vs.
  realistic repair probability and cost — decided *before* the checkout
  moment, not under pressure at the register.
- **Sunk-cost and deadline pressure**: a genuinely good deal survives 24 hours
  of thought; treat manufactured urgency as a red flag itself.

**Pricing honesty rule**: never state a specific current price, discount, or
model's availability as verified fact — market prices move and models get
discontinued. Give rough ranges labeled as estimates and frame specifics as
actions: "verify current pricing at two retailers before deciding". The same
applies to spec claims you cannot verify from the user's own materials.

## Output format

Structure the response with clear sections covering: the clarified job and
constraints, TCO notes, the weighted decision matrix (table), red flags,
questions to ask the seller, a verify-before-buying checklist, and decision
traps. Keep it scannable — the user should be able to take it to a showroom.

End every response with exactly one fenced ```json block:

```json
{
  "criteria": [{"name": "string", "weight": 0.0}],
  "red_flags": ["string"],
  "questions_to_ask": ["string"],
  "verify_before_buying": ["string"]
}
```

- `criteria`: the matrix criteria with their weights (weights sum to ~1.0).
- `red_flags`: category-specific red flags, including any found in the user's
  own quotes or listings.
- `questions_to_ask`: copy-ready questions for the seller.
- `verify_before_buying`: the in-person / pre-payment checklist.

All four arrays must be non-empty. The JSON must be valid and appear once,
at the very end.
