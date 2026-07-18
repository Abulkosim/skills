# Decision brief: message queue for the Orderflow checkout pipeline

Prepared by: Priya N., platform lead at Lumenshop (fictional company)
Date: 2026-06-30

## Situation

Checkout events (order-created, payment-authorized, inventory-reserved)
currently move through direct HTTP calls between services. Two incidents last
quarter were caused by the inventory service being down while checkout kept
firing synchronous calls. We need an asynchronous queue between checkout and
downstream consumers.

## Constraints (agreed with the SRE group)

- End-to-end publish-to-consume latency: p99 under 50ms during peak.
- Peak load today: 3,000 messages/second; projected 8,000 msg/s within 18
  months.
- The platform team is 6 engineers total, and only 2 of them carry the
  infrastructure on-call rotation. We have no appetite for a new system that
  needs a dedicated operator.
- All data must stay in our existing cloud account in the eu-central region
  (compliance requirement from the payments auditor).
- Ordered delivery is required per order-id; global ordering is not needed.
- Budget ceiling from finance: 2,500 USD/month for the queue infrastructure.

## Options people have raised

- Self-managed Apache Kafka - raised by Tomas, who ran Kafka at his previous
  job and likes its ecosystem.
- The cloud provider's managed queue service (regional, stays in-account).
- RabbitMQ, which one legacy internal tool already uses for a low-volume
  job queue.

No decision has been made yet; leadership asked for an ADR proposing one.
