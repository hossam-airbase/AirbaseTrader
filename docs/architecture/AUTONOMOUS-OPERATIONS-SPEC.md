# Autonomous Trading Operations Architecture

**Document ID:** AIRBASE-ARCH-OPS-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed; architecture-owner review required  
**Owner:** Autonomous Operations / System Architecture  
**Last reviewed:** 2026-12-24  
**Authority:** Master Engineering Mandate; seven-domain architecture  
**Scope:** Command authority, intelligence, fleet, missions, execution, defense, infrastructure and learning.

## 1. Purpose and system boundary

Airbase Trader Pro is an autonomous trading operations platform, not a strategy or broker terminal. It coordinates a fleet of independently versioned strategy workers through a central command plane. Strategies detect opportunities and submit typed intents; the platform validates mission eligibility, reserves risk, dispatches orders through OMS/EMS, manages positions, reconciles broker truth and evaluates outcomes.

The airbase metaphor is a domain vocabulary and operator experience. It must not create ambiguous software authority. Every metaphorical role maps to an explicit bounded context, service identity, API, persisted aggregate and policy.

## 2. Global invariants

1. Central deterministic Risk Authority is the final authority for exposure-increasing actions.
2. Strategy workers and AI agents never hold broker credentials or call broker APIs directly.
3. No order is dispatched without an unexpired authorization bound to exact account, environment, instrument, side, quantity, order parameters, strategy/mission and policy version.
4. Unknown submission outcome is reconciled before retry. No blind retry.
5. Broker-confirmed fills, transactions, balances and positions are facts; internal projections are rebuildable interpretations.
6. New exposure fails closed when required market, account, broker, policy or risk data is stale, missing or inconsistent.
7. Position reductions are still bounded by explicit policy, broker capability and reconciliation.
8. DEMO and LIVE are isolated by credentials, network policy, state, labels, deployment and approval.
9. Airbase must never disable, delete, deactivate or close the operator's Capital.com DEMO or LIVE account. Trading permissions and new-exposure controls are separate from broker account existence.
10. All material commands, decisions, state transitions and corrections are auditable.
11. AI output is untrusted input, even when schema-valid.
12. A strategy or model cannot promote itself or change its own permissions.

## 3. Seven-domain operational architecture

| Domain | Commanding responsibility | Required services / aggregates | Key outputs |
|---|---|---|---|
| I Command & Control | Set policy, authorize missions, coordinate fleet and capital budgets | CommandCenter, MissionControl, FleetOrchestrator, CapitalAllocator, PolicyEngine, IAM, ConfigRegistry; Mission, Allocation, Approval | Mission orders, deployment decisions, policy grants |
| II Intelligence & Surveillance | Produce timestamped market context and opportunity candidates | MarketData, Intelligence, Regime, Volatility, Liquidity, Correlation, Event/Sentiment, Feature, Opportunity services; MarketSnapshot, FeatureSet, Opportunity | Validated observations and candidate opportunities |
| III Fleet & Strategy Operations | Operate isolated, versioned strategy workers | StrategyRegistry, Runtime, AgentSupervisor, Lifecycle, Deployment, IntentGateway; StrategyVersion, Deployment, AgentRun, TradeIntent | Typed trade intents and health events |
| IV Execution & Engagement | Translate authorized intent into broker operations and confirmed position state | OMS, EMS, BrokerAdapter, OrderTracker, PositionProjector, Reconciler; Order, Execution, Fill, Position | Broker commands, normalized execution events, reconciled positions |
| V Defense & Risk | Decide whether exposure is permitted and how it is bounded | RiskAuthority, Sizer, PortfolioRisk, Drawdown, Exposure, ProfitProtection, EmergencyControl; RiskDecision, Reservation, LimitBreach | Allow/deny decisions, atomic reservations, scoped restrictions |
| VI Base Operations & Infrastructure | Keep platform secure, observable, recoverable and correctly configured | RuntimePlatform, EventTransport, IAM, SecretVault, Telemetry, Backup/DR; ServiceHealth, ConfigRevision, Incident | Health, security and recovery evidence |
| VII Mission Analysis & Learning | Measure outcomes and govern changes | Analytics, Attribution, Backtest, Simulator, WalkForward, ModelEvaluation, StrategyGovernance; Experiment, Evaluation, PromotionRecord | Evidence-backed promotion, rollback or retirement recommendations |

### 3.1 Authority flow

```mermaid
flowchart TD
  Operator[Operator / Policy Owner] --> C2[Domain I: Command & Control]
  Intel[Domain II: Intelligence] --> Fleet[Domain III: Strategy Fleet]
  C2 --> Fleet
  Fleet --> Intent[Trade Intent Gateway]
  Intent --> Risk[Domain V: Risk Authority]
  Risk -->|deny| Audit[Audit / Mission Analysis]
  Risk -->|authorize + reserve| OMS[Domain IV: OMS]
  OMS --> EMS[EMS / Broker Adapter]
  EMS --> Broker[Capital.com]
  Broker --> Recon[Broker Reconciliation]
  Recon --> Positions[Position Projection]
  Positions --> ITME[Position Management / ITME]
  ITME --> Risk
  ITME --> OMS
  Fleet --> Obs[Domain VI: Observability]
  OMS --> Obs
  Risk --> Obs
  Positions --> Analytics[Domain VII: Mission Analysis]
  Analytics --> Governance[Strategy / Model Governance]
  Governance --> C2
```

### 3.2 Authority boundaries

- **Command & Control** decides which strategy versions may run and the maximum mission budget. It cannot fabricate broker state or override a risk denial.
- **Intelligence** produces observations and candidates. It cannot allocate capital or submit orders.
- **Fleet** creates intents. It cannot decide portfolio-level permission.
- **Execution** performs only authorized broker operations. It cannot originate strategy intent or relax risk.
- **Risk** authorizes exposure and defines safe restrictions. It cannot claim an order filled without broker evidence.
- **Infrastructure** enforces identity, availability and delivery. It cannot make trading decisions.
- **Mission Analysis** evaluates evidence and recommends lifecycle changes. It cannot silently deploy a strategy or change LIVE permission.

## 4. Mission lifecycle

Mission states: `DRAFT → VALIDATING → APPROVED → SCHEDULED → ACTIVE → DEGRADED | SUSPENDED → COMPLETING → COMPLETED | ABORTED`. Invalid transitions are rejected. A mission includes mission_id, owner, strategy_version_digest, environment, account_ref, instrument universe, time window, risk budget, allowed actions, max concurrent positions, required data capabilities, required protection policy, deployment digest, approval evidence and expiry.

Approval checks:
- strategy artifact is signed/immutable and has passed evaluation;
- environment and account reference agree;
- strategy permissions are least-privilege;
- market/instrument/broker capabilities are verified;
- risk budget is available and does not exceed parent allocation;
- required monitoring and rollback are active;
- DEMO/LIVE gate is satisfied independently.

A mission's termination stops new intent generation and dispatch. It does not imply broker-account deactivation and does not automatically abandon open positions. Existing orders and positions transition to an explicit management/reconciliation plan.

## 5. Fleet runtime contract

Each strategy worker is isolated by process/container boundary, resource limits, identity and scoped input/output channels. It receives normalized market events and bounded portfolio context. It emits TradeIntent candidates and health/diagnostic events. It cannot write authoritative account, position, risk or order records.

Strategy deployment identity includes source commit, build digest, dependency lock digest, configuration digest, SDK/API version, strategy owner, evaluation record and permission manifest. Runtime health includes heartbeat, lag, event sequence, CPU/memory, exception count, intent rate, rejected intent rate and last successful data timestamp.

Lifecycle: `REGISTERED → BUILT → EVALUATED → APPROVED → DEPLOYED → RUNNING ↔ PAUSED`; `RUNNING → QUARANTINED → PAUSED | RETIRED`; `PAUSED → RUNNING` requires an audited resume command, fresh health/data checks, current mission approval and valid risk scope. `RETIRED` is terminal. Quarantine prevents new intents until an explicit recovery decision; it does not terminate central position management. Quarantine prevents new intents; the mission controller and risk authority separately determine treatment of already-open positions.

## 6. Trade Intent Gateway

A TradeIntent is a proposal, not an order. Required fields:
- intent_id, strategy_id/version, mission_id, environment, account_ref;
- instrument_id, side, requested_quantity or sizing instruction, order preference;
- thesis_id, rationale codes, evidence references, created_at, expires_at;
- correlation_id, causation_id, idempotency_key and schema_version.

Gateway validation rejects unknown strategy versions, expired intents, scope mismatch, duplicate idempotency keys, unsupported instruments, invalid decimal precision, malformed values, stale evidence and prohibited order preferences. All intents are retained, including rejections, with reason codes.

## 7. Capital allocation hierarchy

Capital authority is hierarchical: operator-approved account budget → portfolio allocation → strategy/mission reservation → order reservation. Each child allocation is bounded by its parent. Allocation changes are versioned, approved and effective-dated. No strategy may transfer risk budget to another strategy. Reallocation is a new allocation decision and must account for pending orders, open positions, correlated exposures, costs and stressed losses.

Concurrent reservations must use a serializable transaction or equivalent concurrency-safe database primitive. A cache or distributed lock alone is not authoritative. Reservations are released only after broker absence/terminal state is proven or a compensating risk event is recorded.

## 8. Command and event interfaces

Commands are imperative and authenticated: `CreateMission`, `ApproveMission`, `PauseMission`, `QuarantineStrategy`, `SubmitTradeIntent`, `AuthorizeExposure`, `CancelOrder`, `RequestReconciliation`, `ProposePositionManagement`. Every command carries actor/service identity, environment, scope, idempotency key, expected aggregate version, correlation ID and expiry where appropriate.

Events are immutable facts: `MissionApproved`, `MissionActivated`, `StrategyHeartbeatMissed`, `TradeIntentAccepted`, `RiskDenied`, `RiskReserved`, `OrderSubmissionUnknown`, `BrokerOrderAcknowledged`, `FillConfirmed`, `PositionReconciled`, `ManagementProposalCreated`, `TradingScopeRestricted`. Event consumers must be idempotent and tolerate duplicate/out-of-order delivery.

## 9. Failure behavior

| Failure | Required behavior |
|---|---|
| Market data stale/gapped | Stop new exposure in affected scope; retain last-known values with stale marker; recover via snapshot and gap check |
| Strategy crash or runaway intent rate | Quarantine worker; reject its intents; preserve open-position management |
| Risk service unavailable | Fail closed for new exposure; do not bypass via strategy or AI |
| Broker timeout after submit | Mark unknown; reconcile before retry |
| Event bus unavailable | Durable outbox; do not report event committed before persistence; critical commands fail closed if authority cannot be proven |
| Reconciliation discrepancy | Freeze new exposure for affected scope; retain broker/internal snapshots and classify discrepancy |
| AI/model unavailable | Disable AI-dependent proposals; deterministic risk, OMS and reconciliation continue |
| Operator command channel lost | Maintain configured safety policy; no automatic LIVE permission increase |
| Storage/audit unavailable | Block exposure-increasing actions if required audit durability cannot be guaranteed |

## 10. Operational acceptance criteria

- [ ] Every domain has an owner, API/event contract and persistence boundary.
- [ ] No strategy or AI identity can call broker endpoints or read secrets.
- [ ] Mission approval validates artifact, account, environment, permissions and risk budget.
- [ ] Concurrent strategies cannot over-reserve portfolio risk.
- [ ] Strategy quarantine stops new intents without disabling position visibility or broker account.
- [ ] Mission termination has an explicit open-order/open-position disposition.
- [ ] Every command and event is traceable end-to-end.
- [ ] Stale data, uncertain broker state and risk-service outage fail closed for new exposure.
- [ ] Reconciliation and risk services continue when AI is unavailable.
- [ ] Account existence is never changed by emergency controls.
- [ ] Fault-injection tests demonstrate the failure matrix above.

## 11. Related specifications

See [Master Engineering Mandate](../MASTER-ENGINEERING-MANDATE.md), [Component Specs](COMPONENT-SPECS.md), [Domain Model](DOMAIN-MODEL.md), [API Contracts](../interfaces/API-CONTRACTS.md), [Event Contracts](../interfaces/EVENT-CONTRACTS.md), [Risk and ITME](../trading/RISK-ITME.md), [Execution](../trading/EXECUTION.md), [AI Governance](../ai/AI-GOVERNANCE.md) and [Real-Capital Gates](../operations/RELEASE-AND-REAL-CAPITAL-GATES.md).
