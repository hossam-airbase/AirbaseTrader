# Event-Driven Architecture and Contracts

## Event envelope
~~~json
{
  "event_id": "uuid",
  "event_type": "risk.authorization.approved",
  "schema_version": 1,
  "aggregate_type": "trade_intent",
  "aggregate_id": "uuid",
  "aggregate_version": 4,
  "occurred_at": "2026-12-24T08:00:00Z",
  "recorded_at": "2026-12-24T08:00:00Z",
  "producer": "risk-authority",
  "environment": "DEMO",
  "correlation_id": "uuid",
  "causation_id": "uuid",
  "idempotency_key": "opaque-key",
  "payload": {}
}
~~~

Never put credentials, full account identifiers or unnecessary personal data in events.

## Initial event catalogue
| Event | Producer | Consumers |
|---|---|---|
| market.quote.received | Market adapter | Features, UI |
| market.data.stale | Quality monitor | Fleet, ITME, risk |
| feature.set.computed | Feature engine | Strategy, ITME |
| strategy.lifecycle.changed | Fleet | Mission, audit |
| trade.intent.created | Intent gateway | Risk |
| risk.authorization.approved/rejected | Risk | OMS or audit/UI |
| order.dispatch.requested | OMS outbox | EMS |
| broker.order.acknowledged | Adapter | OMS, audit |
| broker.execution.confirmed | Adapter | OMS, position, audit |
| broker.order.rejected | Adapter | OMS, risk |
| broker.reconciliation.completed | Reconciler | Position, risk, audit |
| position.management.proposed | ITME | Risk/OMS |
| trading.suspended | Control/risk | Fleet, OMS, UI |
| audit.checkpoint.created | Audit | Evidence storage |

## Delivery semantics
Use at-least-once delivery with idempotent consumers. Ordering is scoped to aggregate/partition, not global. Use transactional outbox, inbox/deduplication, dead-letter handling and replay authorization. Breaking schema changes require versioned migration and coordinated consumer updates.

## External side effects
Persist dispatch intent and idempotency identity; submit once; store broker reference; if response is ambiguous set SUBMISSION_UNKNOWN; query confirmation/order/transaction/position state; reconcile before retry or compensation. Broker is outside the internal transaction.

## Quality controls
Validate schemas at producer/consumer boundaries. Monitor consumer lag, duplicates, dead-letter volume, event age, replay, sequence gaps and missing expected execution events.
