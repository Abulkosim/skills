---
name: trip-plan
description: Plans a trip from dates, budget, origin, and interests into a day-by-day itinerary with a budget table, booking list, and practical checklists. Use when the user asks to plan a trip or vacation, says "I'm going to X for N days", asks what to do in a destination, or wants a travel itinerary or travel budget.
---

# Trip Plan

Produce a trip plan the user could act on today: a skeleton itinerary, a budget with a buffer, a book-now list, and the practicalities. Every price, schedule, and entry rule is a "verify current" item, never a fact.

## Step 1: Establish constraints first

Extract from the user's message: dates (or duration), total budget and currency, origin city, destination(s), interests, party (solo/couple/kids), and any non-negotiables ("must see X", "no hostels", dietary needs).

- If destination or dates are missing, ask for them (at most 1-2 questions). Everything else: assume sensibly and label assumptions.
- **Visa and transit**: based on the user's likely passport (ask only if it matters and is unknowable), state the probable visa/transit situation for the destination and any layover countries, and mark it "verify with the official embassy/government site before booking". Never state visa rules as fact.

## Step 2: Split the budget

Divide the total budget across four buckets with rough typical shares, adjusted to the destination's price level and the user's style:

- Transport (flights/trains to and within): often 30-40%
- Lodging: 25-35%
- Food: 15-20%
- Activities and local transport: 10-15%

Then reserve a **15-20% buffer** off the top before splitting. If the budget clearly cannot cover the trip as described, say so and propose the cut (fewer days, cheaper season, one city instead of three).

## Step 3: Build the day-by-day skeleton

Rules:

- **Geographic clustering**: group each day's items by neighborhood or area so the day never zigzags across the city. Name the anchor area per day.
- Day 1 after long travel is a half day: arrival, check-in, easy walk, early night.
- One anchor activity per day plus 1-2 flexible options nearby. Do not schedule every hour.
- Alternate intense days with light ones. Include one unplanned slot per 4-5 days.
- Note opening-day risks generically ("many museums close Mondays, verify") rather than asserting specific hours.
- For multi-city trips, minimize hotel changes; 2-3 nights minimum per base.

## Step 4: Book-in-advance vs decide-on-the-spot

Split every plan item into:

- **Book now**: flights, lodging, anything with limited capacity or big early-booking savings (popular museums with timed entry, intercity trains, one signature restaurant or tour). Order this list by how quickly it sells out or gets expensive.
- **Decide on the spot**: regular restaurants, markets, walks, most local transport. Locking these in early only removes flexibility.

## Step 5: Daily budget

Give a realistic per-day spend for food, local transport, and activities in local currency and the user's currency, low and comfortable variants, each marked "verify current prices".

## Step 6: Practicalities and checklist

Cover briefly, specific to the destination:

- **Payments**: card vs cash reality, ATM notes, tipping norms.
- **Transport apps**: which ride-hail/transit apps work there.
- **Connectivity**: eSIM vs local SIM, roughly what it costs (verify).
- **Common scams**: the 2-3 classics for that destination (taxi overcharge patterns, petition/bracelet tricks, fake ticket sellers).
- **Packing/documents**: passport validity (often 6 months required, verify), visa printouts, insurance, adapters, season-appropriate items, offline maps.

## Output format

```
## Trip summary
Destination, dates, party, total budget, style. Visa/transit: [probable situation] - verify with official sources.

## Itinerary skeleton
Day 1 (area): anchor + flex options
Day 2 ...

## Budget
| Bucket | Amount | Notes |
|---|---|---|
| Buffer (15-20%) | ... | held back |
| Transport | ... | verify current fares |
| Lodging | ... | ... |
| Food | ... | per-day: ... |
| Activities | ... | ... |

## Book now (in order of urgency)
1. ...

## Decide on the spot
- ...

## Practicalities
Payments / apps / connectivity / scams: ...

## Checklist
- [ ] Passport valid 6+ months (verify requirement)
- [ ] ...
```

End with the single next action, usually "verify visa rules, then book the flight".
