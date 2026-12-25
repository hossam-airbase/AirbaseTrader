# Risk Engine Specification

**Document ID:** AIRBASE-QUANT-RISK-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed engineering baseline — implementation and independent acceptance pending  
**Owner:** Risk Engineering  
**Last reviewed:** 2026-12-24  
**Normative language:** SHALL/SHALL NOT indicate mandatory requirements; SHOULD indicates a default that requires documented deviation; MAY indicates optional capability.

## 1. Purpose and authority boundary

Define deterministic pre-trade and ongoing risk authority. It is the sole authority for exposure-increasing decisions and reservation lifecycle; model/AI scores cannot override hard limits.

**Authority rule:** RiskRequest, RiskDecision, RiskPolicyVersion, RiskReservation, ExposureSnapshot, LimitEvaluation, RiskBreach, RiskOverrideRecord. These contracts are platform-internal and broker-neutral. No strategy, model, indicator, backtest, simulator or analytics service may directly invoke a broker mutation. Risk Authority owns authorization and capacity reservation; OMS owns canonical order state; EMS owns dispatch; broker evidence and reconciliation establish external execution facts; Portfolio Accounting owns financial postings.

## 2. Domain model and lifecycle

RECEIVED → INPUT_VALIDATED → LIMITS_EVALUATED → APPROVED/REJECTED/DEFERRED; approval and reservation commit atomically. Reservations transition ACTIVE → CONSUMED/RELEASE_PENDING/RELEASED/EXPIRED only after reconciled disposition.

Lifecycle transitions SHALL be explicit, versioned, validated and audited. Each aggregate has a stable identifier, optimistic concurrency version, created/updated timestamps, producer/actor identity, environment/account scope where relevant, correlation and causation IDs, and immutable transition history. Rejected transitions return a stable machine-readable reason and do not partially mutate state.

## 3. Required behavior and invariants

Validate freshness and completeness of market/account/portfolio/currency/margin/instrument data. Calculate worst-case risk from stop distance, contract multiplier, FX, spread, slippage, fees, financing and gap/stress buffer. Enforce per-order, strategy, instrument, correlated group, account, portfolio, leverage, margin, concentration, drawdown, loss, frequency and operational limits. Decimal/fixed-point math; conservative rounding; idempotent request; optimistic portfolio version; serializable/locked reservation capacity; fail closed for new exposure when authority unavailable or inputs stale. Reductions may use narrowly defined safe path but cannot increase net risk without reauthorization.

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

Risk decisions and reservations emit only the canonical event types in [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md). Risk Authority does not dispatch broker commands; the order/attempt lifecycle remains owned by [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md).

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

Property tests; concurrent reservations; boundary rounding; FX stale; stop absent; market gap; margin change; correlation stress; drawdown; duplicate request; reservation expiry; DB outage; policy rollback; privilege escalation; prove no budget overshoot under race.

The test suite SHALL include unit, property, state-machine/model-based, contract, integration, fault-injection, security-negative, recovery and load tests appropriate to the boundary. Retain test reports, fixture manifests, artifact digests, exact commit SHA, CI run identifiers and environment metadata. A green CI result is necessary but not sufficient for financial correctness.

## 8. Reference-engine reverse-engineering record

REQ-RSK-001–006, REQ-GOV-002, REQ-BE-003–007. Acceptance: no bypass path; all approvals reproducible by policy/input digest; stress and concurrency never exceed approved budget; emergency suspend blocks new exposure without disabling broker accounts.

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


## Position-aware risk authorization

Every position-management proposal MUST be evaluated against the current broker-reconciled position projection, account mode, broker position identity, residual quantity, pending close attempts, active protection state, margin/exposure, correlated portfolio risk and freshness/source watermark. A reduction-only action may use a narrowly defined risk-reducing policy, but it MUST NOT increase gross/net portfolio risk or cross zero without explicit reauthorization and new reservation. Unknown mode, stale position, unresolved discrepancy or missing protection capability fails closed for exposure increase. Risk decisions and reservations are immutable and are bound to the exact position/command digest. Position lifecycle authority is [AIR-TRD-POSITION-STATE-001](../trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md).

## Engine compatibility boundary

NautilusTrader's per-runtime RiskEngine is a design reference for deterministic validation, not a replacement for Airbase's application-level Risk Authority. Airbase requires atomic portfolio-wide reservations across concurrent strategies, bound to immutable policy and input versions, before EMS dispatch. See [AIR-NT-COMPAT-001](../engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md), [AIR-DB-001](../data/AIR-DB-001-UNIFIED-TRADING-DATABASE-AND-FINANCIAL-LEDGER.md) and [AIR-TEST-002](../quality/AIR-TEST-002-ENGINE-CONFORMANCE-AND-DIFFERENTIAL-TESTING.md).


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds position-aware risk validation for account mode, residual quantity, protection, reconciliation freshness and zero-crossing. |
