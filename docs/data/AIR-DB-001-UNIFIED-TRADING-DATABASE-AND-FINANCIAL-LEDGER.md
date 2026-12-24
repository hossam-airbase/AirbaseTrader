# AIR-DB-001 — Unified Trading Database and Financial Ledger Specification

**Document ID:** AIR-DB-001  
**Version:** 0.6.0-unified-model  
**Status:** Proposed canonical integrated database/ledger design; schema-owner and accounting-owner approval pending  
**Owner:** Data Platform / Portfolio Accounting  
**Last reviewed:** 2026-12-24  
**Authority:** Defines entity relationships, ledger semantics, integrity invariants and transaction boundaries. Canonical table names and field-level logical schema remain governed by `docs/data/SCHEMA-SPECIFICATION.md`; backend operations by `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md`.  
**Related:** `docs/interfaces/EVENT-CONTRACTS.md`, `docs/trading/PORTFOLIO-ACCOUNTING.md`, `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md`, `docs/quant/RISK-ENGINE-SPECIFICATION.md`.

## 1. Design principles and authority

1. Broker facts are immutable external evidence; Airbase decisions and projections are separately identified.
2. Risk reservations, order intent, dispatch attempt, broker execution, position projection and accounting posting are distinct records.
3. All financial arithmetic uses exact decimal/numeric representations and explicit currency/precision metadata.
4. DEMO and LIVE are immutable scopes on every broker-facing aggregate; never infer one from process configuration.
5. No cascade deletion may erase broker accounts, orders, fills, ledger postings, audit evidence or reconciliation history.
6. Corrections append compensating/correction records and preserve originals.
7. Event sequence and aggregate version are explicit; timestamps retain occurred, received, recorded and broker-source values.
8. Database state does not grant authority by itself: IAM, Risk Authority and operator approvals remain enforced at service boundaries.

## 2. Storage and authority boundaries

| Data class | Authority | Persistence | Mutability |
|---|---|---|---|
| Broker account, order, execution, position, cash/margin snapshot | Broker, within verified API/report semantics | Raw evidence + normalized immutable fact/snapshot | Append-only evidence; new snapshot supersedes view, not history |
| Trade intent and risk decision | Airbase | PostgreSQL transaction | Immutable decision record; state changes are appended |
| Risk reservation | Airbase Risk Authority | PostgreSQL serializable/locked transaction | Versioned lifecycle; no unlogged release |
| Canonical OMS order and EMS attempt | Airbase for internal lifecycle; broker for external outcome | PostgreSQL + outbox | Append-only events plus current projection |
| Financial ledger | Airbase accounting record of verified facts and explicit internal adjustments | PostgreSQL append-only journal | No update/delete of posted entries |
| Market history/features | Source-specific data authority | Time-series/columnar/object store | Versioned and lineage-preserving |
| Cache and portfolio projection | Derived | Rebuildable memory/materialized view | Replaceable from source events |
| Audit evidence | Airbase evidence service | Append-only store/object storage | Tamper-evident; retention policy |

## 3. Identifier and data conventions

- Internal primary keys: UUIDv7 or UUIDv4 (choose one in schema ADR; do not mix without reason). External broker IDs are separate text fields.
- All time instants: UTC `timestamptz`; preserve `occurred_at`, `received_at`, `recorded_at`, `broker_time`, and `effective_at` where relevant.
- Money: `NUMERIC(p,s)` plus ISO-4217 currency; never store a naked decimal as currency-neutral.
- Price and quantity: `NUMERIC` plus instrument precision/tick/step snapshot.
- Environment: enum `DEMO | LIVE`; immutable once linked to broker account/order.
- Every mutable aggregate: `version BIGINT`, `created_at`, `updated_at`.
- Every command: `idempotency_scope`, `idempotency_key`, `request_digest`, `result_ref`, expiry and actor.
- Every event: event ID, type, schema version, aggregate ID/version, sequence, producer, correlation ID, causation ID, occurred/recorded timestamps.
- External identifiers and secrets must not appear in unredacted logs, telemetry or AI context.

## 4. Canonical logical entities

The names in this table MUST resolve to the canonical table names in `SCHEMA-SPECIFICATION.md`; this document defines cross-domain entity relationships and ledger semantics, not a second DDL authority. All tables use an internal primary key `id` unless a natural composite key is explicitly specified. Foreign keys are restrictive by default; delete cascades are prohibited for financial and evidence records. `reconciliation_discrepancy` is the single discrepancy aggregate; broker-specific discrepancy classification and resolution are attributes/records within that aggregate, not a parallel discrepancy table.

| Entity / table | Key attributes | Relationships and constraints |
|---|---|---|
| `broker_account_ref` | id, broker, environment, external_ref_hash, label, status, verified_at, capability_revision | Unique (broker_code, environment, external_ref_hash); environment immutable; no lifecycle mutation API |
| `environment_profile` | id, environment, endpoint_profile, credential_secret_ref, configuration_version, connection_policy_ref | Unique environment/profile; secret reference only; profile does not grant trading permission or alter broker account lifecycle |
| `instrument` | id, canonical_symbol, asset_class, currencies, price_scale, quantity_scale, metadata_version | Unique canonical identity; validated precision |
| `broker_instrument` | broker, env, instrument_id, broker_epic, precision, min_size, increment, capabilities, evidence_ref | Unique (broker, env, broker_epic); instrument mapping and capability evidence versioned |
| `instrument_capability_snapshot` | id, broker_instrument_ref, verified_at, source_ref, supported_order_types, min_size, size_step, tick_size | Immutable evidence; no capability inferred from another broker/account |
| `strategy` | id, name, owner, lifecycle | Stable identity; versions separate |
| `strategy_version` | id, strategy_id, version, artifact_digest, config_digest, runtime_profile, created_at | Unique (strategy_id, version); immutable digest |
| `trade_intent` | id, mission_id, strategy_version, env, account_ref, instrument, side, type, quantity_hint, protection, thesis, expiry, status, request_digest | FK to strategy/account/instrument; expiry mandatory; immutable request payload/digest |
| `risk_decision` | id, intent_id, policy_version, outcome, reasons, calculated_risk, currency, snapshot_ref, evaluation_sequence, evaluated_inputs_digest, decided_at | One or more evaluations per intent; immutable; approved decision references reservation |
| `risk_reservation` | id, decision_id, account_ref, currency, amount, exposure_vector, status, expiry, version | Unique active reservation key per decision; atomic capacity invariant; reservation release requires evidence |
| `orders` | id, intent_id, env, account_ref, instrument, side, type, quantity, client_order_id, price, stop, TIF, state, version, idempotency_key | Unique client_order_id within account/environment; intent FK; state changes event-backed |
| `execution_attempt` | id, order_id, attempt_no, command_type, request_hash, state, broker_ref, submitted_at, resolved_at, adapter_version, capability_revision | Unique (order_id, attempt_no); every mutation attempt persisted before network write |
| `broker_execution_fact` | id, order_id, account_ref, environment, broker_execution_ref, broker_order_ref, instrument, side, quantity, price, currency, fees_costs, broker_time, received_at, evidence_ref, adapter_version | Unique stable broker execution key where available; immutable; composite fingerprint and collision handling if no stable ID |
| `position_projection` | id, account_ref, environment, instrument_id, position_mode, direction, quantity, average_price, stop/limit, broker_position_ref, state, aggregate_version, source_watermark, as_of | Broker reference unique when stable; projection rebuilt from fills/reconciliation |
| `position_allocation` | id, position_projection_id, strategy_version_id, trade_intent_id, allocated_quantity, allocation_version | Sum allocations cannot exceed reconciled position quantity absent explicitly modeled external/unallocated quantity |
| `protection_order` | id, position_projection_id, order_id, protection_type, trigger_price, quantity, state, broker_ref | Position/order FK; broker capability evidence required; protection is not presumed active until broker confirmation |
| `portfolio_snapshot` | id, account_ref, environment, as_of, source, currency, balance, equity, margin_used, margin_available, unrealized_pnl, freshness | Immutable snapshot; source and as-of mandatory |
| `ledger_account` | id, account_ref, environment, account_code, currency, account_class | Unique scoped account_code/currency; chart-of-accounts versioned |
| `ledger_transaction` | id, account_ref, environment, transaction_type, source_fact_type, source_fact_id, source_evidence_ref, effective_at, recorded_at, currency, status, correction_of | Immutable posting batch; source fact or authorized internal adjustment required; source reference resolution must be validated before posting |
| `ledger_entry` | id, transaction_id, ledger_account_id, debit, credit, currency, instrument_id, position_projection_id | Exactly one positive debit or credit per entry; transaction balances per currency; posted entries immutable |
| `financing_fact` | id, account_ref, position_projection_id, broker_reference, amount, currency, effective_at, raw_evidence_ref | Immutable; dedupe broker reference |
| `commission_fact` | id, broker_execution_fact_id, amount, currency, broker_reference, raw_evidence_ref | Immutable; execution FK; multiple fee components allowed |
| `reconciliation_run` | id, env, account_ref, scope, start, end, status, snapshot_ref, broker_as_of, adapter_version | Immutable run metadata; unique idempotent run key |
| `reconciliation_discrepancy` | id, run_id, account_ref, environment, entity, internal_ref, broker_ref, classification, outcome, discrepancy_type, severity, delta_digest, evidence_refs, resolution_state, resolved_by, resolution_event_id | One append-only discrepancy/result aggregate; no silent overwrite; open critical discrepancy blocks affected new exposure; resolution audited |
| `audit_event` | id, aggregate_type, aggregate_id, aggregate_version, event_type, schema_version, occurred_at, recorded_at, actor_id, correlation_id, payload_ref, previous_hash, hash, action, resource_type, resource_id, payload_digest | Append-only; tamper-evident; no secret values |
| `agent_decision` | id, agent_id, model_version, prompt_digest, input_refs, output_digest, tool_scope, decision_type, expiry, status | Immutable provenance; no broker credentials or raw unrestricted execution grants |
| `config_version` | id, namespace, version, digest, author, approval, activated_at | Unique (scope, version); immutable after activation |

## 5. Core relational and accounting invariants

- Ledger posting is double-entry: for each posted transaction and currency, total debits equal total credits; each entry has exactly one positive side and zero on the other. A transaction cannot be marked POSTED unless this invariant holds.
- Ledger account identity, account currency and account/environment scope are immutable after first posting; corrections use linked compensating transactions.
- `account_id` in this conceptual model refers to the canonical `broker_account_ref.id` / scoped account reference, not a broker-supplied raw account identifier.

1. Every `trade_intent` references one immutable `strategy_version`, account, environment and instrument capability snapshot.
2. A risk-approved intent has a committed `risk_reservation` in the same transaction as the approval result; no EMS dispatch may occur without both.
3. `execution_attempt` is durably created before any broker mutation request is sent.
4. An ambiguous transport result remains `SUBMISSION_UNKNOWN`; a retry must reference the unresolved attempt and reconciliation evidence.
5. Confirmed filled quantity equals the sum of immutable non-voided execution facts plus explicit correction/reversal semantics. Never trust an OMS mutable filled_quantity as sole proof.
6. A posted ledger transaction is balanced per currency: sum(debits) = sum(credits). FX conversions are represented as explicit paired currency entries with rate source/time/model.
7. Ledger entries are append-only. Correction creates a new transaction referencing the original; no in-place rewrite.
8. A position projection is derived from execution facts and broker position evidence. A missing position response is UNKNOWN, not zero.
9. Broker account rows are never deleted or deactivated by Airbase. Permission flags are Airbase-side and cannot mutate the broker account itself.
10. Environment is immutable across order, execution, position, reservation, reconciliation and ledger references.
11. No cross-account or cross-environment FK is allowed for an order/position/reservation chain.
12. A stale snapshot cannot overwrite a newer broker execution fact; compare source sequence/time and reconciliation watermark.
13. Every projection exposes source watermark, freshness, calculation version and unresolved discrepancy count.

## 6. Transaction boundaries and concurrency

| Transaction | Atomic operations | Isolation / concurrency |
|---|---|---|
| Intent admission | Insert intent + idempotency record | Unique idempotency scope/key and request digest |
| Risk approval | Validate policy/input version; reserve capacity; insert decision; append event/outbox | Serializable or explicit row/advisory lock per portfolio/account risk bucket; retry serialization failures only before dispatch |
| OMS order creation | Create order aggregate + initial event + outbox | Optimistic aggregate version |
| EMS dispatch preparation | Create attempt + durable dispatch event | Unique order/attempt number; commit before network I/O |
| Broker report ingestion | Store raw evidence + immutable normalized fact + dedupe key + outbox | Unique broker fact key; duplicate safe |
| Portfolio projection | Consume sequenced facts and update projection | Inbox dedupe; per-aggregate sequence and version |
| Ledger posting | Create balanced transaction and entries | Single DB transaction; posted entries immutable |
| Reconciliation | Store run, snapshots, discrepancy items and resolution events | Version/watermark checks; never delete source facts |
| Correction | Append reversal/correction and compensating ledger postings | Explicit reference to original and authorization |

No database transaction remains open across broker network I/O. Cross-service operations use outbox/inbox, idempotent handlers and explicit unknown outcomes, not distributed locks held over network calls.

## 7. Indexing and retention

Required indexes include:
- Unique broker/account/environment/external-reference and execution dedupe keys.
- Unique account/environment/client_order_id and order_id/attempt_no.
- (account_id, environment, created_at) for orders, positions, snapshots and reconciliation.
- (aggregate_type, aggregate_id, aggregate_version) for ordered events.
- (account_id, environment, status, expires_at) for active reservations.
- (instrument_id, occurred_at) for market facts and valuation snapshots.
- (transaction_id, currency) and (account_id, effective_at) for ledger queries.
- Partial indexes for open discrepancies, active reservations, pending dispatch attempts and unresolved orders.

Retention must distinguish legal/accounting records, broker evidence, operational telemetry, market history and rebuildable projections. Retention durations require legal/compliance approval. Never delete immutable financial evidence merely because a projection is rebuilt or an account is no longer active.

## 8. Migration, recovery and verification

Every migration is ordered, checksummed, reviewed and tested against clean install, prior supported version, upgrade, rollback/forward recovery and restore. Schema evolution must be compatible with event/API contract versioning. Backfills are idempotent and observable.

Recovery sequence: restore database and immutable evidence; verify checksums/sequence; rebuild projections; rehydrate reservations/orders; reconnect broker read paths; reconcile all broker accounts and unresolved attempts; classify discrepancies; only then allow exposure authorization. This process never disables broker accounts.

## 9. Acceptance tests

- Constraint tests for all unique/FK/check constraints and environment isolation.
- Concurrent reservation stress proving no portfolio capacity oversubscription.
- Duplicate broker report and idempotent ingestion tests.
- Unknown-submit crash recovery and no-blind-retry tests.
- Ledger double-entry and multi-currency FX invariant tests.
- Correction/reversal and full-history reconstruction tests.
- Stale snapshot after fill and incomplete position-report tests.
- Migration upgrade/restore and projection rebuild tests.
- Audit tamper-evidence and secret-redaction tests.
- DEMO/LIVE cross-scope negative authorization tests.
- Broker account preservation tests for every emergency and recovery workflow.

## 10. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-unified-model | 2026-12-24 | Established integrated trading entity model, authority boundaries, ledger invariants, transaction boundaries and recovery requirements. |
