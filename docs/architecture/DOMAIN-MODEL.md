# Domain and Service Responsibility Matrix

**Document ID:** AIRBASE-ARCH-DOMAIN-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed domain ownership map; canonical entity and event contracts govern implementation  
**Owner:** Domain Architecture / Engineering Governance  
**Last reviewed:** 2026-12-24

| Domain | Components | Owns canonical state | Publishes / consumes |
|---|---|---|---|
| Command & Control | Command Center, Mission Control, Fleet Orchestrator, Capital Allocation, Policy, IAM, Config | Missions, modes, permissions, deployment | MissionAuthorized, ModeChanged, StrategyLifecycleChanged |
| Intelligence & Surveillance | Market Data, Instrument Master, Features, Regime, Volatility, Liquidity, Correlation, Opportunity | Normalized market facts and feature versions | MarketEvent, BarClosed, FeatureSetComputed |
| Fleet & Strategy | Registry, Artifact Store, Runtime Supervisor, Intent Gateway | Strategy versions, runtime health, intent provenance | StrategyPaused, TradeIntentCreated |
| Execution & Engagement | OMS, EMS, Broker Adapter, Position Projection, Reconciliation | Canonical OMS Order and EMS ExecutionAttempt lifecycle | `order.state.changed`, `execution.attempt.state.changed`, `broker.order.acknowledged`, `broker.execution.confirmed` |
| Defense & Risk | Policy, Sizing, Reservation Ledger, Portfolio Guard, Emergency Controller | Risk policies, decisions, reservations and circuit state | RiskApproved, RiskRejected, CapacityReserved |
| Base Operations | Deployment, Event Transport, Observability, Secrets, Backup/DR | Operational configuration and health | ServiceHealthChanged, IncidentRaised |
| Mission Analysis & Learning | Black Box, Analytics, Backtest, Simulation, Model Evaluation | Audit evidence and research results | TradeLifecycleCompleted, EvaluationPublished |

## Authority boundaries
- Risk Authority alone owns exposure-increasing authorization and atomic reservations.
- OMS owns canonical order intent and internal lifecycle; broker adapter owns protocol translation and raw broker observations.
- Broker is authoritative for actual account/order/fill facts; internal projections must reconcile to it.
- ITME proposes management actions; it does not call broker APIs directly.
- Black Box stores evidence, not trading authority.
- AI recommends within bounded tools; it cannot mutate risk policy, retrieve secrets or submit orders.

## Core aggregates
TradingAccountRef; StrategyDefinition/Version; Mission; RiskReservation; TradeIntent; OrderIntent; BrokerOrder; Execution; PositionProjection; ManagementProposal; AuditRecord.

Each aggregate needs identity, version, invariant, owner and lifecycle. Money/quantity use decimal precision. Transitions are validated and audited.

## Context map
Market Intelligence supplies features to Fleet and ITME. Fleet emits intents through gateway. Risk authorizes and reserves. OMS persists and dispatches through EMS. Broker-confirmed fills update positions and Black Box. ITME proposals route through risk/OMS. Analytics and AI consume permission-filtered evidence.
