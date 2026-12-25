# Reference Engine Reverse-Engineering and Integration Plan

**Document ID:** AIR-RE-PLAN-002  
**Version:** 1.3.0-proposed
**Status:** Engineering work plan; no third-party source code imported  
**Owner:** Engineering Research / Architecture  
**Last reviewed:** 2026-12-24  
**Owners:** Engine Architecture, Execution, Quant Research, Security and Release Engineering

## 1. Purpose and evidence boundary

This plan converts comparative study of NautilusTrader, QuantConnect LEAN, Freqtrade and Hummingbot into Airbase-owned implementation work. The repositories are reference implementations, not runtime dependencies. NautilusTrader v2.0.0rc11 has been pinned and source-inspected in [AIR-NT-RE-002](AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md); remaining source work focuses on final stable 2.0.x revalidation and LEAN/Freqtrade/Hummingbot. Airbase domain contracts, risk authority, account-preservation rules and broker adapter boundary remain authoritative.

The supplied company biography, founder/team biographies, funding statements, founding date, test count, certification, performance superlatives and claimed asset-class coverage are **not accepted as Airbase facts**. Much of the supplied Rust-core/Python-edge, deterministic replay, message-bus, cache and testing narrative closely tracks public NautilusTrader product and documentation language. Treat it as a set of technical hypotheses and benchmark topics. Do not publish those corporate or product claims as Airbase statements without independent owner evidence, legal review and release-specific measurements.

## 2. Comparative reference register

| Reference | Current repository license evidence | High-value inspection targets | Fit for Airbase | Main cautions |
|---|---|---|---|---|
| NautilusTrader — https://github.com/nautechsystems/nautilus_trader | LGPL-3.0; some optional bundled components may carry additional licenses | Rust/Python boundary, kernel, message bus, clock, cache, data/execution engines, portfolio, risk, reconciliation, backtest/live behavior | Highest-priority reference for Rust event runtime, typed trading model and reconciliation | LGPL obligations; feature-dependent third-party notices; substantial framework complexity; exact source revision must be pinned |
| QuantConnect LEAN — https://github.com/QuantConnect/Lean | Apache-2.0 | algorithm manager, transaction handler, order tickets, security/portfolio models, fee/slippage models, data normalization, brokerage interfaces | High-priority reference for extensible accounting and algorithm/transaction lifecycle | C#/Python runtime and broad asset model differ from Airbase Rust/Python target; validate CFD economics and adapter assumptions |
| Freqtrade — https://github.com/freqtrade/freqtrade | GPL-3.0-only in current project metadata | strategy interface, protections, dry-run, persistence, backtest engine, configuration and operational controls | Useful behavioral reference for strategy lifecycle, drawdown/cooldown protections and dry-run UX | GPL-3.0 is a significant code-reuse constraint; crypto/candle-centric assumptions do not map directly to CFD execution |
| Hummingbot — https://github.com/hummingbot/hummingbot | Apache-2.0 | connector base, order-book/user-stream tracking, order tracking, executors, controller lifecycle, reconnect and rate limiting | High-priority reference for connector and executor decomposition | Strong crypto/CLOB orientation; adapter abstraction is not a portfolio-wide risk authority; operational stack can be broad |

License labels are repository-level evidence only, not legal advice or clearance to copy code. Every candidate file, transitive dependency, optional feature, generated artifact and release must be checked at the pinned revision. Record SPDX identifiers, notices, attribution, source-offer obligations where applicable, CLA terms and distribution model. Obtain legal review before incorporating LGPL/GPL code into any distributed Airbase binary or service.

## 3. Component-level mapping

| Airbase capability | Primary reference | Secondary reference | Airbase decision |
|---|---|---|---|
| Engine kernel and lifecycle | NautilusTrader | LEAN algorithm manager | Implement Airbase EngineKernel and explicit runtime lifecycle; do not embed the external kernel |
| Event bus and ordering | NautilusTrader | LEAN event/transaction flow | Typed in-process dispatch for one runtime; durable outbox/inbox across processes |
| Clock and deterministic replay | NautilusTrader | LEAN backtest time frontier | Inject clock; stable sequence; separate cache restore, strategy replay and simulation |
| Instrument and money types | NautilusTrader | LEAN Security/market models | Typed multi-asset contract with exact currency, multiplier, lot and payoff semantics |
| Portfolio accounting | LEAN | NautilusTrader Portfolio | Independent accounting model with broker-reconciled balances, fills, fees and financing |
| OMS and order state | NautilusTrader | LEAN transaction handler | Canonical Airbase order state machine; ambiguous submit never blindly retried |
| Strategy lifecycle | Freqtrade | LEAN algorithm manager | Versioned worker lifecycle, dry-run parity and explicit strategy suspension |
| Risk protections | Freqtrade | NautilusTrader risk controls | Adopt concepts only; central risk reservations remain stronger and portfolio-wide |
| Connector and stream tracking | Hummingbot | NautilusTrader adapters | Adapter anti-corruption layer; user stream + REST snapshots + gap recovery |
| Position executors | Hummingbot | NautilusTrader execution algorithms | Reusable execution workflow behind ITME and central risk, never autonomous authority |
| Simulation/fill models | LEAN | NautilusTrader | Explicit spread, fee, slippage, latency, partial fill, rejection and gap models |
| Validation and property testing | All candidates | Rust ecosystem | Airbase-owned invariant suite; compare harness quality and deterministic failure reproduction |

## 4. Architectural pattern decisions for Airbase

### 4.1 Shared semantics, isolated execution
Backtest, deterministic replay, DEMO and LIVE use common domain models, event contracts and strategy-facing lifecycle. Each environment has separate credentials, execution adapters, persistence namespace, risk policy and deployment permissions. Shared code does not imply identical fills or external behavior.

### 4.2 Kernel and message processing
Start with one EngineKernel per process and a deterministic single-writer state transition loop for each aggregate/runtime partition. Parallelize independent calculations and data ingestion around that authority; serialize state-affecting commands per aggregate. Benchmark single-threaded dispatch, sharded actors and async fanout before choosing a more complex model.

A message bus is not durable financial storage. Critical state changes use database transaction + outbox. Consumers are idempotent. Delivery is at-least-once with deduplication; do not claim exactly-once broker execution.

### 4.3 Cache and financial truth
Cache is a rebuildable projection. Durable internal events, broker fills/transactions and reconciliation evidence are distinct records. On startup: restore internal state, connect, obtain broker snapshots/transactions, reconcile by identity and time, resolve discrepancies, then permit new exposure. A missing position record is UNKNOWN, not FLAT.

### 4.4 Portfolio and risk
Portfolio accounting is a projection from fills, costs, financing, cash and broker snapshots. Risk Authority is a separate transactional service. Reserve capacity atomically across strategies and bind reservations to account, environment, instrument, policy version, quantity, worst-case loss and expiry. Any exposure increase requires a fresh reservation. Risk-reducing actions remain bounded and audited.

### 4.5 Strategy and executor boundary
Strategy workers produce TradeIntent. ITME produces ManagementProposal. Neither can call broker adapters or hold broker credentials. OMS validates idempotency and lifecycle; Risk Authority authorizes; EMS dispatches. Executor patterns may orchestrate slices/partials but cannot authorize exposure.

## 5. Quantitative model and calculations to implement

### 5.1 Contract-aware P&L

All instruments expose a verified payoff/valuation function:

`PnL = payoff(quantity, side, entry, exit, contract_spec, account_currency, fx_snapshot) - costs`

The contract specification must define price scale, tick size/value, contract multiplier, quantity unit, minimum/step/maximum, quote/settlement currency, financing, session, expiry/roll and stop constraints. Never apply a universal pip-value formula to all CFDs.

### 5.2 Stop-distance sizing

For a verified linear instrument only:

`risk_per_unit = abs(entry - stop) * value_per_price_unit + stressed_cost_per_unit`

`risk_budget = eligible_equity * risk_fraction`

`quantity = floor_to_valid_step(risk_budget / risk_per_unit)`

Then recompute modeled loss after broker rounding and validate margin, leverage, concentration, correlation, gap stress, currency conversion freshness, market state and portfolio reservation. Reject if any required input is unknown or stale. For nonlinear payoffs use broker/contract valuation and stress scenarios.

### 5.3 Position protection

For long positions, candidate ATR trail:

`candidate_stop_t = max(previous_stop, high_watermark - k * ATR_t)`

For shorts, mirror the calculation. The proposal is not a broker instruction. Validate tick rounding, spread, stop distance/freeze level, broker support, order amendment quota, slippage and gap risk. Distinguish broker-hosted protection from internal monitoring. Never widen protection unless a separately approved policy explicitly permits it.

### 5.4 Portfolio and strategy evaluation
Required outputs: expectancy, profit factor, drawdown magnitude/duration, tail loss, exposure time, turnover, fees/financing, slippage, fill/rejection rate, latency and sample uncertainty. Backtests require point-in-time data, costs, walk-forward separation, leakage controls, parameter sensitivity and out-of-sample evidence. No strategy is accepted based on headline return alone.

## 6. Implementation work packages and acceptance

| ID | Deliverable | Required tests / acceptance evidence |
|---|---|---|
| RE-01 | Rust EngineKernel + typed command/event loop | deterministic ordering; illegal transition rejection; bounded queue/backpressure; repeatable benchmark |
| RE-02 | Clock abstraction and replay modes | fixed-input digest parity; time-domain correctness; no strategy invocation in cache-restore mode |
| RE-03 | Rebuildable cache + durable event/outbox | crash between commit/publish; duplicate delivery; state restore equivalence |
| RE-04 | Portfolio accounting projection | golden fixtures for fills, fees, financing, FX conversion, partial closes and correction events |
| RE-05 | Central risk reservation service | concurrent reservation property tests; atomic capacity invariant; stale-state fail-closed |
| RE-06 | Strategy worker SDK boundary | Python/Rust contract parity; no credentials; sandbox CPU/memory/network policy; crash isolation |
| RE-07 | Connector lifecycle prototype | auth refresh, reconnect, stream gap, stale snapshot, duplicate/out-of-order fill and reconciliation |
| RE-08 | Simulation model suite | spread/fees/slippage/latency/rejection/partial fill/gap scenarios; seeded reproducibility |
| RE-09 | License/security review | pinned source commit, SPDX inventory, dependency/SBOM report, vulnerability review and written disposition |
| RE-10 | Performance comparison | workload manifest and p50/p95/p99/max, throughput, CPU, memory, queue lag and recovery measurements |

Each work package produces an ADR or implementation decision, source commit references, test artifacts and a result of ADOPT PATTERN / ADAPT / REJECT. No component is approved for live use solely because its reference project is mature.

## 7. Security and supply-chain protocol

1. Pin repository commit and release tag; do not study a moving branch as if reproducible.
2. Inspect SECURITY.md, vulnerability policy, advisories, release cadence and maintainer activity.
3. Generate dependency graph and SBOM for the exact candidate build.
4. Run secret scanning, SAST, dependency audit and supported memory/undefined-behavior checks.
5. Review FFI, unsafe code, deserialization, plugin loading, credential storage and network boundaries.
6. Review license at file and dependency level; capture notices and obligations.
7. Keep copied code at zero unless a documented legal/security approval explicitly permits it.
8. Re-run audit on every candidate version upgrade.

## 8. Provenance and claims policy

The supplied company/founder/team/funding narrative and statements such as “fastest”, “20,000+ tests”, “certified”, “nanosecond resolution”, “production-grade”, and support for all listed asset classes are not Airbase facts. They may be used as a benchmark checklist only. Airbase may publish such claims only when the relevant corporate evidence, release-specific tests, exact scope, measurement method and independent approvals exist. Timestamp resolution is not measured latency; a Rust core is not proof of safety or performance; a CI pass is not production certification.

## 9. Definition of done

The reverse-engineering phase is complete only when:
- each candidate has a pinned commit and current license/security evidence;
- each mapped component has a source-level analysis and Airbase contract mapping;
- each adoption choice has an ADR and testable acceptance criteria;
- the implementation spikes are benchmarked on documented hardware/workloads;
- no third-party code or dependency has been introduced without explicit review;
- all safety invariants and traceability links are updated;
- broker capability claims remain marked `VERIFY_AGAINST_BROKER_SPEC` until validated against Capital.com and the selected account.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.3.0-proposed | 2026-12-24 | Links completed NautilusTrader RC11 source review and clarifies remaining stable-release/other-engine audit work. |
