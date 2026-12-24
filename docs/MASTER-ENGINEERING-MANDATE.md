# Master Engineering Mandate and Actionable System Specification

**Document ID:** AIRBASE-MASTER-ENG-001  
**Version:** 1.3.0-proposed  
**Status:** Proposed; requires architecture-owner review  
**Owner:** Principal Architecture / Trading Systems Engineering  
**Last reviewed:** 2026-12-24  
**Authority:** Product mission and approved seven-domain architecture  
**Applies to:** Requirements, architecture, implementation, tests, operations, AI-assisted engineering and user documentation

## 1. Purpose and precedence

This document converts the Airbase Trader Pro product mandate into an engineering control document. It is not evidence that any capability is implemented. Status must be reported as **Specified**, **Implemented**, **Tested**, **Integrated**, **Operational**, or **Production-approved**; these states are not interchangeable.

Precedence: approved seven-domain architecture and accepted ADRs govern structure; this document governs product-level behavior and acceptance intent; component specifications and versioned contracts define implementation detail. Conflicts require an ADR/change-impact review, not silent interpretation.

The platform is an operational trading organization: command authority coordinates intelligence, strategy missions, execution, defense, infrastructure and mission analysis. Strategies and agents are bounded workers, never independent capital authorities.

## 2. Mission, non-goals and engineering principles

### 2.1 Mission
Continuously observe eligible markets; evaluate opportunities; select and authorize strategies; execute through verified broker capabilities; actively manage each open position; preserve capital and accumulated gains; reconcile broker truth; and learn through controlled, evidence-based evaluation.

### 2.2 Non-goals and claims boundary
- No guaranteed profit, loss elimination or guaranteed execution quality.
- No exchange/HFT performance claims without measured infrastructure and venue evidence.
- No assumed Capital.com instrument, order type, streaming field, stop behavior, API quota or account eligibility.
- No unrestricted AI execution, strategy-held broker credentials or direct agent access to broker APIs.
- No production/live-autonomous status before all release gates and approvals pass.
- No wholesale copying of third-party engines, strategies or code.

### 2.3 Invariants
1. Deterministic central risk is the final authority for every exposure-increasing action.
2. Portfolio risk capacity is reserved atomically across concurrent strategies.
3. Broker acknowledgement is not execution; only broker-confirmed fills change confirmed filled quantity.
4. Unknown order outcomes are reconciled before any retry; never blindly resubmit.
5. Broker account existence is outside Airbase's trading-control lifecycle. Airbase shall never disable, delete, close or deactivate the operator's Capital.com demo or live account. Airbase may suspend its own trading permission, strategy dispatch or new exposure. Emergency behavior must preserve account existence, retain visibility, and manage positions only through authorized broker operations.
6. Demo and live environments have isolated credentials, endpoints, state, permissions, labels and release gates.
7. AI recommendations, strategy outputs and market observations are distinct from human approvals and broker facts.
8. Critical audit evidence is append-only at application level, tamper-evident, durable and recoverable.
9. If required market/account/risk state is stale or unavailable, fail closed for new exposure.
10. A missing broker position report is not proof of a flat position; only authoritative broker evidence can establish flatness.

## 3. Domain ownership and service responsibility

| Domain | Primary components | Owns | Must not own |
|---|---|---|---|
| I Command & Control | Command Center, Mission Control, Fleet Orchestrator, Capital Allocation, Policy/IAM, Config | Mission lifecycle, mode policy, operator authorization, allocation policy, configuration provenance | Broker execution truth or risk override |
| II Intelligence & Surveillance | Market Data, Market Intelligence, Regime, Volatility, Liquidity, Correlation, Sentiment/Event, Opportunity, Features | Market observations, normalized data, features, quality, candidate opportunities | Capital reservation or order submission |
| III Fleet & Strategy Operations | Registry, Runtime, Agent workers, Lifecycle, Deployment, Trade Intent Gateway | Versioned strategy artifacts, sandboxing, resource/permission scopes, intent generation | Broker credentials, direct execution or portfolio-wide risk authority |
| IV Execution & Engagement | Broker ports/adapters, OMS, EMS, optional SOR, Position Manager, Reconciler | Canonical orders, dispatch, broker events, fills, confirmed position projection, reconciliation | Strategy selection or policy override |
| V Defense & Risk | Risk Authority, Sizing, Portfolio Risk, Drawdown, Exposure, Profit Protection, Emergency Controls | Policies, pre-trade decisions, atomic reservations, limits, emergency restrictions | AI discretion or hidden order submission |
| VI Base Operations & Infrastructure | Runtime orchestration, event transport, IAM, secrets, telemetry, backup/DR | Runtime health, identity, delivery, recovery, security controls | Trading decisions |
| VII Mission Analysis & Learning | Black Box, Analytics, Attribution, Backtest, Simulation, Walk-forward, AI evaluation, Strategy governance | Immutable evidence, performance analysis, validation and promotion evidence | Direct live deployment without release governance |

Cross-domain interaction occurs through versioned APIs/events. Synchronous request/response is reserved for decisions that require immediate authoritative answers (e.g. risk authorization); asynchronous events distribute state changes and analytics. Define ownership of every persisted entity and event producer.

## 4. Trading lifecycle and state contracts

### 4.1 Canonical lifecycle
`OBSERVED → CANDIDATE → INTENT_CREATED → RISK_PENDING → AUTHORIZED | REJECTED → RESERVED → SUBMITTED → ACKNOWLEDGED → PARTIALLY_FILLED → FILLED`

Terminal and exception states include `CANCEL_PENDING`, `CANCELLED`, `REJECTED_BY_BROKER`, `EXPIRED`, `UNKNOWN_SUBMIT_OUTCOME`, `RECONCILIATION_REQUIRED`, `CLOSED`, and `CORRECTED`. The state machine must distinguish order state from position state; partial fills create/update exposure while the remaining order may still be working.

Every transition records prior state, new state, cause, actor, event ID, aggregate version, timestamp domain, correlation/causation IDs and evidence reference. Illegal transitions are rejected and observable.

### 4.2 Order and execution semantics
- OMS owns canonical intent, client idempotency key and order state.
- Risk Authority issues a scoped, expiring authorization and atomic reservation.
- EMS dispatches only an unexpired authorized command.
- Broker adapter maps canonical semantics to verified broker-specific requests.
- Broker events are normalized and idempotently applied.
- Submission timeout or transport loss produces UNKNOWN, not rejection. Reconcile by broker order identifiers, working orders, transactions, fills and positions before retry or reservation release.
- Cancel/replace races, duplicate events, out-of-order fills and partial fills must be modeled explicitly.
- External/manual broker activity is ingested and reconciled; it must not be silently attributed to an Airbase strategy.

### 4.3 Position state
Maintain separate fields for broker-confirmed quantity, pending order quantity, internal desired quantity, average entry, realized P&L, unrealized P&L estimate, costs, protection orders, last broker snapshot and freshness. Never collapse broker facts and local projections into one unqualified value. Canonical position identity, NETTING/HEDGING/UNKNOWN account modes, lifecycle/protection states and transition rules are owned by [AIR-TRD-POSITION-STATE-001](trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md); this master mandate must not define alternate position state names. Capital.com partial-close behavior is not documented and cannot be assumed.

## 5. Intelligent Trade Management Engine (ITME)

ITME is a position-management decision service, not an execution service. It evaluates positions continuously or on relevant market/portfolio events and emits an expiring, evidence-backed `ManagementProposal`.

### 5.1 Inputs
- Broker-confirmed position and working-order state.
- Market data with source, sequence, event/receive time and quality/freshness.
- Entry thesis, invalidation conditions and original intent.
- Strategy artifact/config version and signal history.
- Regime, volatility, liquidity, momentum, structure and event features.
- Current and stressed portfolio exposure, correlation and drawdown.
- Execution conditions: spread, slippage, fees, financing, market session and broker restrictions.
- Protection state: broker-confirmed stops vs internal protective logic.

### 5.2 Output contract
Required fields: proposal_id, position_id, action, quantity or fraction, reason_codes, evidence_refs, feature_snapshot_id, strategy_version, model/policy version, uncertainty/confidence semantics, created_at, expires_at, required_authorization_class and idempotency key. Confidence is not a calibrated probability unless empirically calibrated and documented.

Allowed actions: `HOLD`, `TIGHTEN_PROTECTION`, `REDUCE`, `PARTIAL_CLOSE`, `FULL_CLOSE`, `SUSPEND_ENTRIES`, `REQUEST_REASSESSMENT`. Reallocation is a new trade intent after risk capacity is recalculated; it is not an ITME execution shortcut.

### 5.3 Decision hierarchy
1. Hard controls: account/environment mismatch, stale data, margin emergency, broker uncertainty, policy breach, missing required protection.
2. Thesis validity and invalidation.
3. Market structure/regime/momentum/volatility/liquidity.
4. Position economics: remaining reward/risk net of spread, fees, financing and slippage.
5. Portfolio exposure, correlation, drawdown and competing authorized missions.
6. Select hold/protect/reduce/partial/full close/suspend.

Weighted scores may rank soft evidence only. They must never override hard safety rules. Calibrate thresholds out-of-sample; include transaction costs and realistic execution assumptions. Reject look-ahead bias and survivorship bias.

### 5.4 Protection and sizing calculations
For a linear instrument, approximate risk per unit as:
`risk_unit = abs(entry_price - stop_price) * contract_value_per_price_unit + estimated_costs_per_unit`
`raw_qty = risk_budget / risk_unit`
`valid_qty = floor_to_broker_step(raw_qty)`
Then validate minimum/maximum size, currency conversion, margin, leverage, concentration, correlated exposure, session and broker-specific valuation. For nonlinear products, use verified broker valuation/payoff calculations, not this approximation.

Illustrative long trailing candidate: `candidate_stop = max(previous_stop, high_watermark - k * ATR)`; short logic is mirrored. This is only a candidate: validate tick size, minimum/freeze distance, spread, market state, amendment quota, broker support and risk policy. Do not widen protection unless a separately approved policy explicitly permits it. An internal stop is not equivalent to a broker-hosted stop.

Partial close requires valid size increment and a fresh residual-risk calculation. Any increase in exposure requires fresh central authorization and atomic reservation. Risk-reducing commands may follow a pre-approved reduction policy but must still be bounded, audited and reconciled.

## 6. Capital.com adapter boundary

Capital.com is the first broker adapter behind a broker-neutral port. Candidate capabilities include authentication/session, account and margin snapshots, instrument discovery, historical/streaming market data, order create/modify/cancel, stop/limit protection, positions, transactions, health, quotas and reconciliation.

**VERIFY_AGAINST_BROKER_SPEC:** endpoint paths, authentication/session expiry, REST/WebSocket behavior, order types, amendment/cancel semantics, stop guarantees, instrument taxonomy, contract multipliers, precision, min/max sizes, market hours, regional/account eligibility, rate limits and error codes. Record evidence URL, retrieval date, API version, demo test result and per-account capability. Unsupported or unknown capabilities must fail closed.

The adapter must normalize broker errors into retryable, non-retryable, rate-limited, authentication, validation, market-closed, insufficient-margin, ambiguous-outcome and unknown categories. Reconnection requires session recovery, stream resubscription, gap detection, snapshot refresh and reconciliation. Do not assume replayed stream messages are complete.

The adapter must not expose account lifecycle operations that disable/delete/close/deactivate accounts. Credential vault permissions must be scoped to the minimum supported API operations. Demo/live account selectors require explicit operator confirmation and environment-visible labeling.

## 7. Data, persistence and event architecture

### 7.1 Logical data ownership
- Identity/policy: User, ServiceIdentity, Role, Grant, PolicyVersion, Approval.
- Broker: BrokerConnection, TradingAccountRef, CapabilityEvidence, InstrumentMapping, AccountSnapshot.
- Market: MarketEvent, Quote, Bar, TradeTick, DataQuality, DatasetManifest, FeatureSnapshot.
- Fleet: Strategy, StrategyVersion, ArtifactDigest, Deployment, AgentRun, Mission, TradeIntent.
- Risk: RiskPolicy, RiskDecision, RiskReservation, ExposureSnapshot, LimitBreach.
- Execution: Order, OrderEvent, Fill, PositionProjection, ProtectionOrder, ReconciliationRun, BrokerTransaction.
- Audit: AuditEvent, EvidenceBlobRef, HashCheckpoint, CorrectionRecord.
- AI: AgentDefinition, ModelVersion, Inference, ToolGrant, Recommendation, EvaluationRun.
- UX: Workspace, Layout, Watchlist, NotificationPreference, NotificationEvent.

Use PostgreSQL for transactional ownership and constraints initially; analytical/time-series workloads may use ClickHouse or an evaluated alternative. Redis may cache hot, rebuildable state but is not the authoritative financial ledger. Market-data raw archives and evidence blobs require immutable/versioned storage with retention and lineage. Final technology choice remains subject to ADR and benchmark.

### 7.2 Event envelope
Every event includes: event_id, event_type, schema_version, aggregate_type/id/version, occurred_at, received_at, recorded_at, monotonic/process sequence where relevant, source, environment, correlation_id, causation_id, trace_id, payload and payload_hash. Use transactional outbox, idempotent consumers, deduplication, schema compatibility checks, bounded retries, dead-letter handling and replay controls. Do not claim exactly-once broker execution.

Corrections are new immutable correction/compensation events referencing the original; never rewrite financial history. Replays must identify data revision, code/artifact digest, configuration, seed, clock policy and external inputs.

## 8. AI and agent governance

AI agents may read scoped, policy-filtered context and submit typed recommendations or research artifacts. They may not receive broker credentials, mutate risk policies, reserve capital, invoke raw broker APIs or bypass operator approval. All tools are deny-by-default and scoped by identity, environment, resource, operation and expiry.

Agent/model registry records owner, version, artifact digest, intended use, evaluation evidence, permissions, status and rollback target. Inference logs record input references (not indiscriminately copied secrets), model version, tool calls, output, uncertainty, latency and policy outcome. Monitor drift, outages, prompt/tool abuse and anomalous recommendations. AI unavailability must not disable deterministic risk or broker reconciliation; it must degrade to non-AI workflows.

## 9. User interface and interaction architecture

### 9.1 Screen inventory
1. Command Center — account/environment, health, risk, active missions and incidents.
2. Mission Control — create, authorize, monitor and terminate missions.
3. Market Intelligence — watchlists, regimes, volatility, liquidity and opportunities.
4. Strategy Fleet — registry, versions, deployments, resource and health state.
5. Live Terminal — charts, order ticket, positions and working orders.
6. ITME Console — thesis, proposals, protection and decision evidence.
7. Portfolio & Accounts — balances, margin, exposure and account snapshots.
8. Risk & Defense — limits, reservations, breaches, drawdown and emergency controls.
9. OMS/Orders — canonical order timeline and broker acknowledgements/fills.
10. Positions — broker-confirmed quantity, protection, P&L and management actions.
11. Chart Workstation — multi-timeframe chart, indicators, drawings, overlays and replay.
12. Black Box — immutable event timeline, market context and mission reconstruction.
13. Analytics — equity, drawdown, attribution, costs and execution quality.
14. Research — backtest, simulation, walk-forward and dataset lineage.
15. AI & Agents — agent/model registry, tools, evaluations and recommendations.
16. Notifications — event history, priorities, sound profiles and escalation.
17. Broker Connections — connection health, capabilities and account selection.
18. System Health — services, queues, latency, errors, backup and recovery.
19. Settings — permissions, policies, themes, workspaces and preferences.
20. Help — searchable documentation, onboarding and contextual guidance.

Each screen specification must define purpose, roles, data contracts, refresh/freshness, actions, permission checks, loading/empty/stale/error states, accessibility, telemetry and navigation targets.

### 9.2 Workspace and trading modes
Support resizable panels, drag/drop, saved layouts, multiple workspaces/monitors, watchlists, chart templates, shortcuts and import/export with schema versioning. Presets may include scalping, intraday momentum, discretionary and autonomous monitoring; presets do not imply strategy profitability.

Manual: operator decides; all orders still pass risk. Assisted: platform recommends; operator approves; risk authorizes. Autonomous: explicitly enabled strategy permissions; strategy emits intent; central risk authorizes; OMS/EMS execute. Mode transitions require authenticated operator, explicit account/environment, policy checks, audit record and confirmation. Emergency suspension blocks new Airbase-originated exposure without disabling broker accounts.

One-click actions must still validate current account, quote freshness, size, risk reservation and confirmation policy. No UI affordance can bypass server-side authorization.

### 9.3 Charting contract
Chart data must identify instrument, timeframe, price basis, timezone, source, session, adjustment policy, data revision and quality. Support candles and other supported aggregations, volume/tick-volume with explicit semantics, EMA/RSI/ATR/VWAP where valid, custom indicators, drawings, market structure, regime overlays, strategy signals, orders, fills, stops, positions and replay. CFD volume may represent tick/activity volume rather than centralized traded volume; label the source semantics. Indicator values must share versioned definitions between research and live runtime.

## 10. Notifications and audio semantics

Signal, risk authorization, order submission, broker acknowledgement and confirmed execution are separate event classes and must never share ambiguous audio/visual semantics. Suggested priority classes: P0 emergency/security; P1 critical risk/broker/execution incident; P2 confirmed trade/position transition; P3 strategy/market information; P4 informational.

Every notification carries event ID, category, severity, environment, instrument/account reference, strategy/mission, timestamp, concise explanation, evidence link and deduplication key. Support persistent history, grouping, per-source preferences, volume, quiet hours with P0/P1 exceptions, escalation and direct navigation. Critical alerts cannot be removed from the durable event history by user filtering. Audio playback failure must not suppress visual/persistent alerts.

## 11. Security, resilience and operational controls

Apply least privilege, service identity, encrypted transport/storage, secrets vault, network segmentation, signed artifacts, dependency pinning, SBOM/provenance, audit logging, secure configuration and strategy sandboxing. Separate strategy workers from broker credentials and execution endpoints. Treat market data, broker messages, external documents and AI outputs as untrusted inputs.

Emergency control sequence: (1) block new exposure at central authorization; (2) pause/contain strategy dispatch; (3) preserve account and position visibility; (4) assess broker connectivity and current confirmed exposure; (5) manage or close existing exposure only under explicit approved policy and broker confirmation; (6) reconcile; (7) preserve evidence and notify. Never represent a requested close as completed without broker confirmation. If broker unreachable, expose uncertainty and last-known state.

Define RTO/RPO per service and evidence class. Test backup restore, database failover, event replay, credential rotation, broker reconnect, regional outage and incident communications. Do not claim availability or zero-loss properties without measured evidence.

## 12. Non-functional targets and measurement

Initial targets are **provisional hypotheses**, not guarantees or accepted SLOs:
- Risk authorization p99 ≤20 ms under declared benchmark workload.
- Internal OMS/EMS processing p99 ≤50 ms, excluding broker network/venue.
- Market ingest-to-feature p99 ≤100 ms under declared feed/load.
- UI interaction p95 ≤200 ms for defined client/device and workload.
- Core control-plane availability target 99.9% monthly, subject to deployment design.
- Zero acknowledged critical audit events lost under the declared failure model.
- Eventual reconciliation of every broker-known order/position, with bounded delay SLO defined after broker tests.

Measure monotonic internal durations separately from wall-clock timestamps, broker round-trip, market-to-broker latency and actual execution slippage. Publish hardware, software, dataset, concurrency, warm/cold state, percentile, sample size and error rate with every benchmark. No nanosecond or HFT claim follows merely from timestamp precision.

## 13. Verification and release gates

Required test layers: unit/property, state-machine/model-based, integration, schema/API contract, broker contract, E2E, concurrency, deterministic replay, historical backtest, walk-forward, simulation, demo soak, security, fault injection, performance, accessibility and operational recovery.

Mandatory scenarios: disconnect during submit; delayed/duplicate/out-of-order acknowledgements; partial fills; cancel/replace race; stale/gapped market data; incorrect local position; external broker trade; concurrent strategies competing for capacity; risk-service outage; margin shock; rejected stop amendment; strategy crash; AI outage/tool abuse; emergency control failure; database restore and replay.

Live activation is a separately approved release gate requiring:
- Official broker spec and actual account capability verification.
- Region/account eligibility and required legal/regulatory/operational permits confirmed by responsible parties.
- Separate live credential scope and explicit operator selection.
- Demo soak and realistic spread/slippage/financing/commission analysis.
- Reconciliation, concurrency, fail-closed and unknown-submit tests passed.
- Security, penetration, backup/restore, incident response and rollback evidence.
- Risk owner and operator sign-off; no unresolved critical/high incidents.
- Live mode explicitly enabled by an authorized operator.

## 14. Dependency-driven implementation roadmap

| Milestone | Scope | Depends on | Exit evidence |
|---|---|---|---|
| M0 Architecture baseline | SRS/SAD/C4, domains, ADRs, glossary, traceability, CI | None | Reviewed baseline; unique requirements; valid links/diagrams |
| M1 Core substrate | Typed domain model, identity, config, event envelope/outbox, persistence, audit | M0 | Reproducible builds, migration/rollback, auth and audit tests |
| M2 Demo broker/data | Capital.com demo adapter, account discovery, instrument capabilities, market data, health | M1 + official spec | Capability evidence, stream gap tests, demo soak, account-preservation tests |
| M3 OMS/EMS/reconciliation | Order state, idempotency, fills, position projection, reconciliation | M2 | Timeout/duplicate/partial-fill/cancel-race tests; convergence evidence |
| M4 Risk authority | Policy, sizing, atomic reservation, limits, emergency suspension | M1, M3 contracts | Concurrency proof, fail-closed tests, bypass tests |
| M5 Strategy fleet/research | SDK, registry, sandbox, lifecycle, intents, simulation/backtest | M1, M2, M4 | Isolation, determinism, leakage and walk-forward evidence |
| M6 Intelligence/ITME | Features, regimes, opportunities, thesis, management proposals | M2–M5 | Replayable decisions, expiry, out-of-sample evaluation |
| M7 Workstation/Black Box | UI, charting, workspace, notifications, trade reconstruction | Stable M1–M6 contracts | UI/accessibility/contract tests; distinct event alerts |
| M8 AI governance | Agent/model registry, scoped tools, inference, eval/drift | Audit, IAM, risk, read APIs | Deny-by-default, no credentials, outage/degradation tests |
| M9 Production readiness | Security, DR, load/fault, compliance/broker, operations and live gate | M0–M8 | Signed release evidence and explicit approvals |

Milestones may proceed in parallel only where contracts and safety dependencies are stable. No later capability may bypass its mandatory gate.

## 15. Documentation system and traceability

Every requirement has a stable ID, priority, rationale, owner, domain, component, contract/schema, UI surface, test, operational evidence and status. Maintain one glossary and canonical definitions for IDs, timestamps, money/quantity precision, environments, order/position states, risk and capability semantics.

A change must identify producer/consumer impact, schema migration, UI and permission impact, ADR/diagram impact, tests, runbooks, manual updates and rollback. User manuals describe only deployed and verified behavior; planned features are clearly marked.

Required document families: SRS; SAD/C4/ADRs; domain/component responsibility matrix; data/schema; event/API/WebSocket contracts; broker capability evidence; OMS/EMS; risk/ITME; strategy SDK/fleet; simulation/research; AI governance; frontend information architecture/design system/screens; notification catalog; threat model/security; deployment/observability/DR/runbooks; QA/acceptance; and operator/admin manuals.

## 16. Initial requirement traceability additions

| Requirement ID | Requirement | Owner | Verification |
|---|---|---|---|
| AIR-MSN-001 | Mission lifecycle is auditable and mode-gated | Command & Control | Mission state-machine and authorization tests |
| AIR-DOM-001 | Seven domains have explicit ownership and prohibited responsibilities | Architecture governance | Responsibility and dependency lint/review |
| AIR-ITM-001 | ITME emits evidence-backed, expiring position proposals | ITME | Replay, expiry and explainability tests |
| AIR-ITM-002 | ITME cannot dispatch orders or bypass risk | Risk/OMS boundary | Permission and architecture tests |
| AIR-RSK-001 | Exposure reservations are atomic portfolio-wide | Risk Authority | Concurrent stress/model tests |
| AIR-EXE-001 | Unknown broker submit outcome reconciles before retry | OMS/Adapter | Fault-injection tests |
| AIR-BRK-001 | Every broker capability is supported by dated evidence | Broker Adapter | Capability-evidence completeness test |
| AIR-ACC-001 | Airbase cannot deactivate or delete demo/live accounts | IAM/Broker boundary | API-surface, permission and emergency-path tests |
| AIR-AUD-001 | Financial events are append-only and reconstructable | Black Box | Tamper, restore and replay tests |
| AIR-AI-001 | AI has no raw broker credential or execution capability | AI Gateway/IAM | Secret scan and deny-by-default tool tests |
| AIR-UI-001 | Every screen defines states, data, actions and permissions | Frontend | Screen-spec completeness and UI contract tests |
| AIR-NOT-001 | Signal, authorization, acknowledgement and fill alerts differ | Notification | Event-to-sound mapping and operator comprehension tests |
| AIR-OPS-001 | Live activation requires signed technical and operational evidence | Release governance | Release-gate policy test and human sign-off |

## 17. Open decisions and assumptions

- Final language/service boundaries: Rust engine and Python quant interface are proposed; benchmark before broad commitment.
- Event transport and deployment topology: select after throughput, replay, operational complexity and recovery tests.
- Database partitioning/retention: determine from measured market/audit volume and legal retention review.
- Capital.com API specifics and supported products: **VERIFY_AGAINST_BROKER_SPEC** and verify against the selected account.
- Regional licensing/eligibility: responsible legal/compliance review required; software cannot infer authorization.
- ITME thresholds and scoring: empirical research and walk-forward validation required; no uncalibrated score is a probability.
- Live autonomy: prohibited until M9 evidence and explicit operator approval.

## 18. Definition of implementation-ready

A feature is implementation-ready only when it has: stable requirement IDs; domain/component owner; state machine and failure behavior; typed API/event contract; data ownership/schema/migration; authorization and threat analysis; measurable NFRs where relevant; deterministic test plan and acceptance criteria; observability; recovery/runbook requirements; and traceability links. A prose feature description alone does not meet this bar.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.3.0-proposed | 2026-12-24 | Links canonical position state authority and adds Capital.com partial-close capability caveat. |
