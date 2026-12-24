# Position Management Specification

**Document ID:** AIRBASE-QUANT-POS-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed engineering baseline — implementation and independent acceptance pending  
**Owner:** Position / Portfolio Engineering  
**Last reviewed:** 2026-12-24  **Last reviewed:** 2026-12-24  
**Normative language:** SHALL/SHALL NOT indicate mandatory requirements; SHOULD indicates a default that requires documented deviation; MAY indicates optional capability.

## 1. Purpose and authority boundary

Define position management domain behavior, broker reconciliation inputs, exposure aggregation and portfolio-facing projections independently from order lifecycle and strategy-local state. The canonical position aggregate states, netting/hedging semantics, protection state machine and transition authority are owned exclusively by [AIR-TRD-POSITION-STATE-001](../trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md). Order/attempt transitions remain owned by [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md). This document MUST NOT define alternative position state names or broker identity rules.

**Authority rule:** Position, PositionLot, PositionSnapshot, ProtectionState, PositionAdjustment, BrokerPositionRef, ReconciliationDelta, ExposureVector. These contracts are platform-internal and broker-neutral. No strategy, model, indicator, backtest, simulator or analytics service may directly invoke a broker mutation. Risk Authority owns authorization and capacity reservation; OMS owns canonical order state; EMS owns dispatch; broker evidence and reconciliation establish external execution facts; Portfolio Accounting owns financial postings.

## 2. Domain model and lifecycle

The canonical position lifecycle is `ABSENT → OPENING → OPEN → MODIFYING → PARTIALLY_CLOSING/CLOSING → CLOSED`, with `RECONCILIATION_REQUIRED` and `UNKNOWN` states as defined by AIR-TRD-POSITION-STATE-001. Do not use local aliases such as `FLAT_PENDING_CONFIRMATION` or `CLOSED_CONFIRMED`. Never declare CLOSED from a local close request, acknowledgement or timeout.

Lifecycle transitions SHALL be explicit, versioned, validated and audited. Each aggregate has a stable identifier, optimistic concurrency version, created/updated timestamps, producer/actor identity, environment/account scope where relevant, correlation and causation IDs, and immutable transition history. Rejected transitions return a stable machine-readable reason and do not partially mutate state.

## 3. Required behavior and invariants

Broker-confirmed executions and reconciliation are source evidence; projections are rebuildable. Model NETTING/HEDGING/UNKNOWN per verified account mode; distinguish gross/net exposure, realized/unrealized P&L, financing and currency conversion; aggregate lots and partial close only where the broker capability supports it; preserve external/manual broker activity; distinguish requested from broker-confirmed protection; represent stale/unknown state; handle corporate actions/contract expiry; prevent double counting. For Capital.com, the current official API docs do not document a partial-close quantity field; the adapter MUST reject partial-close requests rather than map them to full close.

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

Commands/queries follow the public/internal boundary in [INTERFACE-BOUNDARY-REGISTRY.md](../governance/INTERFACE-BOUNDARY-REGISTRY.md); domain facts use the canonical event names and envelope in [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md). This domain specification owns its aggregate semantics only and MUST NOT redefine transport event names.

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

The envelope is illustrative; actual field constraints, authentication and error schemas are defined in the canonical API and interface contracts. Commands SHALL be authenticated, authorized against object and environment scope, validated before mutation, idempotent, and durably recorded. Events are facts emitted after the owning transaction commits via transactional outbox. Consumers use inbox deduplication and tolerate at-least-once delivery.

## 5. Persistence, consistency and recovery

Persist authoritative aggregate state and immutable transition/evidence records in the approved stores defined by the database specification. Derived views and caches are rebuildable and SHALL NOT become an alternative source of truth. Never hold a database transaction open across broker/network I/O. Where an operation spans local persistence and external broker state, represent pending/unknown outcomes explicitly and reconcile before retry.

Recovery SHALL restore internal records, verify checksums/manifests, rebuild projections, reconcile broker state where applicable, and only then permit new exposure under current policy. Recovery/replay SHALL NOT replay external side effects. Backup and restore objectives remain subject to approved topology and business-impact analysis.

## 6. Security, permissions and operational controls

Use least-privilege workload identity, explicit resource/environment/account scope, secret references, signed artifact/config digests and audit logging. Strategy/AI workers have no broker credentials, no broker network egress and no permission to modify risk policy, account settings or LIVE activation. All externally supplied payloads are untrusted and schema-validated. Apply resource quotas, bounded queues, timeouts, cancellation, rate limits and circuit breakers. Critical telemetry must expose stale data, queue saturation, unknown outcomes, reconciliation backlog and authorization failures without leaking secrets or creating unbounded metric cardinality.

## 7. Verification and acceptance

Golden ledger/position fixtures; partial open/close; multiple fills; netting/hedging; external trade; broker adjustment; reconnect; stale snapshot; stop reject; gap; flat confirmation; projection rebuild and ledger tie-out.

The test suite SHALL include unit, property, state-machine/model-based, contract, integration, fault-injection, security-negative, recovery and load tests appropriate to the boundary. Retain test reports, fixture manifests, artifact digests, exact commit SHA, CI run identifiers and environment metadata. A green CI result is necessary but not sufficient for financial correctness.

## 8. Reference-engine reverse-engineering record

REQ-EXE-007, REQ-ITM-001–006, REQ-AUD-001–004. Acceptance: position views reconcile to broker and accounting; flat only after broker evidence; no management proposal mutates position directly.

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


## Canonical position-state authority

This specification is subordinate to AIR-TRD-POSITION-STATE-001 for position states, netting/hedging, broker position identity, protection lifecycle, reconciliation transitions and event names. All consumers MUST use the canonical event family AIR-EVT-POS-001..008. Generic partial-close behavior is conditional on a verified broker capability; it is not a promise that every adapter supports partial close.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Removes duplicate position lifecycle states and delegates state authority to AIR-TRD-POSITION-STATE-001; records broker-specific partial-close capability gating. |
