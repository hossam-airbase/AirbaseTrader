# ITME Pre-Trade Intelligence, Exit Decisions and Opportunity Reallocation

**Document ID:** AIRBASE-TRD-ITME-002  
**Version:** 1.0.0-proposed  
**Status:** Proposed engineering addendum; quantitative calibration and architecture acceptance required  
**Authority:** Extends `POSITION-MANAGEMENT-ITME-SPEC.md` and `RISK-ITME.md`; does not supersede them  
**Domains:** II Intelligence, III Fleet, IV Execution, V Defense & Risk, VII Mission Analysis  
**Primary owner:** Domain V — Defense & Risk Management  
**Last reviewed:** 2026-12-24

## 1. Purpose and scope

This addendum specifies the complete ITME decision lifecycle: pre-trade assessment, active position supervision, intelligent exits and opportunity reallocation. It closes the functional gap between an entry signal generator and a portfolio-aware trading management system.

ITME is an analysis, decision and proposal capability. It is not a broker adapter, order router, capital ledger or policy authority. The authoritative flow remains:

`Market Intelligence → Strategy / Trade Intent → Risk Authority → OMS/EMS → Broker Adapter → Broker Reconciliation → Position Projection → ITME`.

For a position-management proposal the flow is:

`Broker-confirmed Position + Market/Portfolio Evidence → ITME Proposal → Risk/Policy Authorization → OMS/EMS → Broker → Reconciliation → Updated Position`.

For a new opportunity after a close or risk reduction:

`Reconciled Capacity → Opportunity Discovery/Ranking → New TradeIntent → Fresh Risk Authorization/Reservation → OMS/EMS`.

No signal, model score, released reservation estimate or available cash figure is sufficient by itself to authorize a new trade. Profitability is not guaranteed. The design optimizes decision discipline, downside control, execution integrity and traceability under uncertainty.

## 2. Normative principles

The words MUST, MUST NOT, SHOULD and MAY are normative.

1. ITME MUST evaluate both pre-trade candidates and every open position under a defined evaluation schedule.
2. ITME MUST retain the original entry thesis and compare new evidence against its versioned invalidation conditions.
3. ITME MUST distinguish market facts, derived features, estimates, model outputs and policy decisions.
4. ITME MUST NOT place, amend or cancel broker orders directly.
5. ITME MUST NOT create, release or transfer authoritative risk reservations.
6. Risk Authority MUST make final authorization decisions, including for reductions, partial exits, stop changes and new entries.
7. OMS/EMS MUST dispatch only a current, scoped authorization and MUST reconcile ambiguous broker outcomes before retry.
8. New opportunities MUST be re-underwritten from current market, account, portfolio and broker state. A recently closed trade does not grant an entitlement to reuse its risk budget.
9. A closed position MUST be based on broker-confirmed reconciliation, not an ITME prediction or local target state.
10. Strategies and AI agents MUST NOT possess broker credentials, bypass risk, change policy or promote themselves.
11. Stale or unknown critical state MUST fail closed for exposure-increasing actions.
12. Emergency restrictions MUST preserve Capital.com DEMO and LIVE account existence and configuration. They may restrict Airbase trading authorization, new exposure and scoped order activity; they MUST NOT disable, delete, deactivate or close broker accounts.

## 3. ITME logical architecture

| Component | Inputs | Outputs | Authority |
|---|---|---|---|
| Candidate Intake | TradeIntent, strategy version, thesis, mission | Normalized candidate | Validate and enrich only |
| Market Context Builder | Quotes/bars/order book, features, regime, volatility, liquidity, event calendar | Timestamped MarketContext | Read/derive |
| Opportunity Evaluator | Candidate + MarketContext + instrument metadata | OpportunityAssessment | Score/reject proposal |
| Position Sizer | Entry/stop scenarios, costs, account and risk snapshot | CandidateSizing | Calculation only |
| Portfolio Context | Positions, pending orders, reservations, correlations, margin, drawdown | PortfolioRiskSnapshot | Read/projection |
| Thesis Monitor | Original thesis, new evidence, invalidation conditions | ThesisAssessment | Proposal |
| Exit Evaluator | Thesis, market context, position economics, portfolio constraints | ExitAssessment | Proposal |
| Protection Planner | Confirmed position, stop state, broker capability, volatility | ProtectionProposal | Proposal |
| Opportunity Allocator | Ranked candidates, reconciled capacity, portfolio constraints | AllocationProposal | Proposal only |
| Decision Journal | All inputs, versions, rules, decisions and outcomes | Immutable decision record | Append-only |
| Risk Authority | Proposal, current authoritative state, policy | Authorize/deny/review + reservation where applicable | Final policy authority |
| OMS/EMS | Authorized command | Broker side effect and execution events | Execution only |
| Reconciler | Broker snapshots, orders, transactions, fills | Confirmed state and discrepancy events | Broker-truth reconciliation |

ITME may be deployed as a modular subsystem initially. Service extraction is justified only by measured isolation, throughput, availability or ownership needs. Do not create distributed services solely to mirror the metaphorical airbase organization.

## 4. Canonical decision context

Each evaluation MUST be reproducible from an immutable context envelope:

- `evaluation_id`, `decision_scope` (CANDIDATE or POSITION), `environment`, `account_ref`;
- `instrument_ref`, `strategy_id/version_digest`, `mission_id`, `position_id` where applicable;
- `market_snapshot_ref`, `feature_set_ref`, `regime_snapshot_ref`, `liquidity_snapshot_ref`;
- `broker_snapshot_ref`, `portfolio_snapshot_ref`, `risk_policy_version`;
- `thesis_ref/version`, `protection_snapshot_ref`, `instrument_capability_version`;
- source timestamps, received timestamps, sequence identifiers, freshness/quality flags;
- evaluator version, model/version, configuration digest and deterministic rule-set digest;
- `correlation_id`, `causation_id`, `created_at`, `expires_at`.

Every value MUST identify whether it is broker-confirmed, externally observed, internally calculated, forecast, heuristic or model-generated. Financial values and quantities use decimal-safe representations; JSON boundary decimals are strings. Do not use binary floating point for authoritative money, quantity or price comparisons.

## 5. Pre-trade intelligence pipeline

### 5.1 Candidate validation

Candidate Intake MUST reject or quarantine:
- unknown, retired or unapproved strategy version;
- mission not ACTIVE or not authorized for the selected account/environment/instrument;
- expired or duplicate intent;
- missing or expired thesis, invalidation conditions or evidence;
- unsupported instrument/order/protection feature;
- invalid side, quantity unit, decimal precision or time-in-force;
- environment/account mismatch;
- stale or incomplete critical market, broker or portfolio state.

An invalid candidate is not silently repaired into a different trade. A corrected proposal receives a new version and audit lineage.

### 5.2 Market and instrument assessment

Build a normalized assessment from:
- trend and market structure across explicitly configured horizons;
- momentum and momentum deterioration;
- realized/implied volatility where available, volatility regime and gap risk;
- spread, depth, liquidity, expected market impact and trading session;
- support/resistance and price-action features with source/timeframe lineage;
- correlation, concentration and portfolio covariance estimates;
- scheduled events, news/sentiment and event-data confidence where licensed and available;
- instrument contract specification, tick/step, margin, financing and trading restrictions.

Every feature MUST declare timeframe, calculation version, warm-up requirements, source quality and freshness. Multi-timeframe features MUST avoid look-ahead and timestamp leakage. Missing evidence is UNKNOWN, not a neutral or positive score.

### 5.3 Strategy suitability

The engine MAY rank candidate strategies only among mission-authorized strategies. Suitability must consider:
- strategy mandate and instrument/session coverage;
- market regime compatibility;
- out-of-sample and walk-forward evidence;
- drawdown, tail loss, turnover, capacity and stability;
- execution quality and broker rejection profile;
- correlation with current fleet/portfolio exposures;
- current strategy health, data lag and deployment status.

A high historical return or model confidence is not sufficient. Strategy selection cannot override mission policy or risk limits.

### 5.4 Risk/reward and sizing

For a verified linear instrument, a sizing approximation is:

`risk_per_unit = abs(entry_reference - stop_reference) × contract_value_per_price_unit + stressed_cost_per_unit`

`remaining_strategy_budget = max(0, strategy_gross_budget - committed_strategy_risk)`

`remaining_mission_budget = max(0, mission_gross_budget - committed_mission_risk)`

`remaining_portfolio_budget = max(0, portfolio_gross_budget - committed_portfolio_risk)`

`remaining_account_policy_budget = max(0, account_policy_gross_ceiling - committed_account_policy_risk)`

`available_trade_risk = min(remaining_strategy_budget, remaining_mission_budget, remaining_portfolio_budget, remaining_account_policy_budget)`

All `*_gross_budget` / `*_gross_ceiling` values are explicit pre-commitment ceilings. Each `committed_*_risk` value is subtracted exactly once at its corresponding scope. If an upstream API instead supplies remaining/headroom values, it must be named `remaining_*` and must not have commitments subtracted again.

`raw_quantity = available_trade_risk / risk_per_unit`

Round DOWN to the verified broker quantity increment, then recompute risk, margin, notional and costs using the final quantity. Apply maximum order/position size, leverage, concentration, correlated exposure, currency conversion, gap stress, liquidity and margin constraints. If the stop, contract multiplier, valuation or required broker bound is unknown, reject or require review. For nonlinear or broker-specific products, use verified broker valuation and stress models rather than the linear approximation.

This is a calculation candidate, not authorization. Risk Authority independently recomputes the decision from authoritative state and performs an atomic reservation. Do not trust an ITME-supplied risk amount.

Expected value may be estimated as:

`EV = p(win) × expected_net_gain - p(loss) × expected_net_loss - residual_model_and_execution_costs`

Only calibrated, versioned probabilities with documented out-of-sample reliability may be labeled probabilities. Otherwise use scenario ranges or ordinal evidence. A positive estimated EV is neither a guarantee nor an authorization; uncertainty, tail loss, capacity and portfolio constraints remain mandatory.

### 5.5 Pre-trade outcome

Candidate outcome enum:
- `REJECTED`: hard invalidity or policy incompatibility;
- `DEFERRED`: required data/event condition is not currently satisfied;
- `REQUIRES_REVIEW`: ambiguity or exceptional risk requires an authorized human;
- `ELIGIBLE_FOR_RISK`: candidate passed ITME checks and may be sent to Risk Authority;
- `EXPIRED`: evidence or authorization window elapsed.

Only `ELIGIBLE_FOR_RISK` may request risk evaluation. It does not mean the trade is approved, reserved or executable.

## 6. Active position supervision

### 6.1 Evaluation triggers

Run position evaluation on:
- broker-confirmed order, fill, position, balance or margin changes;
- market/feature/regime/liquidity changes for the instrument;
- thesis invalidation or catalyst/time expiry;
- protection rejection, cancellation, trigger or amendment;
- portfolio drawdown, concentration, correlation or margin threshold change;
- broker/session health and reconciliation discrepancy;
- bounded periodic heartbeat for positions without event updates.

Use event-driven triggers plus a bounded periodic sweep. Coalesce noisy market updates while prioritizing broker, risk, protection and emergency events. Enforce per-position compute budget, backpressure, stale-event rejection and duplicate suppression.

### 6.2 Thesis health

Represent thesis health as structured dimensions, not a single opaque AI score:
- thesis conditions still satisfied;
- invalidation conditions breached or approaching;
- supporting evidence strengthening/weakening;
- regime compatibility;
- expected catalyst/time horizon remaining;
- adverse evidence and data quality.

Possible states: `VALID`, `WEAKENING`, `INVALIDATED`, `EXPIRED`, `UNKNOWN`. Explicit hard invalidation conditions take precedence over aggregate soft scores. Unknown critical data triggers conservative handling under risk policy.

### 6.3 Position economics

Calculate using reconciled position quantity and cost basis, while separately tracking pending orders:
- realized and estimated unrealized P&L;
- fees, spread, financing/overnight charges and currency conversion;
- estimated liquidation slippage and liquidity/market-impact cost;
- remaining stop distance and scenario loss;
- reward/risk to candidate exits;
- margin headroom and portfolio contribution.

UI and API MUST label unrealized P&L and estimated exit costs as estimates until confirmed by broker/account ledger. Do not count pending exit quantity as already closed.

### 6.4 Protection planning

Candidate trailing logic may use a volatility-scaled watermark, e.g.:

Long: `candidate_stop = max(previous_stop, high_watermark - k × ATR`

Short: `candidate_stop = min(previous_stop, low_watermark + k × ATR`

This is a template, not a universal rule. Strategy-specific parameter calibration must include regime, sampling, gaps, spread, stop distance, broker freeze constraints and slippage. A stop MUST NOT be loosened unless a separate explicitly authorized policy allows it; default policy is monotonic tightening. Validate tick size, minimum distance, freeze level, quantity linkage, order type and amendment quotas against live account/instrument capability evidence. Display protection state as broker-confirmed, pending, rejected, internal-only or unknown.

Partial profit-taking and dynamic reductions must be evaluated against remaining thesis expectancy, risk concentration and transaction costs. Do not close solely because unrealized P&L crossed a fixed threshold unless the active strategy/policy explicitly defines that rule.

## 7. Intelligent exit decision model

### 7.1 Hard gates before ranking

The evaluator MUST first evaluate non-negotiable controls:
- account/environment mismatch;
- stale/missing critical quote, position, margin or broker state;
- broker reconciliation uncertainty or unresolved submission;
- mandatory protection absent/rejected where policy requires it;
- margin liquidation threshold or hard portfolio limit breach;
- thesis invalidation explicitly defined as a hard exit;
- instrument halted/market closed/unsupported execution condition;
- risk policy or emergency control requiring exposure restriction.

Hard gates produce deterministic action constraints. Weighted scoring, AI output, operator convenience or competing opportunity cannot override them. For a hard emergency where immediate execution is unavailable, emit incident and safe-state actions; never claim risk is removed.

### 7.2 Soft evidence dimensions

After hard gates, rank candidate actions using explainable evidence dimensions:
1. thesis health and invalidation distance;
2. market structure and support/resistance;
3. momentum/trend strength and deterioration;
4. volatility expansion/contraction and gap risk;
5. liquidity, spread and expected exit impact;
6. net position economics and remaining reward/risk;
7. strategy signal validity and calibrated confidence;
8. portfolio concentration, correlation and drawdown;
9. execution feasibility and broker constraints;
10. time horizon, event risk and competing mission capacity.

Each dimension records source, timestamp, normalized value or categorical state, weight/rule version and contribution. A composite score MAY rank alternatives but cannot itself be the sole decision criterion. Preserve counter-evidence and uncertainty.

### 7.3 Action semantics

| Action | Meaning | Additional gate |
|---|---|---|
| `HOLD` | Maintain current position and protection | Confirm existing protection/limits remain acceptable |
| `TIGHTEN_PROTECTION` | Propose a safer stop/protection amendment | Capability and non-widening checks; risk authorization |
| `REDUCE` | Reduce exposure by specified quantity | Residual risk/margin and broker quantity validation |
| `PARTIAL_CLOSE` | Close a defined portion of confirmed position | Pending exit subtraction; residual position reconciliation |
| `FULL_CLOSE` | Request liquidation of remaining confirmed exposure | Reconcile working orders and races; scoped risk authorization |
| `SUSPEND_ENTRIES` | Prevent additional entries for a strategy/mission/instrument scope | Explicit scope, expiry and re-enable authority |
| `REQUEST_REASSESSMENT` | Defer action pending fresher or higher-quality evidence | Deadline and escalation policy |

ITME MUST NOT emit `REALLOCATE_CAPITAL` as an executable position action. Reallocation is a separate allocation/mission process described below.

### 7.4 Decision record and explainability

Persist for every evaluation, including HOLD and rejected proposals:
- full context references and freshness results;
- thesis state and hard-gate outcomes;
- each evidence dimension and contribution;
- candidate actions considered and rejected, with reason codes;
- selected action, quantity/protection parameters and uncertainty;
- rule/model/config/strategy/policy versions and digests;
- ITME proposal ID, authorization result, OMS command, broker order/fill refs;
- operator override identity, scope, reason, expiry and before/after values;
- realized outcome and post-trade attribution.

Explanations must be generated from stored structured facts. Free-form AI narrative is supplementary and cannot be the sole audit evidence.

## 8. Opportunity reallocation and capital reuse

### 8.1 Capacity release is not capital authorization

A close, partial close, stop movement or risk reduction may change portfolio exposure, but available capacity is computed only after reconciliation of:
- confirmed positions and quantities;
- working orders, pending entries and exits;
- outstanding risk reservations;
- realized cash/equity/balance changes and broker fees;
- margin and collateral;
- currency conversion and financing;
- correlated exposure and stress scenarios.

A local ITME estimate may show provisional capacity but MUST NOT update the authoritative risk ledger. Release or resize of reservations follows Risk Authority rules and requires proof that the corresponding order/position risk has actually changed.

### 8.2 Reallocation pipeline

1. **Reconcile:** Obtain fresh broker snapshot and transactions; resolve unknown orders/fills and position quantity.
2. **Recalculate:** Risk Authority updates committed exposure, margin, drawdown and headroom using authoritative state.
3. **Discover:** Intelligence domain produces current candidates independently of released capital.
4. **Filter:** Candidate Intake checks mission/strategy status, thesis, data quality, session, instrument capability and expiry.
5. **Rank:** Opportunity Evaluator assesses net expected return, downside/tail risk, liquidity, execution cost, correlation, concentration and strategy capacity.
6. **Portfolio optimize:** Allocation service considers current holdings and candidate set together; it may select no trade.
7. **Authorize:** Operator/policy mission budget and deterministic Risk Authority approve; reserve capacity atomically.
8. **Execute:** OMS/EMS submit under a new TradeIntent and authorization identity.
9. **Verify:** Reconcile order/fill/position and compare actual exposure with reservation.
10. **Attribute:** Link source close/reduction, released reservation, new candidate, decision and realized outcome without implying causality or guaranteed improvement.

### 8.3 Selection objective and constraints

An allocation optimizer MAY solve a constrained objective such as:

`maximize expected portfolio utility = expected net return - lambda × downside risk - transaction_cost - concentration_penalty - uncertainty_penalty`

subject to:
- account, strategy and mission budgets;
- max gross/net exposure, leverage and margin;
- drawdown and tail-loss limits;
- instrument, sector/asset and correlation concentration;
- liquidity/capacity and execution constraints;
- broker/account permissions and session constraints;
- minimum evidence quality and strategy evaluation gates.

The objective, risk measure (e.g. CVaR/stress loss), penalty coefficients and estimation window are versioned and validated. If estimates are unstable, data is stale or no candidate improves portfolio utility within tolerance, allocate zero and retain capacity. Never force a trade to consume available budget.

### 8.4 No automatic strategy capital transfer

Risk budgets are not fungible by default. A mission/strategy budget change requires an explicit allocation command, parent-budget check, policy version, approval and audit. A recently closed trade does not automatically fund the strategy that generated the next signal. Avoid implicit winner-takes-capital or recent-performance chasing.

## 9. API and event additions

These are logical contract additions; transport schemas and OpenAPI generation remain implementation work. All mutations carry identity, environment/account scope, idempotency key, correlation ID, expected aggregate version and expiry where relevant.

| Contract | Producer → consumer | Purpose |
|---|---|---|
| `POST /api/v1/itme/candidates/evaluate` | Candidate Intake → ITME | Produce pre-trade assessment; no order dispatch |
| `GET /api/v1/itme/evaluations/{id}` | ITME → authorized reader | Retrieve evidence and outcome |
| `POST /api/v1/positions/{id}/management-proposals` | ITME → Risk Authority | Submit position action proposal |
| `POST /api/v1/portfolio/reallocation/proposals` | Allocator → Risk/Command | Request allocation change; no broker action |
| `GET /api/v1/portfolio/capacity` | Risk Authority → reader | Return confirmed, reserved and provisional headroom separately |

Suggested events:
- `itme.candidate.assessed`
- `itme.position.evaluated`
- `itme.management.proposed`
- `itme.management.authorized` / `itme.management.rejected`
- `itme.thesis.state_changed`
- `itme.protection.state_changed`
- `portfolio.capacity.reconciled`
- `portfolio.reallocation.proposed` / `portfolio.reallocation.approved` / `portfolio.reallocation.rejected`
- `opportunity.candidate.expired`

Events are immutable, at-least-once and idempotently consumed. Do not publish an authorization event before its reservation transaction commits.

## 10. Degraded mode and failure handling

| Condition | Required behavior |
|---|---|
| Market feed stale/gapped | Mark context stale; block new exposure; follow configured position-protection policy; request recovery |
| Feature/model service unavailable | Use only explicitly approved deterministic fallback rules; otherwise reassess/restrict |
| ITME unavailable | Existing broker protection and deterministic Risk/OMS controls continue; no strategy bypass |
| Risk Authority unavailable | No new exposure or management mutation without current authorization; invoke independently configured emergency policy |
| Broker disconnect/reconciliation gap | Mark position/order state unknown; freeze affected new exposure; no blind retry or false close |
| Partial close ambiguity | Keep pending exit exposure reserved until reconciled |
| AI unavailable or contradictory | Ignore AI proposal; deterministic policies remain authoritative |
| Event backlog | Prioritize broker/risk/emergency events; bound/coalesce market updates; expose lag and freshness |
| Audit persistence unavailable | Block exposure-increasing action if durable decision evidence cannot be committed |
| No qualifying opportunity | Keep capacity unused; do not lower thresholds to force activity |

Emergency handling must distinguish stop-new-exposure, cancel-working-entry-orders, protect/manage-existing-positions, reduce exposure and operator escalation. These controls act on Airbase permissions/orders within policy and never disable the underlying broker accounts.

## 11. Validation and acceptance evidence

### 11.1 Deterministic unit/property tests
- sizing rounds down to broker increment and recomputes final risk;
- missing stop, contract multiplier, FX or capability fails closed;
- hard gates dominate all soft scores;
- long trailing stop never decreases and short trailing stop never increases under default monotonic policy;
- stale evidence cannot produce an eligible candidate or exposure-increasing action;
- no-opportunity outcome is valid when capacity is available;
- released capacity cannot be spent twice;
- proposal expiry and aggregate-version mismatch reject stale commands;
- all decisions persist their context and policy/model digests.

### 11.2 State-machine and integration tests
- simultaneous candidate intents cannot exceed portfolio reservation;
- partial fill/partial close and concurrent exit requests produce correct residual exposure;
- cancel/replace and fill races reconcile without over-closing;
- broker timeout after acceptance does not duplicate order;
- market gap through stop records actual fill/slippage and does not assume stop price;
- external/manual broker position change invalidates stale ITME context;
- strategy quarantine does not stop central position management;
- reallocation waits for broker-confirmed capacity and fresh risk authorization.

### 11.3 Quantitative validation
- event-driven replay with spread, commissions, financing, slippage, latency, gaps and rejection models;
- out-of-sample and walk-forward threshold validation;
- look-ahead, survivorship, leakage and multiple-testing controls;
- calibration curves/Brier score where probabilities are claimed;
- sensitivity and regime stability of stop/exit parameters;
- benchmark against fixed-stop/fixed-target and simple policy baselines;
- portfolio-level attribution including turnover, tail loss, drawdown, exposure, capacity and opportunity cost;
- report confidence intervals and adverse scenarios; do not select solely on peak backtest return.

### 11.4 Operational acceptance
- [ ] ITME cannot access broker credentials or broker mutation endpoints.
- [ ] Risk Authority remains the only authorization authority and owns atomic reservations.
- [ ] OMS/EMS is the only broker mutation path.
- [ ] Position facts are reconciled and estimates are labeled.
- [ ] Every candidate and position evaluation is explainable from immutable evidence.
- [ ] All decision outputs are scoped, versioned, expiring and idempotent.
- [ ] New allocation can validly be zero despite available capacity.
- [ ] No capital reuse occurs before authoritative reconciliation.
- [ ] Fault-injection, replay, quantitative and DEMO contract evidence is attached to the exact commit.
- [ ] LIVE enablement remains separately governed by independent release approval.

## 12. Reference-engine reverse-engineering work plan

The following are design references, not dependencies. Current documentation establishes component concepts but does not replace pinned-source, test and license review. Record exact commit/tag, inspected implementation and test paths, dependency/SBOM, security findings, benchmark and operational burden before any adoption decision.

| Reference | ITME-relevant component to inspect | Design pattern worth testing | Adaptation boundary / risk |
|---|---|---|---|
| NautilusTrader | RiskEngine, position sizing, Portfolio, Position, ExecutionEngine, reconciliation and event clock | Pre-trade validation, derived portfolio state, fill-driven position lifecycle, reduce-exposure checks and deterministic event handling | Airbase Risk Authority must remain portfolio-wide and independently authoritative; verify venue/account semantics and LGPL-3.0 obligations at exact version |
| QuantConnect LEAN | Algorithm Framework RiskManagementModel, PortfolioConstructionModel, ExecutionModel and portfolio targets | Separate alpha/candidate generation, portfolio target construction, risk adjustment and execution; compare risk-adjusted targets | Airbase ITME emits proposals only; Risk Authority/OMS remain separate; validate CFD margin, financing and broker reconciliation; Apache-2.0 does not clear transitive dependency licenses |
| Freqtrade | `custom_exit()`, `custom_stoploss()`, `custom_roi()`, `adjust_trade_position()`, `custom_stake_amount()`, callback loop and backtest detail timeframe | Per-trade exit vs trailing stop separation, dynamic position adjustment and callback lifecycle; inspect backtest/live cadence differences | Strategy callbacks are not portfolio authority; callback frequency and candle simulation may diverge from live; GPL-3.0-only requires legal review before reuse/linking |
| Hummingbot | Strategy V2 Controllers, ExecutorOrchestrator, PositionExecutor, TripleBarrierConf and executor performance reports | Long-running controller orchestrates finite position executors; discrete stop/take-profit/time-limit/trailing workflows and lifecycle telemetry | Executors cannot become broker-authority or risk bypass; crypto/perpetual/spot semantics differ from CFD; verify companion repo license and persistence/recovery behavior |

### 12.1 Required inspection and test evidence

- **NautilusTrader:** inspect Rust/Python RiskEngine validation, sizing calculations, position/portfolio updates, reconciliation, risk bypass/configuration paths and tests for precision, reduce-only, order state and replay.
- **LEAN:** inspect risk model interface and implementations, portfolio target transformations, execution model lifecycle, portfolio accounting and tests for order sizing, target deltas, margin and holdings.
- **Freqtrade:** inspect callback invocation order/frequency, stop update semantics, partial position adjustment, custom exit precedence and tests/backtest assumptions for intrabar detail, fees and exchange stops.
- **Hummingbot:** inspect controller/executor action lifecycle, PositionExecutor state persistence/restart, triple-barrier triggers, partial fills and cancellation behavior; inspect tests for executor transitions and connector failures.

### 12.2 Source register

- NautilusTrader architecture: https://nautilustrader.io/docs/latest/concepts/architecture/
- NautilusTrader risk crate: https://nautilustrader.io/docs/rust-api-latest/nautilus_risk/
- NautilusTrader positions: https://nautechsystems.github.io/nautilus_docs/latest/concepts/positions/
- LEAN risk management: https://www.quantconnect.com/docs/v2/writing-algorithms/algorithm-framework/risk-management/key-concepts
- LEAN execution model: https://www.quantconnect.com/docs/v2/writing-algorithms/algorithm-framework/execution/key-concepts
- Freqtrade strategy callbacks: https://www.freqtrade.io/en/stable/strategy-callbacks/
- Freqtrade bot lifecycle: https://www.freqtrade.io/en/develop/bot-basics/
- Hummingbot Strategy V2 architecture: https://hummingbot.org/strategies/v2-strategies/
- Hummingbot PositionExecutor: https://hummingbot.org/strategies/v2-strategies/executors/positionexecutor/
- Hummingbot ExecutorOrchestrator: https://hummingbot.org/strategies/v2-strategies/executors/

License labels in the parent reference-engine evaluation are preliminary. Recheck exact upstream commit, repository license, companion repositories, build flags, dependencies and distribution model before copying, linking or deploying any component.

## 13. Related specifications

- [Active Position Management and ITME](POSITION-MANAGEMENT-ITME-SPEC.md)
- [Financial Risk Authority and ITME](RISK-ITME.md)
- [Order Management and Execution](EXECUTION.md)
- [Canonical API Contracts](../interfaces/API-CONTRACTS.md)
- [Event Contracts](../interfaces/EVENT-CONTRACTS.md)
- [Autonomous Operations Architecture](../architecture/AUTONOMOUS-OPERATIONS-SPEC.md)
- [Reference Engine Evaluation](../research/REFERENCE-ENGINE-EVALUATION.md)
- [Engineering Epics and Acceptance](../roadmap/ENGINEERING-EPICS-AND-ACCEPTANCE.md)
