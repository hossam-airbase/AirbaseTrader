# Backend Service and Module Specifications
**Document ID:** AIRBASE-BE-SVC-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed canonical service ownership baseline  
**Owner:** Backend Platform / System Architecture  
**Last reviewed:** 2026-12-24  
**Applicable baseline:** Airbase Trader Pro engineering baseline 1.x

## 1. Decomposition policy
Begin with a modular core and separately sandboxed workers. Extract a network service only for independently measured scaling, fault containment, security boundary, release cadence or team ownership. Every service declares owner, bounded context, authoritative aggregates, read/write permissions, contracts, dependencies, failure policy, readiness, SLO, resource budget, data classification, secrets, runbook and recovery test.

## 2. Canonical service catalogue

Service IDs are stable lowercase kebab-case identifiers used in deployment manifests, workload identity, telemetry, service registry and contract ownership. Display names are explanatory labels only. A module inside a deployable is not automatically a service; the catalogue lists logical ownership boundaries, while actual deployment extraction requires an ADR and operational evidence.

| Service ID | Display name | Owns | Interface | Forbidden authority |
|---|---|---|---|---|
| `identity-policy` | Identity & Policy | principals, roles, grants, policy versions | OIDC/JWT and policy API | broker account lifecycle |
| `account-boundary` | Account Boundary | immutable broker refs, environment binding, discovery evidence | account query/discovery | disabling/deleting broker accounts |
| `configuration-registry` | Configuration Registry | versioned config and approvals | config API | secret material |
| `market-data` | Market Data | normalized quotes/bars and quality | ingest, snapshot, stream | order/fill truth |
| `instrument-catalog` | Instrument Catalog | canonical instruments, broker mappings/capabilities | catalog API | assuming unsupported features |
| `intelligence` | Intelligence | features, regime, liquidity, opportunity observations | feature API/events | trade authorization |
| `strategy-registry` | Strategy Registry | immutable artifacts/config versions | registry API | broker credentials |
| `strategy-fleet` | Strategy Runtime/Fleet | worker lifecycle, health, emitted intents | constrained worker protocol | broker submission |
| `intent-gateway` | Intent Gateway | canonical TradeIntent validation | typed command/API | capital reservation |
| `risk-authority` | Risk Authority | policies, decisions, atomic reservations, Airbase restrictions | evaluate/reserve/release | broker account lifecycle |
| `oms` | Order Management System | logical order aggregate, idempotency, order transitions | public order query; internal command | inventing fills or direct broker I/O |
| `ems` | Execution Management System | immutable execution attempts, dispatch and confirmation orchestration | internal execution command | strategy decisions or independent risk authorization |
| `broker-adapter` | Broker Adapter | broker protocol, auth/session, raw responses and vendor streams | adapter-private BrokerPort | risk/strategy decisions; account lifecycle |
| `reconciliation` | Reconciliation | broker comparisons and discrepancy cases | reconcile API/job | rewriting raw broker facts |
| `position-projection` | Position Projection | broker-confirmed position view | query/events | financial ledger |
| `portfolio-accounting` | Portfolio Accounting | postings, balances, P&L | accounting API | treating estimates as facts |
| `black-box` | Black Box | immutable correlated evidence | evidence query/export | execution/risk/accounting mutation |
| `notification` | Notification | inbox, delivery, preferences | notification API/stream | order authorization |
| `analytics` | Analytics | read models and aggregates | analytics API | authoritative writes |
| `api-bff` | API Gateway / BFF | public client API, session composition and authorized read models | public HTTPS REST and WebSocket gateway | direct broker mutation or domain policy authority |
| `event-platform` | Event Platform | durable event transport, schema validation, outbox/inbox infrastructure | registered domain events | domain decisions or broker commands |
| `research-simulation` | Research & Simulation | immutable experiments, backtests, replay and simulator runs | research APIs and deterministic runner | LIVE credentials or live OMS dispatch |
| `ai-gateway` | AI Gateway | model registry, tool grants, inference and evaluation | scoped AI tool/inference contracts | risk authorization or broker execution |
| `observability` | Observability | metrics, traces, redacted logs, SLOs and alerting | telemetry APIs | secrets or financial source-of-truth writes |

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


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Registers the full canonical position event family under Position Projection Service. |
