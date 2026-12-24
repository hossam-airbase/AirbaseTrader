# Component Specifications and Responsibility Matrix

**Document ID:** AIR-ARCH-COMP-001  
**Version:** 1.1.0-detailed-design  
**Status:** Proposed for architecture review

## Design rules
1. Every business capability has one authoritative write owner.
2. Cross-context collaboration uses versioned contracts; no service reads another context's database.
3. Domain logic is independent of HTTP, broker SDKs, transport and UI.
4. Strategy and AI workers have no broker credentials or direct execution ports.
5. Only Risk Authority issues exposure-increasing authorization. OMS/EMS own canonical order progression.
6. Broker facts and internal projections remain distinguishable.
7. Begin as a modular core with isolated workers. Extract services only for measurable scaling, resilience or team-boundary reasons.

## Responsibility matrix

| Context | Authority and data ownership | Publishes / consumes | Forbidden responsibility |
|---|---|---|---|
| Identity & Access | principals, service identities, grants, RBAC/ABAC | IdentityChanged; consumes approval events | broker secrets |
| Account Boundary | account references, environment mapping, verification | AccountDiscovered, AccountHealthChanged; consumes broker snapshots | disable/delete/deactivate broker account |
| Configuration & Policy | immutable config versions and approvals | ConfigActivated; consumes approvals | silent active-policy mutation |
| Market Data | raw/normalized quotes, bars, quality and timestamps | QuoteUpdated, BarClosed, DataQualityChanged | position or fill truth |
| Instrument Catalog | canonical instrument mapping and capability evidence | InstrumentCapabilityChanged | assume all products/features supported |
| Intelligence | features, regime, volatility, liquidity, correlation, opportunity ranking | FeatureSetComputed, RegimeChanged; consumes market data | authorize orders |
| Strategy Registry | immutable versions, artifact/config digests, approval | StrategyVersionApproved | broker credentials |
| Strategy Runtime/Fleet | isolated workers, lifecycle and emitted intents | TradeIntentProposed, StrategyStateChanged | broker order submission |
| Intent Gateway | normalized and validated trade intents | TradeIntentAccepted/Rejected | capital reservation |
| Risk Authority | deterministic decisions, limits and atomic reservations | RiskAuthorized/Denied, ReservationReleased | AI-dependent safety |
| OMS | order intent, idempotency and state machine | OrderStateChanged | infer fill from acknowledgement |
| EMS | dispatch attempts and normalized execution reports | BrokerCommandSubmitted, ExecutionReportReceived | blind retry of unknown submit |
| Broker Adapter | protocol, auth, throttling, broker mappings and raw evidence | connectivity and broker reports | strategy/risk decisions |
| Reconciliation | broker/internal comparison and discrepancy workflow | ReconciliationCompleted/Exception | silent history rewrite |
| Position Management | broker-confirmed position projection | PositionChanged | infer broker facts from UI |
| ITME | thesis/position evaluation and bounded proposals | ManagementProposalCreated/Expired | bypass Risk/OMS |
| Black Box | append-only evidence, hash checkpoints, reconstruction | AuditCheckpointCreated | mutate prior evidence |
| Analytics | read models, attribution and aggregates | AnalyticsUpdated | financial source of truth |
| Research/Simulation | experiments, replay, backtests, walk-forward | ExperimentCompleted | live credentials or live OMS |
| AI Gateway | model registry, scoped context/tools, evaluation | AIRecommendationCreated, ModelDriftDetected | direct broker command/risk override |
| Notification | dedupe, routing, audio/visual delivery, escalation | NotificationDeliveryChanged | label submission as execution |
| API/BFF | client-facing composition and request validation | access telemetry | domain authority |
| Observability | metrics, traces, redacted logs, SLO and incidents | AlertRaised | secrets in telemetry |

## Critical dependency graph
- Strategy Runtime -> Intent Gateway -> Risk Authority -> OMS -> EMS -> Broker Adapter.
- ITME -> Management Proposal -> policy/risk evaluation -> OMS/EMS.
- AI Gateway -> approved read models and recommendation APIs only.
- UI -> API/BFF -> application interfaces. UI never connects directly to databases, event transport or broker APIs.
- Analytics and Research consume immutable evidence and versioned snapshots.

## Required interface per component
Commands include actor, environment, correlation ID and idempotency semantics. Queries include freshness and provenance. Events include schema version and aggregate sequence. Every component exposes health/readiness, metrics, traces, redacted logs, failure semantics and recovery procedure.

## Deployment decision
Initial deployment is a modular backend with explicit module boundaries, a separate broker adapter process, isolated strategy workers and independently managed market-data ingestion where stream lifecycle requires it. PostgreSQL transaction boundaries remain within the core; asynchronous edges use outbox/inbox. Do not create one microservice per noun.

## Component acceptance
Implementation readiness requires an owner, command/query/event contract, data ownership, permissions, failure behavior, telemetry, migration plan, unit/contract/integration tests and runbook entry.
