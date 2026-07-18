# big-purchase

Structured decision support for major purchases: cars, laptops, appliances,
mattresses, cameras, renovation contractors, and other big-ticket buys.

Instead of a hot take ("get the Toyota"), the skill produces a decision
scaffold: it clarifies the actual job-to-be-done and constraints, reasons
about total cost of ownership rather than sticker price, builds a weighted
decision matrix over the user's candidates, lists category-specific red flags
and questions to ask the seller, gives a concrete verify-in-person checklist,
and calls out decision traps like MSRP anchoring, feature-count bias, and
extended-warranty pressure. It deliberately refuses to state current prices
or model availability as fact - those are framed as "verify current pricing"
actions.

Every response ends with a machine-readable JSON block containing the
criteria and weights, red flags, seller questions, and pre-purchase
verification steps.

## Example

> **User:** We're a family of four with a $35k budget, two kids in car seats,
> cold winters, and we tow a small camper twice a year. Which car should we buy?

The skill restates the job (family hauling + occasional light towing in a cold
climate), gates candidates on the must-haves (towing capacity, AWD or proven
winter handling, LATCH access in the second row), builds a weighted matrix
across sensible categories (midsize SUV vs. minivan with tow package vs.
truck), estimates 5-year TCO including insurance, fuel, and winter tires,
lists used-market red flags (no service records, salvage title, rust on the
frame), gives questions for the dealer, and closes with a JSON block:

```json
{
  "criteria": [
    {"name": "Safety and car-seat fit", "weight": 0.3},
    {"name": "5-year total cost of ownership", "weight": 0.25},
    {"name": "Towing capability with margin", "weight": 0.2},
    {"name": "Winter handling", "weight": 0.15},
    {"name": "Cargo flexibility", "weight": 0.1}
  ],
  "red_flags": ["No maintenance records", "Salvage or flood title"],
  "questions_to_ask": ["What is the factory tow rating with the installed hitch?"],
  "verify_before_buying": ["Independent mechanic inspection", "Highway-speed test drive"]
}
```

## Scorecard

<!-- scorecard:start -->
![status](https://img.shields.io/badge/status-not%20yet%20benchmarked-lightgrey)
<!-- scorecard:end -->
