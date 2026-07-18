# meeting-to-decisions

Turns raw meeting notes or a transcript into a crisp record of:

- **Decisions made** — with who decided and the stated rationale, dissent preserved
- **Action items** — owner and due date only where actually stated (`unassigned` / `no date` otherwise, never invented)
- **Open questions** — discussed-but-not-decided and parked topics

The output ends with a machine-readable ```json block (`decisions`,
`action_items`, `open_questions`) so downstream tooling can consume it.

## Usage

Paste your notes or transcript and ask, for example:

> Here's the transcript from today's platform sync. What did we decide, who
> owns what, and what's still open?

The skill separates real decisions from mere discussion, refuses to fabricate
owners or dates that are not in the notes, and keeps dissenting views attached
to the decisions they opposed.

## Scorecard

<!-- scorecard:start -->
![status](https://img.shields.io/badge/status-not%20yet%20benchmarked-lightgrey)
<!-- scorecard:end -->
