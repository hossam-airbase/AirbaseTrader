# Database and Persistence Specification

**Document ID:** AIR-DATA-SCHEMA-001  
**Version:** 2.1.0-proposed  
**Status:** Proposed canonical logical schema and migration authority; physical migration implementation not yet present.  
**Owner:** Data Platform / Domain Architecture  
**Last reviewed:** 2026-12-24  
**Applicable baseline:** Airbase Trader Pro engineering baseline 1.x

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
| trade_intent | id, mission_id nullable, strategy_version, env, account_ref, instrument, side, type, quantity_hint, protection, thesis, expiry, status, request_digest | account/env/status/time indexes; immutable request terms | Intent Gateway |
| risk_policy_version | id, version, digest, effective_at, approved_by | immutable | Risk |
| risk_decision | id, intent_id, policy_version, outcome, reasons, calculated_risk, currency, snapshot_ref | unique intent/evaluation sequence | Risk |
| risk_reservation | id, decision_id, account_ref, currency, amount, status, expiry, version | active reservation constraints and transactional locking | Risk |
| orders | id, intent_id, env, account_ref, instrument, side, type, quantity, state, version, idempotency_key | unique env/account/key | OMS |
| order_transition | id, order_id, from/to, reason, source, event_ref, occurred_at | append-only; order/time index | OMS |
| execution_attempt | id, order_id, attempt_no, request_hash, state, broker_ref, submitted/resolved_at, adapter_version, capability_revision | unique order/attempt; immutable attempt identity | EMS |
| execution_attempt_transition | id, execution_attempt_id, aggregate_version, from/to, reason, source, event_ref, occurred_at | append-only; unique attempt/version | EMS |
| broker_execution_fact | id, order_id nullable for external activity, account_ref, environment, broker_execution_ref, instrument, quantity, price, currency, fees/costs, broker_time, received_at, evidence_ref | unique broker/env/account/execution ref when stable; immutable; dedupe fingerprint fallback documented | EMS / Broker Reconciliation |
| position_projection | id, account_ref, instrument, direction, quantity, average_price, stop/limit, broker_ref, state, as_of | unique broker position ref | Position |
| reconciliation_run | id, env, account_ref, start/end, status, snapshot_ref | account/time index | Reconciliation |
| reconciliation_discrepancy | id, run_id, entity, internal/broker refs, classification, state, evidence_ref | unresolved index | Reconciliation |
| audit_event | id, aggregate/type/version, event type/schema, timestamps, actor, correlation, payload_ref, previous_hash, hash | unique aggregate/version; append-only | Black Box |
| outbox_event / inbox_receipt | event payload and publish state; consumer/event receipt | unique consumer/event | Infrastructure |
| config_version | id, namespace, version, digest, author, approval, activated_at | immutable | Config |
| notification | id, dedupe_key, severity, category, subject, state, timestamps | unique active dedupe key | Notification |
| environment_profile | id, environment, endpoint_profile, secret_ref, configuration_version | unique environment/profile; secret reference only; endpoint/environment explicitly bound; does not grant trading permission | Account Boundary |
| instrument_capability_snapshot | id, broker_instrument_ref, verified_at, source_ref, supported_order_types, min_size, size_step, tick_size, capability_digest | immutable evidence snapshot; unique broker instrument/revision; no capability inferred across accounts | Catalog |
| position_allocation | id, position_projection_id, strategy_version_id, trade_intent_id, allocated_quantity, allocation_version | allocation sum cannot exceed reconciled quantity unless explicit unallocated quantity is recorded | Position |
| protection_order | id, position_projection_id, order_id, protection_type, trigger_price, quantity, state, broker_ref | broker-confirmed status only; position and OMS order FKs; account/environment scope enforced | Position / OMS |
| portfolio_snapshot | id, account_ref, environment, as_of, source, currency, balance, equity, margin_used, margin_available, unrealized_pnl, freshness | immutable source snapshot; account/environment/as-of index | Portfolio |
| ledger_account | id, account_ref, environment, account_code, currency, account_class | unique scoped account_code/currency; chart-of-accounts versioned | Portfolio Accounting |
| ledger_transaction | id, account_ref, environment, transaction_type, source_fact_id, effective_at, recorded_at, currency, status, correction_of | immutable posting batch; source fact or approved internal adjustment required; unique source posting idempotency | Portfolio Accounting |
| ledger_entry | id, transaction_id, ledger_account_id, debit, credit, currency, instrument_id, position_projection_id | exactly one of debit/credit positive; transaction balances per currency; posted entries immutable | Portfolio Accounting |
| financing_fact | id, account_ref, position_projection_id, broker_reference, amount, currency, effective_at, raw_evidence_ref | immutable broker fact; dedupe by broker/account/environment identity | Broker Adapter / Accounting |
| commission_fact | id, execution_fact_id, amount, currency, broker_reference, raw_evidence_ref | immutable broker fact; execution FK; multiple fee components allowed | Broker Adapter / Accounting |
| agent_decision | id, agent_id, model_version, prompt_digest, input_refs, output_digest, tool_scope, decision_type, expiry, status | immutable provenance; no credentials or unrestricted execution grants | AI Governance |
| experiment_run | id, strategy version, dataset/cost model versions, params digest, seed, metrics, artifact_ref | immutable inputs | Research |

## 3.1 Integrated ledger, position and governance entities

The following rows extend the initial core schema to cover the ledger, allocation, protection, snapshot and agent evidence requirements in [AIR-DB-001](AIR-DB-001-UNIFIED-TRADING-DATABASE-AND-FINANCIAL-LEDGER.md). They are canonical logical entities, not deployed tables; the physical migration root remains unimplemented.

| environment_profile | id, environment, endpoint_profile, secret_ref, configuration_version | unique environment/profile; secret reference only; endpoint/environment explicitly bound; does not grant trading permission | Account Boundary |
| instrument_capability_snapshot | id, broker_instrument_ref, verified_at, source_ref, supported_order_types, min_size, size_step, tick_size, capability_digest | immutable evidence snapshot; unique broker instrument/revision; no capability inferred across accounts | Catalog |
| position_allocation | id, position_projection_id, strategy_version_id, trade_intent_id, allocated_quantity, allocation_version | allocation sum cannot exceed reconciled quantity unless explicit unallocated quantity is recorded | Position |
| protection_order | id, position_projection_id, order_id, protection_type, trigger_price, quantity, state, broker_ref | broker-confirmed status only; position and OMS order FKs; account/environment scope enforced | Position / OMS |
| portfolio_snapshot | id, account_ref, environment, as_of, source, currency, balance, equity, margin_used, margin_available, unrealized_pnl, freshness | immutable source snapshot; account/environment/as-of index | Portfolio |
| ledger_account | id, account_ref, environment, account_code, currency, account_class | unique scoped account_code/currency; chart-of-accounts versioned | Portfolio Accounting |
| ledger_transaction | id, account_ref, environment, transaction_type, source_fact_id, effective_at, recorded_at, currency, status, correction_of | immutable posting batch; source fact or approved internal adjustment required; unique source posting idempotency | Portfolio Accounting |
| ledger_entry | id, transaction_id, ledger_account_id, debit, credit, currency, instrument_id, position_projection_id | exactly one of debit/credit positive; transaction balances per currency; posted entries immutable | Portfolio Accounting |
| financing_fact | id, account_ref, position_projection_id, broker_reference, amount, currency, effective_at, raw_evidence_ref | immutable broker fact; dedupe by broker/account/environment identity | Broker Adapter / Accounting |
| commission_fact | id, execution_fact_id, amount, currency, broker_reference, raw_evidence_ref | immutable broker fact; execution FK; multiple fee components allowed | Broker Adapter / Accounting |
| agent_decision | id, agent_id, model_version, prompt_digest, input_refs, output_digest, tool_scope, decision_type, expiry, status | immutable provenance; no credentials or unrestricted execution grants | AI Governance |


`reconciliation_discrepancy` is the single discrepancy entity. Broker discrepancy type, severity, evidence and resolution are attributes of the same aggregate; do not create a second `broker_discrepancy` table. `audit_record` maps to `audit_event`; `configuration_version` maps to `config_version`; `account_environment` maps to `environment_profile`.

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


## 8. Canonical schema authority and ownership

This document is the single canonical logical data model and schema authority. `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` is a derivative implementation guide for storage topology, security, reference SQL and runtime persistence practices; it MUST NOT independently redefine entity names, keys, constraints or ownership. Domain specifications define business semantics and reference this model.

**Canonical ownership:**
- Risk Authority: risk policies, decisions and reservations.
- OMS: orders and order transitions.
- EMS: execution attempts and attempt transitions.
- Broker Adapter/Reconciliation: immutable broker execution facts and raw evidence references.
- Position: rebuildable broker-confirmed position projections.
- Portfolio Accounting: immutable ledger accounts, transactions and entries.
- Black Box: append-only audit/evidence records and checkpoints.
- Infrastructure: transactional outbox, inbox and idempotency records.
- Account Boundary: broker account references and verification metadata.

No service may write another context's authoritative tables. Cross-context access uses versioned contracts/read models, not direct database access.

## 9. Canonical order/execution persistence mapping

The canonical OMS/EMS state machines in [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md) map to these logical tables:

| Aggregate / fact | Canonical tables | Write owner | Mutability |
|---|---|---|---|
| OMS Order | `orders` | OMS | Current state updated with optimistic version; history append-only |
| OMS transition | `order_transition` | OMS | Append-only; unique order/version |
| EMS ExecutionAttempt | `execution_attempt` | EMS | Current attempt state/version; attempt identity immutable |
| EMS attempt transition | `execution_attempt_transition` | EMS | Append-only; unique attempt/version |
| Broker execution fact | `broker_execution_fact` | Adapter/Reconciliation | Append-only, deduplicated by broker identity |
| Position projection | `position_projection` | Position/Reconciliation | Rebuildable projection with broker as-of and source version |
| Reconciliation evidence | `reconciliation_run`, `reconciliation_discrepancy` | Reconciliation | Run history and discrepancy disposition retained |

The broker remains authoritative for broker-side orders, executions, positions and account facts. Airbase records broker evidence and derived projections; an Airbase order row is not proof that the broker accepted an order.

## 10. Physical migration authority and policy

The physical PostgreSQL migration root is proposed as `database/migrations/postgresql/`. This directory does not yet exist in the reviewed repository; no production migration or physical schema is claimed to exist. When implementation starts, all PostgreSQL DDL changes MUST be made through this single ordered migration stream. Do not maintain a second DDL authority in backend documentation.

Migration requirements:
1. Each migration has immutable, monotonically ordered ID, description, owner, checksum and target schema version.
2. Applied migration content is never edited or reused; corrections are new forward migrations.
3. Migration runner records migration ID, checksum, applied timestamp, deploy artifact digest and execution result in a protected migration ledger.
4. Use expand-contract for rolling upgrades; old/new application versions must coexist safely during the declared compatibility window.
5. Destructive operations require data inventory, backup verification, restore test, lock/downtime assessment, approval and forward-recovery plan.
6. Rollback is permitted only when tested and data-safe; otherwise use a compensating forward migration.
7. Migration tests cover clean install, upgrade from supported prior versions, constraints, concurrent reservations, RLS/grants, backfill, failure mid-migration and restore.
8. Schema drift is detected against migration-derived schema; manual production DDL is prohibited except documented emergency with immediate migration reconciliation.
9. Account references and financial/audit evidence MUST NOT be cascade-deleted. Environment/account scope and financial precision constraints are enforced in the database.
10. Outbox `schema_version` is a string SemVer matching the canonical event contract, not an integer global event catalogue version.

## 11. Change history

| Version | Date | Change |
|---|---|---|
| 2.0.0-proposed | 2026-12-24 | Establish canonical logical schema, separate OMS/EMS/broker fact persistence and proposed PostgreSQL migration root/policy; replaces the prior fills entity with broker_execution_fact. |
| 2.1.0-proposed | 2026-12-24 | Adds canonical logical entities for environment profiles, capability snapshots, allocations, protection, portfolio snapshots, double-entry ledger, financing/commission facts and agent decisions; maps AIR-DB-001 concepts to one schema authority. |


## Integrated trading database authority

[ AIR-DB-001 ](AIR-DB-001-UNIFIED-TRADING-DATABASE-AND-FINANCIAL-LEDGER.md) defines the integrated entity responsibilities, broker-fact authority, ledger semantics, transaction boundaries, recovery invariants and cross-domain relationships. This document remains the canonical field-level logical relational schema and migration naming/compatibility authority. AIR-DB-001 must not be used to create a second physical DDL or conflicting column definition; all field-level changes are reconciled here.
