# Canonical Event Contracts and Event Type Catalogue

**Document ID:** AIR-IF-EVENT-001  
**Version:** 2.3.0-proposed  
**Status:** Proposed canonical transport taxonomy; payload schemas and compatibility automation pending  
**Owner:** Event Platform / Domain Architecture  
**Last reviewed:** 2026-12-24  
**Applicable baseline:** Airbase Trader Pro engineering baseline 1.x  
**Authority:** Canonical internal domain-event transport names, envelope semantics, producer/consumer mapping and event version policy. Broker raw event names remain adapter-private evidence and are not canonical Airbase event types.

## 1. Contract rules

An event is an immutable fact that has occurred. Commands request work and MUST NOT be published as if they were completed facts. Use lowercase dot-separated event type names, stable event IDs and independent schema versions.

- Event type: lowercase dot-separated, past-tense fact, e.g. `risk.authorization.approved`, `broker.execution.confirmed`.
- `schema_version`: string semantic version of that event payload schema (e.g. `1.0.0`); independent of platform release, document version and aggregate version.
- Each event family has a stable contract ID, owner, producer, consumers, payload schema authority, compatibility policy and status.
- Event envelope and payload are versioned separately only if their evolution policies are explicitly defined; default is one versioned event schema including envelope and payload.
- Event names and meanings are immutable. A breaking semantic change requires a new MAJOR schema version or a new event type with migration plan.
- Producers validate before publish; consumers validate before processing. At-least-once delivery is assumed; consumers are idempotent.
- Ordering is guaranteed only within a documented aggregate/partition. Wall-clock timestamps alone do not establish causality.
- No credentials, tokens, raw external account identifiers or unnecessary personal data in events. Account references are opaque scoped IDs.

## 2. Canonical envelope

~~~json
{
  "event_id": "uuid",
  "event_type": "risk.authorization.approved",
  "schema_version": "1.0.0",
  "aggregate_type": "trade_intent",
  "aggregate_id": "uuid",
  "aggregate_version": 4,
  "occurred_at": "2026-12-24T08:00:00Z",
  "recorded_at": "2026-12-24T08:00:00Z",
  "producer": "risk-authority",
  "producer_version": "git-sha-or-release",
  "environment": "DEMO",
  "account_ref": "opaque-scoped-reference",
  "correlation_id": "uuid",
  "causation_id": "uuid",
  "idempotency_key": "opaque-key",
  "payload_digest": "sha256:...",
  "provenance": {
    "source_authority": "risk-authority",
    "source_event_ref": "opaque-reference"
  },
  "payload": {}
}
~~~

Field rules:
- `event_id`: globally unique immutable event identity.
- `event_type`: registered canonical type.
- `schema_version`: semantic version of the complete event schema.
- `aggregate_type/id/version`: source aggregate and monotonic aggregate version; do not invent global ordering.
- `occurred_at`: source fact time; `recorded_at`: durable Airbase record time. Broker event time is preserved in payload/provenance when distinct.
- `producer` and `producer_version`: stable service identity and exact release/commit.
- `environment/account_ref`: required only for account-scoped events; otherwise omitted or explicit `null` according to the schema. Never infer environment.
- `correlation_id/causation_id`: trace causal workflow.
- `idempotency_key`: present when derived from an idempotent command/attempt; not a substitute for event_id.
- `payload_digest`: digest of canonicalized payload bytes; hash algorithm and canonicalization must be fixed by implementation contract.
- `provenance`: source authority, broker reference/evidence reference or upstream event identity, with secrets removed.

## 3. Canonical transport event catalogue

The versions below are **proposed initial schema baselines**, not released contracts. Each family must be frozen with a machine-readable schema and compatibility tests before implementation consumes it.

| Contract ID | Canonical event type | Schema version | Producer / owner | Principal consumers | Payload authority |
|---|---|---|---|---|---|
| AIR-EVT-IAM-001 | `identity.principal.changed` | `1.0.0-proposed` | Identity & Access | Control, Audit | IAM |
| AIR-EVT-ACC-001 | `account.reference.discovered` | `1.0.0-proposed` | Account Boundary | UI, Audit | Account Boundary |
| AIR-EVT-ACC-002 | `account.health.changed` | `1.0.0-proposed` | Account Boundary / Adapter | Control, Risk, UI | Account Boundary |
| AIR-EVT-CFG-001 | `configuration.version.activated` | `1.0.0-proposed` | Configuration & Policy | Services, Audit | Config |
| AIR-EVT-MKT-001 | `market.quote.received` | `1.0.0-proposed` | Market Adapter | Features, UI, Strategy | Market Data |
| AIR-EVT-MKT-002 | `market.bar.closed` | `1.0.0-proposed` | Market Data | Features, Research | Market Data |
| AIR-EVT-MKT-003 | `market.data.quality.changed` | `1.0.0-proposed` | Quality Monitor | Fleet, ITME, Risk, UI | Market Data |
| AIR-EVT-MKT-004 | `market.regime.changed` | `1.0.0-proposed` | Intelligence | Strategy, ITME | Intelligence |
| AIR-EVT-INS-001 | `instrument.capability.changed` | `1.0.0-proposed` | Instrument Catalog | Broker Adapter, Risk, UI | Instrument Catalog |
| AIR-EVT-FEA-001 | `feature.set.computed` | `1.0.0-proposed` | Feature Engine | Strategy, ITME | Feature Engine |
| AIR-EVT-STR-001 | `strategy.version.approved` | `1.0.0-proposed` | Strategy Registry | Fleet, Mission, Audit | Strategy Registry |
| AIR-EVT-STR-002 | `strategy.lifecycle.changed` | `1.0.0-proposed` | Strategy Fleet | Mission, Audit, UI | Fleet |
| AIR-EVT-INT-001 | `trade.intent.proposed` | `1.0.0-proposed` | Strategy / ITME / Operator Gateway | Intent Gateway | Intent source |
| AIR-EVT-INT-002 | `trade.intent.accepted` | `1.0.0-proposed` | Intent Gateway | Risk, Audit | Intent Gateway |
| AIR-EVT-INT-003 | `trade.intent.rejected` | `1.0.0-proposed` | Intent Gateway | UI, Audit | Intent Gateway |
| AIR-EVT-RSK-001 | `risk.authorization.approved` | `1.0.0-proposed` | Risk Authority | OMS, Audit, UI | Risk Authority |
| AIR-EVT-RSK-002 | `risk.authorization.denied` | `1.0.0-proposed` | Risk Authority | OMS, UI, Audit | Risk Authority |
| AIR-EVT-RSK-003 | `risk.reservation.released` | `1.0.0-proposed` | Risk Authority | OMS, Portfolio, Audit | Risk Authority |
| AIR-EVT-OMS-001 | `order.state.changed` | `1.0.0-proposed` | OMS | UI, EMS, Reconciler, Audit | OMS Order aggregate |
| AIR-EVT-EMS-001 | `execution.attempt.state.changed` | `1.0.0-proposed` | EMS | OMS, Reconciler, Audit | EMS ExecutionAttempt aggregate |
| AIR-EVT-BRK-001 | `broker.order.acknowledged` | `1.0.0-proposed` | Broker Adapter | EMS, OMS, Audit | Broker response evidence |
| AIR-EVT-BRK-002 | `broker.order.rejected` | `1.0.0-proposed` | Broker Adapter | EMS, OMS, Risk, Audit | Broker response evidence |
| AIR-EVT-BRK-003 | `broker.execution.confirmed` | `1.0.0-proposed` | Broker Adapter / Reconciler | EMS, OMS, Position, Accounting, Audit | Broker execution evidence |
| AIR-EVT-BRK-004 | `broker.order.cancelled` | `1.0.0-proposed` | Broker Adapter / Reconciler | EMS, OMS, Risk, Audit | Broker cancellation evidence |
| AIR-EVT-REC-001 | `broker.reconciliation.completed` | `1.0.0-proposed` | Reconciler | Position, Risk, OMS, Audit | Reconciliation |
| AIR-EVT-REC-002 | `broker.reconciliation.exception` | `1.0.0-proposed` | Reconciler | Risk, Control, UI, Audit | Reconciliation |
| AIR-EVT-POS-001 | `position.reconciled` | `1.0.0-proposed` | Position / Reconciler | ITME, Risk, UI, Accounting | Position projection |
| AIR-EVT-POS-002 | `position.opened` | `1.0.0-proposed` | Position / Reconciliation | ITME, Risk, Portfolio, UI, Audit | Confirmed opening execution(s) and broker position projection |
| AIR-EVT-POS-003 | `position.modified` | `1.0.0-proposed` | Position / Reconciliation | ITME, Risk, Portfolio, UI, Audit | Broker-confirmed position attribute/protection modification |
| AIR-EVT-POS-004 | `position.partiallyclosed` | `1.0.0-proposed` | Position / Reconciliation | Risk, Portfolio, ITME, UI, Audit | Confirmed closing execution and residual quantity |
| AIR-EVT-POS-005 | `position.closed` | `1.0.0-proposed` | Position / Reconciliation | Risk, Portfolio, ITME, UI, Audit | Broker-confirmed zero remaining quantity |
| AIR-EVT-POS-006 | `position.reconciliationrequired` | `1.0.0-proposed` | Reconciler | Risk, Position, Control, UI, Audit | Position identity/quantity/source discrepancy |
| AIR-EVT-POS-007 | `position.correction.applied` | `1.0.0-proposed` | Reconciler / Accounting | Position, Portfolio, Risk, Audit | Compensating correction referencing original broker fact |
| AIR-EVT-POS-008 | `position.protectionstatechanged` | `1.0.0-proposed` | Position / Broker Adapter | Risk, ITME, UI, Audit | Broker-confirmed protection state transition |
| AIR-EVT-ITM-001 | `management.proposal.created` | `1.0.0-proposed` | ITME | Risk, OMS, UI | ITME |
| AIR-EVT-ITM-002 | `management.proposal.expired` | `1.0.0-proposed` | ITME | UI, Audit | ITME |
| AIR-EVT-CTL-001 | `trading.suspension.activated` | `1.0.0-proposed` | Control / Risk | Fleet, OMS, UI, Audit | Control / Risk |
| AIR-EVT-AUD-001 | `audit.checkpoint.created` | `1.0.0-proposed` | Black Box | Evidence Storage | Audit |
| AIR-EVT-AI-001 | `ai.recommendation.created` | `1.0.0-proposed` | AI Gateway | UI, Audit | AI Gateway |
| AIR-EVT-AI-002 | `model.drift.detected` | `1.0.0-proposed` | Model Monitor | AI Gateway, Control, Audit | Model Monitor |
| AIR-EVT-NOT-001 | `notification.delivery.changed` | `1.0.0-proposed` | Notification | UI, Observability | Notification |
| AIR-EVT-OBS-001 | `alert.raised` | `1.0.0-proposed` | Observability | Notification, Control | Observability |
| AIR-EVT-RES-001 | `experiment.completed` | `1.0.0-proposed` | Research / Simulation | Research UI, Audit | Experiment Runner |
| AIR-EVT-ANA-001 | `analytics.updated` | `1.0.0-proposed` | Analytics | UI | Analytics |

## 4. State-transition event payload rules

For position events (`AIR-EVT-POS-001..008`), payloads MUST include scoped account/environment, instrument ID, Airbase position ID, broker position reference when available, verified position mode or `UNKNOWN`, aggregate version, source watermark, relevant execution/fact references, source/record timestamps, quantity before/after where applicable, currency/precision metadata and correction lineage. `position.closed` requires authoritative zero remaining quantity; a close request or timeout is insufficient. `position.reconciliationrequired` must carry discrepancy reference and affected exposure scope.

For `order.state.changed` and `execution.attempt.state.changed`, payload MUST include:
- aggregate ID and version in envelope;
- `from_state`, `to_state`, `transition_id`, `reason_code`;
- actor/source authority and triggering command/event reference;
- exact order/attempt version and evidence references;
- no raw credentials or unredacted broker response.

Broker-originated events remain distinct from OMS/EMS state-change events. A broker acknowledgement does not itself mean OMS is `WORKING`; it may require confirmation. A broker execution event must identify the unique broker execution/deal reference and preserve source time, receive time and raw evidence reference. Reconciliation may emit corrections/discrepancies as new facts; it never rewrites prior events.

## 5. Legacy label mapping and deprecation

Component specifications may use domain-level display labels for readability, but they are not wire event types. Canonical mapping:

| Legacy/component label | Canonical event type |
|---|---|
| `IdentityChanged` | `identity.principal.changed` |
| `AccountDiscovered` | `account.reference.discovered` |
| `AccountHealthChanged` | `account.health.changed` |
| `ConfigActivated` | `configuration.version.activated` |
| `QuoteUpdated` | `market.quote.received` |
| `BarClosed` | `market.bar.closed` |
| `DataQualityChanged` | `market.data.quality.changed` |
| `InstrumentCapabilityChanged` | `instrument.capability.changed` |
| `FeatureSetComputed` | `feature.set.computed` |
| `RegimeChanged` | `market.regime.changed` |
| `StrategyVersionApproved` | `strategy.version.approved` |
| `TradeIntentProposed` | `trade.intent.proposed` |
| `StrategyStateChanged` | `strategy.lifecycle.changed` |
| `TradeIntentAccepted` / `TradeIntentRejected` | `trade.intent.accepted` / `trade.intent.rejected` |
| `RiskAuthorized` / `RiskDenied` | `risk.authorization.approved` / `risk.authorization.denied` |
| `ReservationReleased` | `risk.reservation.released` |
| `OrderStateChanged` | `order.state.changed` |
| `BrokerCommandSubmitted` | `execution.attempt.state.changed` (transition to `SENDING`); not a broker fact |
| `ExecutionReportReceived` | `broker.execution.confirmed` only when execution is broker-confirmed; otherwise retain adapter diagnostic evidence |
| `ReconciliationCompleted` | `broker.reconciliation.completed` |
| `PositionChanged` | `position.reconciled` when backed by broker reconciliation |
| `ManagementProposalCreated` | `management.proposal.created` |
| `AuditCheckpointCreated` | `audit.checkpoint.created` |
| `AIRecommendationCreated` | `ai.recommendation.created` |
| `ModelDriftDetected` | `model.drift.detected` |
| `NotificationDeliveryChanged` | `notification.delivery.changed` |

Do not dual-publish legacy and canonical names indefinitely. Before a wire migration, enumerate all producers/consumers, support a bounded dual-read/translation window if needed, measure remaining legacy consumers, then remove the legacy form in a major contract release. No producer may emit both forms as separate facts for one transition.

## 6. Delivery, ordering and recovery semantics

Use at-least-once delivery, transactional outbox and consumer inbox/deduplication. Event order is scoped to aggregate/partition. Consumers validate event type and schema version, verify aggregate version and provenance, deduplicate by event ID, and tolerate replay/out-of-order delivery according to domain policy. Poison/incompatible events enter a bounded dead-letter queue with alert and authorized replay. Replay is explicitly labelled and cannot trigger broker side effects.

External broker I/O is never inside an internal database transaction. Persist the execution attempt and outbox before dispatch; submit once; store broker reference/raw evidence; ambiguous outcome enters `SUBMISSION_UNKNOWN`; reconcile before any new attempt.

## 7. Compatibility and evolution

- PATCH: compatible clarification/optional metadata with no semantic change.
- MINOR: backward-compatible additive optional payload fields or event family capability.
- MAJOR: required field/removal/type/meaning/state-transition or event identity change.
- Consumers MUST ignore unknown optional fields but MUST reject unsupported major schema versions safely.
- Breaking changes require a migration plan, producer/consumer rollout order, compatibility test against last released version, replay strategy, deprecation window and rollback/forward-fix limits.
- Event schema version is per event contract, never a single global catalogue version.

## 8. Quality controls and acceptance

Validate schemas at producer and consumer boundaries. CI must eventually validate stable contract IDs, schema version, unique event types, registered producers/consumers, compatibility and required payload fields. Until machine-readable schemas exist, this catalogue is human-reviewed and status remains proposed.

Required tests: duplicate/out-of-order delivery; missing aggregate sequence; incompatible schema; unknown event; replay; poisoned payload; source authority mismatch; timestamp skew; duplicate broker execution; delayed acknowledgement; partial fill; cancel/fill race; and notification/analytics failure isolation.

## 9. Change history

| Version | Date | Change |
|---|---|---|
| 2.0.0-proposed | 2026-12-24 | Establish a breaking canonical transport taxonomy, stable event contract IDs, per-event schema version baselines and legacy label mapping. |
| 2.1.0-proposed | 2026-12-24 | Registers position lifecycle fact event IDs AIR-EVT-POS-002..008 and adds scoped payload requirements for position event family AIR-EVT-POS-001..008. |
| 2.2.0-proposed | 2026-12-24 | Normalizes proposed position event type names to canonical lowercase alphanumeric dotted segments. |
| 2.3.0-proposed | 2026-12-24 | Aligns the event payload guidance prose with the canonical position.reconciliationrequired event type. |
