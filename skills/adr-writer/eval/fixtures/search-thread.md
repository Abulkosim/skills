# Chat thread export: #eng-search at Wanderply (fictional company)

[2026-07-08 10:02] Ines (eng manager): ok folks, we need to settle the
search backend for the trip-listings page. dumping requirements here so we
can write this up properly later.

[2026-07-08 10:04] Ines: hard requirements from product: search results in
under 200ms p95, typo tolerance, and facets on price/region/duration. index
size is about 4 million listings, growing ~30k/week.

[2026-07-08 10:07] Bram (backend): we already run Postgres. pg_trgm plus a
tsvector column got me decent results in a spike. no new infra, which
matters because we are 7 engineers and nobody wants another pet.

[2026-07-08 10:11] Yuki (backend): the spike numbers though — Bram your own
doc said p95 was 340ms on the faceted queries. that blows the 200ms budget.

[2026-07-08 10:13] Bram: true for facets, yeah. plain text search was fine.

[2026-07-08 10:16] Yuki: I vote Elasticsearch. it eats this workload for
breakfast, typo tolerance out of the box.

[2026-07-08 10:19] Ines: ES means running a cluster. we have no dedicated
infra person, remember. that was the whole pain with the metrics stack.

[2026-07-08 10:22] Sofia (backend): third option: Meilisearch. single
binary, typo tolerance built in, facets built in. I ran it on the 4M dump —
p95 was 45ms on faceted queries. limitation: its replication story is young,
we would run a single node with snapshot restore, so a node loss means
minutes of read-only degradation while we restore.

[2026-07-08 10:26] Ines: product said brief search degradation is
acceptable, checkout does not depend on search.

[2026-07-08 10:29] Yuki: fine, but let's be honest that we are trading ES's
mature clustering for operational simplicity. if listings grow past 20
million or search becomes checkout-critical, single-node Meilisearch stops
being defensible.

[2026-07-08 10:31] Ines: agreed. leaning Meilisearch then. someone please
turn this thread into an ADR before we all forget why.
