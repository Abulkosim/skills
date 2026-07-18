# Decision brief: migrating Ledgerbird off the in-house ORM

Prepared by: Marco V., backend chapter at Ledgerbird (fictional company)
Date: 2026-07-02

## Situation

Ledgerbird's Python monolith uses "QuillORM", an in-house ORM written in 2019
by two engineers who have since left. It has no maintainer, no type
annotations, and blocks our upgrade to Python 3.13. We have decided the
monolith must move off QuillORM; the question is what to move to and how.

## Constraints

- 214 model classes and roughly 1,900 call sites use QuillORM today.
- The migration must ship incrementally — the monolith deploys daily and a
  long-lived migration branch is explicitly forbidden by our trunk-based
  development policy.
- Backend chapter is 9 engineers; at most 2 can work on migration at a time.
- Query p95 must not regress beyond 120ms on the reporting endpoints
  (current p95 is 95ms).
- Target completion within 3 quarters.

## Options on the table

- SQLAlchemy 2.x, the presumed frontrunner.
- Django ORM — explicitly evaluated and rejected in a spike in May: adopting
  it would drag in Django's app machinery, and the spike found the reporting
  queries could not be expressed without raw SQL escape hatches. Rejected,
  but leadership wants the rejection recorded properly in the ADR.
- Raw SQL with a thin repository layer — championed by our staff engineer
  Dana as the "no magic" option.

Leadership asks for an ADR recommending SQLAlchemy 2.x with an incremental
strangler migration, documenting why Django ORM was rejected and giving raw
SQL a fair hearing.
