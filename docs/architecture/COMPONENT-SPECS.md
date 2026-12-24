# Component Specifications and Responsibility Matrix

**Document ID:** AIR-ARCH-COMP-001  
**Version:** 1.2.0-proposed  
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
| Identity & Access | principals, service identities, grants, RBAC/ABAC | `identity.principal.changed`; consumes approval events | broker secrets |
| Account Boundary | account references, environment mapping, verification | `account.reference.discovered`, `account.health.changed`; consumes broker snapshots | disable/delete/deactivate broker account |
| Configuration & Policy | immutable config versions and approvals | `configuration.version.activated`; consumes approvals | silent active-policy mutation |
| Market Data | raw/normalized quotes, bars, quality and timestamps | `market.quote.received`, `market.bar.closed`, `market.data.quality.changed` | position or fill truth |
| Instrument Catalog | canonical instrument mapping and capability evidence | `instrument.capability.changed` | assume all products/features supported |
| Intelligence | features, regime, volatility, liquidity, correlation, opportunity ranking | `feature.set.computed`, `market.regime.changed`; consumes market data | authorize orders |
| Strategy Registry | immutable versions, artifact/config digests, approval | `strategy.version.approved` | broker credentials |
| Strategy Runtime/Fleet | isolated workers, lifecycle and emitted intents | `trade.intent.proposed`, `strategy.lifecycle.changed` | broker order submission |
| Intent Gateway | normalized and validated trade intents | `trade.intent.accepted`, `trade.intent.rejected` | capital reservation |
| Risk Authority | deterministic decisions, limits and atomic reservations | `risk.authorization.approved`, `risk.authorization.denied`, `risk.reservation.released` | AI-dependent safety |
| OMS | order intent, idempotency and order state machine | `order.state.changed` | infer fill from acknowledgement |
| EMS | dispatch attempts and normalized execution reports | `execution.attempt.state.changed`; consumes broker facts | blind retry of unknown submit |
| Broker Adapter | protocol, auth, throttling, broker mappings and raw evidence | `broker.order.acknowledged`, `broker.order.rejected`, `broker.execution.confirmed`, `broker.order.cancelled` | strategy/risk decisions |
| Reconciliation | broker/internal comparison and discrepancy workflow | `broker.reconciliation.completed`, `broker.reconciliation.exception` | silent history rewrite |
| Position Management | broker-confirmed position projection | `position.reconciled` | infer broker facts from UI |
| ITME | thesis/position evaluation and bounded proposals | `management.proposal.created`, `management.proposal.expired` | bypass Risk/OMS |
| Black Box | append-only evidence, hash checkpoints, reconstruction | `audit.checkpoint.created` | mutate prior evidence |
| Analytics | read models, attribution and aggregates | `analytics.updated` | financial source of truth |
| Research/Simulation | experiments, replay, backtests, walk-forward | `experiment.completed` | live credentials or live OMS |
| AI Gateway | model registry, scoped context/tools, evaluation | `ai.recommendation.created`, `model.drift.detected` | direct broker command/risk override |
| Notification | dedupe, routing, audio/visual delivery, escalation | `notification.delivery.changed` | label submission as execution |
| API/BFF | client-facing composition and request validation | access telemetry | domain authority |
| Observability | metrics, traces, redacted logs, SLO and incidents | `alert.raised` | secrets in telemetry |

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


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Aligns Position Projection event ownership with AIR-EVT-POS-001..008 and canonical position state authority. |
