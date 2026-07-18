# Product brief: Offline inspections for Fieldwise

**From:** Head of Field Operations
**Product:** Fieldwise (our field-service app for utility pole inspectors)

## Background

Fieldwise is used by roughly 4,800 pole inspectors across three regional
utilities. Inspections happen in rural areas where mobile coverage is patchy
or absent. Today, when the app loses connectivity mid-inspection, inspectors
fall back to paper forms and re-type everything at the depot in the evening.
Re-typing takes about 45 minutes per report, and transcription errors are our
single biggest source of failed audits — 12% of paper-transcribed reports fail
the quarterly audit versus 3% of reports filed directly in the app.

## What we want

An offline mode for the inspection report flow: an inspector can start,
complete, and queue a report with zero connectivity, and the report syncs
automatically when the device regains a connection.

## Constraints

- Launch is Android tablets only — that is the hardware the utilities issue.
  iOS can wait.
- No new hardware purchases; it must work on the current fleet of tablets.
- Reports include photos (up to 20 per report), so queued sync must handle
  large payloads gracefully on poor connections.
- Compliance requires every synced report to carry the original completion
  timestamp, not the sync timestamp.

## What success looks like

- Filing time drops from ~45 minutes (paper re-typing) to under 10 minutes
  end-to-end.
- Paper fallback usage effectively disappears within one quarter of launch.
- Audit failure rate for offline-filed reports matches the 3% online rate.

## Note from leadership

Leadership has also floated **route optimization** for inspectors (planning
the day's pole sequence to minimize driving). That is a separate initiative
budgeted for next fiscal year — do not fold it into this work.
