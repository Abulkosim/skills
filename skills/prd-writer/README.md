# prd-writer

Turns a product brief or rough feature idea into a complete, engineering-ready
PRD: problem, goals, measurable success metrics, numbered requirements,
out-of-scope list, risks, and open questions - with every requirement grounded
in the source material and gaps surfaced as explicit assumptions instead of
silent guesses. Each PRD ends with a machine-readable JSON metadata block.

<!-- scorecard:start -->
![status](https://img.shields.io/badge/status-not%20yet%20benchmarked-lightgrey)
<!-- scorecard:end -->

## Usage example

> **You:** Here's the one-pager from the ops team about offline inspections -
> can you spec out this feature as a PRD before the eng kickoff?
>
> **Agent:** Produces a full PRD: the problem in the brief's own numbers, goals,
> metrics with targets and measurement sources, testable requirements R1-R7,
> an Out of Scope section that names the tempting adjacent work the brief
> deferred, risks with mitigations, open questions with owners, and a closing
> ```json block listing success_metrics, risks, out_of_scope, and
> open_questions for downstream tooling.

Works from anything between a rich brief and a one-line idea - thin input
yields a PRD with an explicit Assumptions section rather than invented detail.
It can also revise an existing weak PRD in place.
