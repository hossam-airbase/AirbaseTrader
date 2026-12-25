# Execution Management System Specification

**Document ID:** AIRBASE-QUANT-EMS-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed engineering baseline — implementation and independent acceptance pending  
**Owner:** EMS / Execution Engineering  
**Last reviewed:** 2026-12-24  
**Normative language:** SHALL/SHALL NOT indicate mandatory requirements; SHOULD indicates a default that requires documented deviation; MAY indicates optional capability.

## 1. Purpose and authority boundary

Specify the controlled dispatch boundary from OMS-authorized commands to broker adapters, including preflight, routing, pacing, retries, execution reports and recovery.

**Authority rule:** ExecutionCommand, AuthorizationEnvelope, RouteDecision, ExecutionAttempt, BrokerResponse, ExecutionReport, CapabilitySnapshot, ReconciliationRequest. These contracts are platform-internal and broker-neutral. No strategy, model, indicator, backtest, simulator or analytics service may directly invoke a broker mutation. Risk Authority owns authorization and capacity reservation; OMS owns canonical order state; EMS owns dispatch; broker evidence and reconciliation establish external execution facts; Portfolio Accounting owns financial postings.

## 2. Domain model and lifecycle

The canonical EMS aggregate is `ExecutionAttempt`, with its own immutable identity and lifecycle defined exclusively by [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md). EMS MUST NOT define a competing transport state machine. Internal scheduler/queue phases are implementation telemetry, not persisted domain states unless separately specified and approved.

Canonical progression is `CREATED → DISPATCH_READY → SENDING`; then definitive rejection becomes `BROKER_REJECTED`, ambiguous transmission becomes `SUBMISSION_UNKNOWN`, and asynchronous acknowledgement becomes `ACKNOWLEDGED_PENDING_CONFIRMATION`. Both uncertain and asynchronous paths reconcile to broker-confirmed working/partial/full fill/cancel/rejection, `RECONCILED_ABSENT`, or `MANUAL_REVIEW`. A retry after proven absence creates a new attempt identity and requires fresh risk authorization/reservation. The OMS Order aggregate and its public lifecycle remain separately owned by OMS.

Lifecycle transitions SHALL be explicit, versioned, validated and audited. Each aggregate has a stable identifier, optimistic concurrency version, created/updated timestamps, producer/actor identity, environment/account scope where relevant, correlation and causation IDs, and immutable transition history. Rejected transitions return a stable machine-readable reason and do not partially mutate state.

## 3. Required behavior and invariants

EMS alone may call BrokerPort. Validate signature/digest, scope, expiry, nonce, environment/account, capability snapshot, instrument constraints, current reservation, kill/suspension state and rate budget immediately before dispatch. Persist dispatch attempt before I/O; bounded queues; per-account/instrument serialization where required; rate-limit scheduler; no automatic retry for unknown outcome; reconcile before retry; circuit breaker blocks new sends but leaves read/reconciliation paths active.

Additional invariants:
- Financial values use decimal/fixed-point representations with explicit currency, unit, scale and rounding policy. Binary floating point SHALL NOT be authoritative for money, price, quantity, margin or P&L.
- All timestamps are UTC instants with source clock and event-time/receive-time distinction where applicable. Ordering is based on explicit sequence/version, not wall-clock assumptions alone.
- Idempotency keys are scoped to principal, operation and environment. Reuse with a different request digest is a conflict.
- Unknown, stale, missing, contradictory and estimated values remain explicit states; they are never silently coerced into valid facts.
- Published policies, artifacts, datasets, model assumptions and configuration are immutable and content-addressed. Corrections create new versions or compensating records.
- DEMO and LIVE data, identities, secrets, endpoints and deployments are isolated. No environment fallback or implicit LIVE activation is permitted.
- Capital.com DEMO and LIVE account existence/configuration are immutable from Airbase. No account disable/delete/deactivate/close operation is permitted. Emergency restriction acts only on Airbase grants and new exposure; existing positions remain visible, monitored and reconciled.
- Broker-specific semantics not established by testable evidence are tagged `VERIFY_AGAINST_BROKER_SPEC`.

## 4. Interfaces and event contracts

The implementation SHALL expose versioned commands/queries through the API and internal protocol standards, and facts through [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md). BrokerPort remains adapter-private under [INTERFACE-BOUNDARY-REGISTRY.md](../governance/INTERFACE-BOUNDARY-REGISTRY.md). The canonical OMS/EMS state machine is [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md).

Minimum command envelope:
```json
{
  "command_id": "uuid",
  "schema_version": "1.0.0",
  "idempotency_key": "opaque-client-key",
  "actor": {"type": "service", "id": "principal-id"},
  "scope": {"environment": "DEMO", "account_ref": "opaque-account-ref"},
  "aggregate_id": "uuid",
  "expected_version": 7,
  "correlation_id": "uuid",
  "causation_id": "uuid",
  "occurred_at": "2026-12-24T12:00:00Z",
  "payload": {}
}
```

The envelope is illustrative; actual field constraints, authentication and error schemas are defined in the shared API contract. Commands SHALL be authenticated, authorized against object and environment scope, validated before mutation, idempotent, and durably recorded. Events are facts emitted after the owning transaction commits via transactional outbox. Consumers use inbox deduplication and tolerate at-least-once delivery.

## 5. Persistence, consistency and recovery

Persist authoritative aggregate state and immutable transition/evidence records in the approved stores defined by the database specification. Derived views and caches are rebuildable and SHALL NOT become an alternative source of truth. Never hold a database transaction open across broker/network I/O. Where an operation spans local persistence and external broker state, represent pending/unknown outcomes explicitly and reconcile before retry.

Recovery SHALL restore internal records, verify checksums/manifests, rebuild projections, reconcile broker state where applicable, and only then permit new exposure under current policy. Recovery/replay SHALL NOT replay external side effects. Backup and restore objectives remain subject to approved topology and business-impact analysis.

## 6. Security, permissions and operational controls

Use least-privilege workload identity, explicit resource/environment/account scope, secret references, signed artifact/config digests and audit logging. Strategy/AI workers have no broker credentials, no broker network egress and no permission to modify risk policy, account settings or LIVE activation. All externally supplied payloads are untrusted and schema-validated. Apply resource quotas, bounded queues, timeouts, cancellation, rate limits and circuit breakers. Critical telemetry must expose stale data, queue saturation, unknown outcomes, reconciliation backlog and authorization failures without leaking secrets or creating unbounded metric cardinality.

## 7. Verification and acceptance

Broker contract tests; delayed/lost response; rate limit; connection reset before/after send; duplicate ack/fill; invalid authorization; expired grant; capability downgrade; clock skew; queue saturation; adapter crash; recovery without resubmit.

The test suite SHALL include unit, property, state-machine/model-based, contract, integration, fault-injection, security-negative, recovery and load tests appropriate to the boundary. Retain test reports, fixture manifests, artifact digests, exact commit SHA, CI run identifiers and environment metadata. A green CI result is necessary but not sufficient for financial correctness.

## 8. Reference-engine reverse-engineering record

REQ-EXE-001–007, REQ-BE-011–013, REQ-DEP-*. Acceptance: strategy runtime cannot access broker egress; dispatch requires exact unexpired authorization; unknown outcome is reconciled before any retry; account lifecycle methods absent.

For each candidate component, record repository URL, exact commit/tag, source paths, license/SPDX identifier, transitive dependency and SBOM impact, security advisories, test suites/coverage evidence, benchmark workload/results, failure semantics, persistence model, extension points, operational dependencies and adaptation plan. Use a component decision record with outcomes **Adopt**, **Adapt**, **Reimplement**, **Reject** or **Defer**. Adoption requires legal/license approval, threat-model review, reproducible tests, pinned version, upgrade policy and an ADR. No source code is copied and no dependency is added merely because a reference engine implements a similar feature.

## 9. Implementation work packages

1. Domain types, schemas, invariants and state machine.
2. Application services, authorization policies and idempotent commands.
3. Persistence migrations, outbox/inbox and projections.
4. API/event adapters and observability.
5. Deterministic unit/property/state-machine tests.
6. Integration, failure-injection, security and recovery tests.
7. Runbooks, dashboards, operational SLO proposals and ADRs.
8. Evidence package and traceability update.

## 10. Definition of done

- All normative requirements map to canonical SRS IDs, implementation owners, API/event/schema contracts and automated tests.
- No forbidden authority path or account lifecycle operation exists.
- State transitions, retries, failure handling and recovery are deterministic and documented.
- Financial arithmetic, timestamps, data provenance and unknown-state behavior are explicit.
- Security, performance and operational trade-offs are measured or explicitly marked OPEN.
- Documentation and diagrams match implementation; exact commit and CI evidence are retained.
- Status remains **Specified** until code exists; **Implemented**, **Tested**, **Integrated**, **Operational** and **Production-approved** require separate evidence.


## Position execution boundary

EMS dispatches the authorized OMS close/modify command and records an immutable ExecutionAttempt. The attempt MUST bind the exact Airbase position ID, broker position reference where available, account mode, residual quantity, capability revision, risk authorization and idempotency identity. EMS does not update position quantity from a submit acknowledgement. Position quantity and state are updated only from idempotent broker execution facts and reconciled broker position reports. Unknown close submission outcome remains unknown and is reconciled before retry. See [AIR-TRD-POSITION-STATE-001](../trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md), [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md) and [SCHEMA-SPECIFICATION.md](../data/SCHEMA-SPECIFICATION.md).

## Compatibility and canonical lifecycle references

EMS owns dispatch attempts, broker mutation transport and normalized broker response ingestion; it does not own canonical intent/risk authorization or business order lifecycle. Canonical transitions are in [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md). NautilusTrader's integrated ExecutionEngine is mapped to the separate Airbase OMS/EMS boundary in [AIR-NT-COMPAT-001](../engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md). Dispatch persistence and unknown-submit behavior follow [AIR-DB-001](../data/AIR-DB-001-UNIFIED-TRADING-DATABASE-AND-FINANCIAL-LEDGER.md).


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Defines position-scoped dispatch identity and broker-confirmed position projection updates. |
