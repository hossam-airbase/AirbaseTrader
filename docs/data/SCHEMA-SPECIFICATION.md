# Database and Persistence Specification

**Document ID:** AIR-DATA-SCHEMA-001  
**Version:** 1.1.0-detailed-design  
**Status:** Proposed logical schema; physical DDL requires implementation review.

## 1. Persistence strategy
- PostgreSQL: transactional authority for Airbase-owned risk reservations, order intents, state transitions, configuration and reconciliation. It does not replace the broker as authority for broker-side balances, positions, orders or fills.
- Object storage: immutable raw broker payload archives, signed strategy artifacts and large research datasets.
- Columnar analytics store (ClickHouse candidate): high-volume market/event analytics after benchmark.
- Redis, if justified: disposable cache only; never sole storage for risk reservations, order truth or audit.
- Durable event transport: transactional outbox is the publication boundary.

## 2. Global conventions
- UUID identifiers; UTC timestamptz; preserve source event time and platform receive time.
- Money uses NUMERIC/decimal with explicit ISO currency; never binary floating point.
- Price/quantity use decimal with instrument-specific precision and increments.
- Environment is non-null DEMO or LIVE on broker-facing aggregates.
- Optimistic aggregate versions; immutable policy/strategy/model references.
- Idempotency key is scoped and bound to request hash and result.
- Credentials never enter business tables; store secret-manager references only.
- No cascade deletion from account reference to financial evidence.

## 3. Logical entities

| Table | Principal fields | Constraints / indexes | Owner |
|---|---|---|---|
| broker_account_ref | id, broker, environment, external_ref_hash, label, status, verified_at | unique broker/env/hash; no disable command | Account Boundary |
| instrument | id, canonical_symbol, asset_class, currencies, metadata_version | unique canonical identity | Catalog |
| broker_instrument | broker, env, instrument_id, broker_epic, precision, min_size, increment, capabilities, evidence_ref | unique broker/env/epic | Catalog |
| strategy / strategy_version | id, name; version, artifact_digest, config_digest, approval | immutable version; unique strategy/version | Registry |
| trade_intent | id, strategy_version, env, account_ref, instrument, side, type, quantity_hint, protection, thesis, expiry, status | account/env/status/time indexes | Intent Gateway |
| risk_policy_version | id, version, digest, effective_at, approved_by | immutable | Risk |
| risk_decision | id, intent_id, policy_version, outcome, reasons, calculated_risk, currency, snapshot_ref | unique intent/evaluation sequence | Risk |
| risk_reservation | id, decision_id, account_ref, currency, amount, status, expiry, version | active reservation constraints and transactional locking | Risk |
| orders | id, intent_id, env, account_ref, instrument, side, type, quantity, state, version, idempotency_key | unique env/account/key | OMS |
| order_transition | id, order_id, from/to, reason, source, event_ref, occurred_at | append-only; order/time index | OMS |
| execution_attempt | id, order_id, attempt_no, request_hash, state, broker_ref, submitted/resolved_at | unique order/attempt | EMS |
| fills | id, order_id, broker_fill_ref, quantity, price, currency, fees, occurred_at, evidence_ref | unique broker/env/fill ref when available | Execution |
| position_projection | id, account_ref, instrument, direction, quantity, average_price, stop/limit, broker_ref, state, as_of | unique broker position ref | Position |
| reconciliation_run | id, env, account_ref, start/end, status, snapshot_ref | account/time index | Reconciliation |
| reconciliation_discrepancy | id, run_id, entity, internal/broker refs, classification, state, evidence_ref | unresolved index | Reconciliation |
| audit_event | id, aggregate/type/version, event type/schema, timestamps, actor, correlation, payload_ref, previous_hash, hash | unique aggregate/version; append-only | Black Box |
| outbox_event / inbox_receipt | event payload and publish state; consumer/event receipt | unique consumer/event | Infrastructure |
| config_version | id, namespace, version, digest, author, approval, activated_at | immutable | Config |
| notification | id, dedupe_key, severity, category, subject, state, timestamps | unique active dedupe key | Notification |
| experiment_run | id, strategy version, dataset/cost model versions, params digest, seed, metrics, artifact_ref | immutable inputs | Research |

## 4. Sizing and money
Every amount pairs value and currency. Conversion records retain rate, source, timestamp, pair, direction and freshness. Inputs include equity/free margin snapshot age, risk budget, entry/stop, contract multiplier, currency conversion, quantity constraints, spread/slippage, fees/financing, margin and portfolio concentration.

For a linear contract only:
- unit risk = abs(entry - stop) × contract multiplier × FX conversion + estimated costs
- raw quantity = risk budget / unit risk
- valid quantity = floor to broker increment after broker and policy caps

This is not universal. Inverse, quanto, options-like or broker-specific CFD payoffs require instrument-specific payoff adapters. Reject unknown contract economics rather than silently approximate.

## 5. Transactional invariants
1. Risk decision and reservation commit atomically.
2. OMS cannot dispatch without unexpired authorization and reservation.
3. Order intent, idempotency record and outbox event commit in one transaction.
4. Inbox receipt and local side effect are atomic where they share a database.
5. Fill uniqueness prevents duplicate application.
6. Reconciliation preserves original broker and internal evidence.
7. Application roles cannot update/delete audit rows; signed checkpoints are exported to separately controlled storage.

## 6. Migration, partitioning and retention
Do not partition until measured. Candidate partition keys include audit recorded_at and market event time. Retention depends on jurisdiction, broker terms and operating policy; do not assume a universal period. Every migration includes forward path, tested rollback or compensation, lock/downtime analysis, backfill plan and integrity assertions. Use expand-contract for rolling deployments.

## 7. Acceptance tests
Concurrent reservations; idempotency same/different payload; crash between commit and publish; duplicate event delivery; out-of-order aggregate version; fill replay; stale FX conversion; decimal rounding; migration rollback; audit hash tampering; account-reference preservation.
