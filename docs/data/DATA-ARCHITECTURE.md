# Data Architecture

**Document ID:** AIRBASE-DATA-ARCH-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed data architecture; SCHEMA-SPECIFICATION is field-level authority  
**Owner:** Data Platform / System Architecture  
**Last reviewed:** 2026-12-24

## Storage responsibilities
| Store | Data | Authority |
|---|---|---|
| PostgreSQL | Identity, permissions, account references, missions, strategies, risk reservations, order intents and projections | Airbase transactional state |
| Broker | Actual account, margin, orders and fills | External financial truth |
| Outbox/event log | Domain events and integration messages | Durable propagation/replay |
| Audit store | Decision and operational evidence | Evidence source; independently backed up |
| Analytical store | Historical market data, features and aggregates | Analytics only |
| Object storage | Versioned strategy/model artifacts and backups | Immutable artifact storage |
| Cache | Latest quotes and UI snapshots | Never sole financial truth |

## Canonical data rules
- Money, price, quantity and multipliers use decimal/fixed precision.
- Store UTC; distinguish event, receive, persist and broker times.
- Retain normalized broker representation and redacted raw payload with adapter version.
- Snapshot instrument metadata used by each decision.
- Never infer a fill from acknowledgement.
- Every money-affecting record references environment and stable internal account reference.
- Persist schema and producer versions.

## Initial relational entities
Principal; RoleBinding; BrokerAccountRef; Instrument; StrategyVersion; Mission; RiskPolicyVersion; RiskDecision; RiskReservation; TradeIntent; Order; OrderTransition; ExecutionAttempt; ExecutionAttemptTransition; BrokerExecutionFact; PositionProjection; ReconciliationRun; ReconciliationDiscrepancy; LedgerTransaction/Entry; AuditEvent; OutboxEvent; InboxReceipt.

Constraints: unique account+idempotency key; unique broker execution ID where available; risk check and reservation in one serializable/equivalently safe transaction; idempotent reservation release; optimistic order version checks; FILLED requires confirmed execution records; historical corrections append compensating records.

## Audit integrity
For ordered events calculate hash = H(previous_hash || canonical_event_bytes). Periodically sign/checkpoint the chain and store checkpoints outside primary DB. Hash chaining detects tampering but does not prevent privileged deletion; immutable backups and independent verification are also required.

## Recovery
Define RPO/RTO after hosting/topology selection. Test point-in-time restore, event replay, outbox redelivery and broker reconciliation. Retention and privacy require jurisdictional review before production.


The canonical entity definitions, ownership and migration policy are maintained in [SCHEMA-SPECIFICATION.md](SCHEMA-SPECIFICATION.md). This overview is derivative and MUST NOT define a competing schema.
