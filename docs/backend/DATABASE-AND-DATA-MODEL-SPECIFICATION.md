# Database Architecture, Schemas and Data Models
**Document ID:** AIRBASE-BE-DATA-001 | **Version:** 1.1.0-proposed | **Status:** Derivative database implementation guide; canonical logical schema and migration authority is `docs/data/SCHEMA-SPECIFICATION.md`.

## 1. Storage topology and authority
| Store | Contents | Authority |
|---|---|---|
| PostgreSQL | identity refs, config, strategies, missions, intents, reservations, OMS, reconciliation, accounting | Airbase-owned transactional state |
| Broker | balances, broker orders, executions, positions, broker protection | External financial authority |
| Outbox/inbox | durable publication and dedupe | Integration reliability |
| Append-only audit/object store | raw broker evidence, decision events, signed checkpoints | Evidence, not second ledger |
| Time-series/columnar | ticks, bars, features, analytics | Query-optimized/rebuildable |
| Object storage | signed artifacts, exports, backups | Immutable versioned objects |
| Cache | disposable snapshots | Never sole authority for risk/orders/fills/audit |

PostgreSQL is initial relational candidate. NUMERIC is mandatory for financial values. Partition only after measured retention/query evidence. Cache or event broker cannot be sole reservation/audit persistence.

## 2. Global conventions
UUID identifiers; UTC timestamptz; preserve occurred/received/recorded/broker timestamps. Money NUMERIC(p,s) plus ISO-4217 currency. Price/quantity decimal plus instrument precision/increment snapshot. Environment is non-null DEMO or LIVE and immutable on broker-facing aggregates. Store internal account UUID and keyed hash of external identifier, not full identifier in logs/events. Aggregate versions support optimistic concurrency. Idempotency records bind scope, key, canonical request digest and result. No cascade deletion from account refs. Raw payloads encrypted, content-hashed, adapter-versioned and access-audited.

## 3. Core logical model
| Aggregate/table | Key attributes | Constraints |
|---|---|---|
| broker_account_ref | id, broker, environment, external_ref_hash, label, verified_at, verification_state | unique broker/env/hash; immutable environment; no lifecycle mutation |
| instrument/broker_instrument | canonical identity, broker mapping, precision, min size, increment | unique canonical and broker mappings |
| capability_snapshot | adapter version, observed_at, evidence_ref, capabilities | immutable observation |
| strategy_version | artifact/config digest, signature, approval | immutable |
| mission | mode, environment, account_ref, state, config digest | account/env immutable |
| trade_intent | mission, strategy version, account, instrument, side, type, quantity, protection, thesis digest, expiry | immutable request body |
| risk_policy_version | version, digest, effective_at, approver | immutable |
| risk_decision | intent, request digest, result, reason codes, policy version, valid_until | immutable |
| risk_reservation | account, intent, capacity dimensions, amount, state, expiry | concurrency invariant; idempotent release |
| orders/order_transition | canonical OMS order and append-only transition history | OMS; canonical schema owns field/constraint definitions |
| execution_attempt/execution_attempt_transition | immutable EMS attempt and append-only attempt transition history | EMS; canonical schema owns field/constraint definitions |
| broker_execution_fact | immutable broker-confirmed execution fact; order may be null for external broker activity | Adapter/Reconciliation; unique stable broker reference |
| position_projection | account, instrument, side key, quantity, avg price, broker_as_of, version, freshness | derived; semantics VERIFY_AGAINST_BROKER_SPEC |
| reconciliation_run/discrepancy | scope, times, result, classification, evidence, resolution | immutable history |
| ledger_account/transaction/entry | chart of accounts, effective time, source, debit/credit, amount, currency | balanced; immutable correction |
| outbox_event/inbox_receipt | event, aggregate/version, schema, payload, consumer, processed time | unique event; unique consumer/event |
| audit_event | subject, type, timestamps, digest, previous hash, checkpoint | append-only roles |
| idempotency_record | scope, key, request digest, response ref, expiry | unique scope/key |
| config_version/secret_reference | schema, version, digest, approvals; provider/path/environment | immutable config; reference only |

## 4. Reference PostgreSQL DDL
~~~sql
CREATE TYPE broker_environment AS ENUM ('DEMO', 'LIVE');
CREATE TYPE reservation_state AS ENUM ('ACTIVE', 'CONSUMED', 'RELEASED', 'EXPIRED');
CREATE TABLE broker_account_ref (
 id uuid PRIMARY KEY, broker text NOT NULL,
 environment broker_environment NOT NULL,
 external_ref_hash bytea NOT NULL, display_label text NOT NULL,
 status text NOT NULL, verified_at timestamptz, verification_state text NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(),
 UNIQUE (broker, environment, external_ref_hash),
 UNIQUE (id, environment)
);
CREATE TABLE trade_intent (
 id uuid PRIMARY KEY, environment broker_environment NOT NULL,
 account_ref uuid NOT NULL, instrument_id uuid NOT NULL, mission_id uuid,
 strategy_version_id uuid, request_digest bytea NOT NULL, request jsonb NOT NULL, state text NOT NULL,
 aggregate_version bigint NOT NULL DEFAULT 1,
 created_at timestamptz NOT NULL DEFAULT now(),
 FOREIGN KEY (account_ref, environment) REFERENCES broker_account_ref(id, environment)
);
CREATE TABLE risk_reservation (
 id uuid PRIMARY KEY, intent_id uuid NOT NULL UNIQUE REFERENCES trade_intent(id),
 account_ref uuid NOT NULL REFERENCES broker_account_ref(id),
 capacity_key text NOT NULL, reserved_amount numeric(28,10) NOT NULL CHECK (reserved_amount >= 0),
 currency char(3) NOT NULL, state reservation_state NOT NULL,
 expires_at timestamptz NOT NULL, created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX risk_reservation_active_idx ON risk_reservation(account_ref, capacity_key, expires_at)
 WHERE state = 'ACTIVE';
CREATE TABLE outbox_event (
 event_id uuid PRIMARY KEY, aggregate_type text NOT NULL, aggregate_id uuid NOT NULL,
 aggregate_version bigint NOT NULL, event_type text NOT NULL, schema_version text NOT NULL,
 occurred_at timestamptz NOT NULL, payload jsonb NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(), published_at timestamptz
);
CREATE INDEX outbox_unpublished_idx ON outbox_event(created_at) WHERE published_at IS NULL;

CREATE TABLE orders (
 id uuid PRIMARY KEY, intent_id uuid NOT NULL REFERENCES trade_intent(id),
 environment broker_environment NOT NULL, account_ref uuid NOT NULL REFERENCES broker_account_ref(id),
 instrument_id uuid NOT NULL, side text NOT NULL, order_type text NOT NULL,
 quantity numeric(28,10) NOT NULL CHECK (quantity > 0),
 state text NOT NULL, aggregate_version bigint NOT NULL,
 request_digest bytea NOT NULL, idempotency_key text NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(),
 UNIQUE(environment, account_ref, idempotency_key)
);
CREATE TABLE order_transition (
 id uuid PRIMARY KEY, order_id uuid NOT NULL REFERENCES orders(id),
 aggregate_version bigint NOT NULL, from_state text, to_state text NOT NULL,
 reason_code text NOT NULL, source_authority text NOT NULL, event_id uuid, occurred_at timestamptz NOT NULL,
 UNIQUE(order_id, aggregate_version)
);
CREATE TABLE execution_attempt (
 id uuid PRIMARY KEY, order_id uuid NOT NULL REFERENCES orders(id),
 attempt_no integer NOT NULL CHECK (attempt_no > 0), state text NOT NULL,
 request_digest bytea NOT NULL, broker_order_ref text, adapter_version text NOT NULL,
 created_at timestamptz NOT NULL DEFAULT now(), submitted_at timestamptz, resolved_at timestamptz,
 UNIQUE(order_id, attempt_no)
);
CREATE TABLE execution_attempt_transition (
 id uuid PRIMARY KEY, execution_attempt_id uuid NOT NULL REFERENCES execution_attempt(id),
 aggregate_version bigint NOT NULL, from_state text, to_state text NOT NULL,
 reason_code text NOT NULL, source_authority text NOT NULL, event_id uuid, occurred_at timestamptz NOT NULL,
 UNIQUE(execution_attempt_id, aggregate_version)
);
CREATE TABLE broker_execution_fact (
 id uuid PRIMARY KEY, order_id uuid REFERENCES orders(id),
 broker text NOT NULL, environment broker_environment NOT NULL, account_ref uuid NOT NULL REFERENCES broker_account_ref(id),
 broker_execution_ref text, instrument_id uuid NOT NULL, quantity numeric(28,10) NOT NULL,
 price numeric(28,10) NOT NULL, currency char(3) NOT NULL, costs jsonb NOT NULL DEFAULT '{}'::jsonb,
 broker_time timestamptz, received_at timestamptz NOT NULL, evidence_ref text NOT NULL,
 UNIQUE(broker, environment, account_ref, broker_execution_ref)
);
CREATE TABLE inbox_receipt (
 consumer_name text NOT NULL, event_id uuid NOT NULL,
 processed_at timestamptz NOT NULL DEFAULT now(), result_digest bytea,
 PRIMARY KEY(consumer_name, event_id)
);
~~~
Production migrations add RLS/role grants, all FKs, retention/partition strategy, measured indexes, encryption and rollback/forward-fix. JSONB is not a substitute for relational constraints on financial invariants.

## 5. Transaction/consistency rules
Risk decision + reservation + outbox commit atomically. OMS order intent + idempotency + dispatch outbox commit atomically. Inbox receipt and local transition commit atomically. Never hold DB transaction across broker I/O. Use serializable isolation or proven explicit locking for capacity. Optimistic update requires expected aggregate version. Broker evidence immutable; projections corrected by rebuild/compensating event. Ledger postings balance per currency. Cross-context writes prohibited.

## 6. Lifecycle and migrations
Classify public/internal/confidential/restricted-financial/secret. Secrets never enter SQL payloads/events/logs/traces/prompts/exports. Retention, privacy and legal hold require jurisdictional review. Each migration has immutable version/checksum, owner, forward plan, rollback/restore strategy and compatibility window. CI tests clean install, upgrade, fixtures, constraints, concurrency, RLS and restore.


## 7. Canonical schema and migration ownership

This document is derivative. [SCHEMA-SPECIFICATION.md](../data/SCHEMA-SPECIFICATION.md) owns the canonical logical entities, field semantics, constraints, table names and migration policy. This document owns storage topology, database operational controls and illustrative implementation guidance only. Any disagreement must be resolved in the canonical schema and reflected here in the same change.

The proposed physical migration root is `database/migrations/postgresql/`; it is not present yet. Do not create or apply production DDL from this document. The outbox `schema_version` is a string semantic version for the registered event contract, matching [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md).

The DDL above is intentionally incomplete and non-deployable; it demonstrates relational constraints only. Production migrations must include the full canonical model, indexes, RLS/role grants, encryption, constraints, rollback/forward recovery and automated migration tests.
