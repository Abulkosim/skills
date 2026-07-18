# Notes - Perf brainstorm (quick huddle)

Present: Priya, Omar

- Search latency crept up again last week, p95 around 900ms.
- Omar suspects the ranking service, Priya thinks it's the new filters.
- Kicked around ideas: precomputing facets, a Redis layer, trimming the
  response payload.
- We should look into caching for the facet counts at some point - nobody
  picked it up, no timeline discussed.
- Priya leaning towards profiling before touching anything, Omar leaning
  towards just adding the cache. Went back and forth, ran out of time.
- Agreed on nothing concrete; picking this up after the incident review.
