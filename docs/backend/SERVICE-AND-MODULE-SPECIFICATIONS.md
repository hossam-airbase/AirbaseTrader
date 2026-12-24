# Backend Service and Module Specifications
**Document ID:** AIRBASE-BE-SVC-001 | **Version:** 1.0.0-proposed | **Status:** Proposed implementation baseline

## 1. Decomposition policy
Begin with a modular core and separately sandboxed workers. Extract a network service only for independently measured scaling, fault containment, security boundary, release cadence or team ownership. Every service declares owner, bounded context, authoritative aggregates, read/write permissions, contracts, dependencies, failure policy, readiness, SLO, resource budget, data classification, secrets, runbook and recovery test.

## 2. Service catalogue
| Service | Owns | Interface | Forbidden authority |
|---|---|---|---|
| Identity & Policy | principals, roles, grants, policy versions | OIDC/JWT and policy API | broker account lifecycle |
| Account Boundary | immutable broker refs, environment binding, discovery evidence | account query/discovery | disabling/deleting broker accounts |
| Configuration Registry | versioned config and approvals | config API | secret material |
| Market Data | normalized quotes/bars and quality | ingest, snapshot, stream | order/fill truth |
| Instrument Catalog | canonical instruments, broker mappings/capabilities | catalog API | assuming unsupported features |
| Intelligence | features, regime, liquidity, opportunity observations | feature API/events | trade authorization |
| Strategy Registry | immutable artifacts/config versions | registry API | broker credentials |
| Strategy Runtime/Fleet | worker lifecycle, health, emitted intents | worker protocol | broker submission |
| Intent Gateway | canonical TradeIntent validation | typed command/API | capital reservation |
| Risk Authority | policies, decisions, atomic reservations, Airbase restrictions | evaluate/reserve/release | broker account lifecycle |
| OMS | order intent, idempotency, state transitions | order API | inventing fills |
| EMS/Broker Adapter | protocol, auth/session, raw responses, streams | BrokerPort | strategy decisions |
| Reconciliation | broker comparisons and discrepancy cases | reconcile API/job | rewriting raw broker facts |
| Position Projection | broker-confirmed position view | query/events | financial ledger |
| Portfolio Accounting | postings, balances, P&L | accounting API | treating estimates as facts |
| Black Box | immutable correlated evidence | evidence query/export | execution/risk/accounting mutation |
| Notification | inbox, delivery, preferences | notification API/stream | order authorization |
| Analytics | read models and aggregates | analytics API | authoritative writes |

## 3. Module architecture
Dependency direction: domain -> application -> ports -> adapters.
- Domain: aggregates, value objects, policies and events; no I/O framework.
- Application: command/query handlers, authorization and transaction orchestration.
- Ports: explicit interfaces for persistence, clock, broker and event publishing.
- Adapters: PostgreSQL, transport, REST/gRPC, broker SDK and storage.
- Contracts: versioned DTOs/events; ORM entities never cross boundaries.
Other modules cannot mutate an owner's tables or import its persistence implementation. Cross-context collaboration uses APIs/events and published read models.

## 4. Critical commands
**Risk:** Input canonical TradeIntent, immutable account/instrument snapshots, expected policy version, idempotency key and correlation ID. Output RiskDecision plus reservation or denial. Decision binds request digest, account/environment, instrument, side, size, protection, strategy/mission, policy digest, expiry and reservation ID. Capacity validation and reservation creation are one serializable or equivalently concurrency-safe transaction. Changed request requires new digest and authorization.

**OMS:** Accept only valid RiskAuthorization and reservation. Persist Order aggregate and Outbox event in one transaction. EMS validates freshness and environment immediately before dispatch. External submit once unless broker idempotency is proven. Ambiguous result enters SUBMISSION_UNKNOWN; reconcile before retry.

**Reconciliation:** Fetch broker orders, executions/transactions, positions and account snapshots under verified quotas. Persist raw evidence first, normalize with adapter version, compare projections and create discrepancy records. Never overwrite raw evidence. Resolve only from broker facts or explicit operator adjudication with evidence.

## 5. Health and lifecycle
/health/live: process progress only. /health/ready: safe to accept declared workload. /health/dependencies: dependency state with degraded/unknown. /health/version: commit, artifact/config digest and schema versions; no secrets. Risk Authority is not ready for new exposure if policy store or atomic reservation is unavailable. Adapter may be alive but disconnected. Position projection may remain readable with stale timestamp. Liveness is not trading permission.

Graceful shutdown stops command admission, drains worker leases, commits local transactions/outbox, closes streams and flushes telemetry. It must not cancel or close broker positions as a shutdown side effect.

## 6. Error taxonomy
VALIDATION_ERROR, AUTHENTICATION_REQUIRED, AUTHORIZATION_DENIED, POLICY_DENIED, STALE_VERSION, IDEMPOTENCY_CONFLICT, DEPENDENCY_UNAVAILABLE, RATE_LIMITED, BROKER_REJECTED, BROKER_OUTCOME_UNKNOWN, RECONCILIATION_REQUIRED, INTEGRITY_FAILURE, INTERNAL_FAILURE. Include stable code, retryability, safe message, correlation ID and evidence reference. Ambiguous external operations are not automatically retryable.

## 7. Verification and extraction
Architecture tests prohibit cross-module persistence imports and dependency cycles. Property tests prove reservation capacity under concurrency. State-machine tests cover duplicate/delayed/out-of-order broker updates. Fault tests cover DB commit/publication gap and broker timeout after receipt. Security tests prove workers cannot reach broker, secrets or persistence write endpoints. Shutdown tests prove no account/position lifecycle mutation. Service extraction requires ADR with measured need, ownership, contracts, migration, consistency, SLO, security boundary, rollback, runbook and benchmark.
