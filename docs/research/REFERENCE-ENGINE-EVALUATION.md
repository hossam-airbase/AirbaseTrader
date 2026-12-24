# Reference Trading Engine Component Evaluation

**Document ID:** AIRBASE-RESEARCH-ENG-001  
**Version:** 1.1.0-proposed
**Status:** Initial desk review; NautilusTrader RC11 source inspection recorded; LEAN/Freqtrade/Hummingbot source audits and reproducible spikes remain required  
**Owner:** Engineering Research / System Architecture  
**Last reviewed:** 2026-12-24  
**Review rule:** Reference architectures, not default dependencies.

## 1. Purpose and method

NautilusTrader v2.0.0rc11 source-level findings are recorded in [AIR-NT-RE-002](AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md). Evaluate QuantConnect LEAN, Freqtrade and Hummingbot at component level; do not infer unreviewed source behavior. Do not infer production suitability from repository popularity, feature lists or self-described maturity. Every adoption decision requires pinned commit/release, license review, security review, dependency/SBOM review, test inspection, benchmark and operational-cost assessment.

Evidence labels:
- **Observed:** documented by upstream source/docs.
- **Hypothesis:** architectural fit inferred from documented design; verify against source.
- **Not established:** requires direct code/test review or an Airbase spike.

## 2. Initial comparison

| Project | Current observed license | Architectural strengths to inspect | Airbase fit hypothesis | Main constraints / risks |
|---|---|---|---|---|
| NautilusTrader | LGPL-3.0; some optional/build features may carry additional licenses | Rust core, Python control plane, event-driven kernel, DDD, ports/adapters, message bus, risk engine, portfolio, OMS/execution, reconciliation, deterministic backtest/live semantics | Strongest reference for typed trading kernel, time/event semantics, adapter boundaries, order lifecycle, portfolio projections and replay | LGPL linking/distribution obligations; complex Rust/Python toolchain; venue assumptions differ; a shared node kernel is not Airbase's enterprise-wide command plane |
| QuantConnect LEAN | Apache-2.0 | Modular pluggable models, C#/Python algorithm runtime, brokerage/data abstractions, transaction/order processing, portfolio, reality models, backtesting/live workflow | Strong reference for model interfaces, asset modeling, brokerage abstraction, simulation fidelity and algorithm lifecycle | Broad framework surface and configuration complexity; validate CFD/accounting specifics and runtime costs; cloud/CLI ecosystem boundaries |
| Freqtrade | GPL-3.0-only per current project metadata | Strategy callback lifecycle, trade/order management, backtest/hyperopt, dry-run, exchange abstraction, API/UI, operational bot loop | Useful for strategy authoring UX, callback semantics, strategy parameter validation, dry-run and strategy test methodology | GPL-3.0-only creates material reuse/distribution risk; crypto/candle-centric assumptions; single-bot operational model is not portfolio-wide command/risk authority |
| Hummingbot | Apache-2.0 core repository; companion repositories may vary (Apache-2.0 or MIT) | Connector abstraction, standardized exchange order methods, strategy/controller patterns, bot orchestration/API, modular connectors, operational automation | Useful for connector capability interfaces, execution adapters, bot deployment and standardized order semantics | Crypto CEX/DEX focus, market-making assumptions, separate companion repos, deployment/control plane complexity; verify each repository's license independently |

License observations are repository-level snapshots, not legal advice. Verify exact source tag, transitive dependencies, plugins, generated artifacts, copied code and distribution model before reuse. A project license does not automatically govern every companion repository or bundled dependency.

## 3. Component-by-component inspection plan

### 3.1 Event kernel, clocks and deterministic replay
- **Primary reference:** NautilusTrader kernel, clock, message bus, event sequencing and backtest/live contexts.
- **Secondary:** LEAN time frontier, algorithm manager and data feed sequencing.
- **Airbase target:** domain event envelope, injected clock, deterministic aggregate transitions, explicit event/receive/process/persist timestamps, replay modes and immutable correction events.
- **Inspect:** ordering guarantees, duplicate handling, backpressure, event persistence, crash recovery, clock injection, timer scheduling and replay determinism.
- **Acceptance spike:** feed identical versioned events to two clean runs and compare aggregate snapshots, decisions and emitted event hashes.

### 3.2 Order management and broker abstraction
- **Primary references:** NautilusTrader execution engine/reconciliation and LEAN transaction/brokerage models.
- **Secondary:** Hummingbot connector interface and Freqtrade exchange/order handling.
- **Airbase target:** canonical OMS/EMS plus capability-driven Capital.com adapter. Broker-specific constraints remain explicit; no lowest-common-denominator loss of safety semantics.
- **Inspect:** order state transitions, idempotency, client IDs, partial fills, cancel/replace races, unknown submit, rate limits, external/manual orders and reconciliation horizons.
- **Acceptance spike:** fault-inject timeout after broker acceptance, duplicate fill, out-of-order fill, reconnect and partial cancellation. Demonstrate no duplicate exposure and no false flat state.

### 3.3 Risk and portfolio accounting
- **Primary references:** NautilusTrader RiskEngine/Portfolio and LEAN portfolio/holdings/margin/reality models.
- **Secondary:** Freqtrade stake sizing, protections and trade accounting; Hummingbot order budget/risk controls.
- **Airbase target:** independent deterministic Risk Authority with atomic portfolio reservations; broker-confirmed accounting and separate desired/pending/confirmed quantities.
- **Inspect:** risk checks before order submission, concurrent reservation semantics, currency conversion, leverage/margin, contract multipliers, fees, funding/financing and risk-limit transitions.
- **Acceptance spike:** concurrent strategy requests must never exceed configured risk budget under database contention and service restart.

### 3.4 Strategy runtime and lifecycle
- **Primary references:** NautilusTrader strategy/actor lifecycle and LEAN algorithm lifecycle.
- **Secondary:** Freqtrade callbacks/config/strategy interface; Hummingbot strategy/controller and bot deployment.
- **Airbase target:** isolated workers with signed artifacts, versioned SDK, typed TradeIntent and least-privilege capabilities.
- **Inspect:** initialization/teardown, state persistence, hot reload, exception isolation, scheduling, per-strategy resource limits and data subscription scope.
- **Acceptance spike:** crash, runaway intent loop and incompatible strategy version quarantine only the worker; central position management remains operational.

### 3.5 Data and feature pipelines
- **Primary references:** NautilusTrader market-data engine/aggregation and LEAN subscription/data normalization.
- **Secondary:** Freqtrade candle data pipeline and Hummingbot order-book tracker.
- **Airbase target:** normalized multi-source market events with lineage, quality, sequence, freshness and instrument-specific semantics.
- **Inspect:** timestamp normalization, missing data, resampling, corrections, corporate actions where applicable, order-book sequence gaps, historical/live parity and cache invalidation.
- **Acceptance spike:** inject out-of-order and missing data; assert quality flags, gap recovery and fail-closed exposure behavior.

### 3.6 Backtesting and validation
- **Primary references:** LEAN and NautilusTrader simulation/backtest models.
- **Secondary:** Freqtrade backtesting, lookahead/recursive analysis and hyperopt.
- **Airbase target:** event-driven simulation sharing domain contracts but not assuming live equivalence. Include spread, slippage, commission, financing, gaps, latency and broker rejection models.
- **Inspect:** fill models, intrabar assumptions, data normalization, survivorship/lookahead controls, parameter overfit controls, walk-forward and reproducibility.
- **Acceptance spike:** deterministic fixture tests and deliberately adversarial lookahead/fee/slippage tests.

### 3.7 Connector architecture and operations
- **Primary references:** Hummingbot connectors and NautilusTrader adapters.
- **Secondary:** LEAN brokerage/data plugin models; Freqtrade exchange interface.
- **Airbase target:** adapter ports plus per-account capability evidence and contract tests.
- **Inspect:** authentication refresh, rate limits, reconnect, stream resubscribe, order precision, instrument metadata, health endpoints and test coverage.
- **Acceptance spike:** DEMO adapter contract suite including session expiry, rate limit, unsupported order, disconnect and reconciliation.

## 4. Evaluation scorecard

Score each candidate component 0–5 and record evidence:
1. Domain/semantic fit (20%).
2. Correctness and test evidence (20%).
3. Security and supply-chain posture (15%).
4. License and distribution compatibility (15%).
5. Operational complexity and recoverability (10%).
6. Performance under representative load (10%).
7. Extensibility and maintainability (10%).

A score is not approval. Any unresolved license incompatibility, critical security issue, unsafe execution semantic or missing failure-mode evidence is a hard rejection regardless of total score. Record score, reviewer, source commit, files/tests inspected, benchmark, caveats and decision date.

## 5. Initial engineering disposition

| Candidate | Initial disposition | Allowed next action |
|---|---|---|
| NautilusTrader | Pattern reference; no dependency adoption | Inspect Rust kernel, event bus, clock, risk, portfolio, reconciliation and tests at pinned commit; legal review before linking or copying |
| LEAN | Pattern reference; no dependency adoption | Inspect brokerage/transaction/portfolio/reality models and fill simulation; build isolated interface spike if justified |
| Freqtrade | Behavioral reference only pending GPL review | Study callbacks, trade lifecycle, protections and test design; do not copy or link code absent legal approval |
| Hummingbot | Connector/control pattern reference | Inspect connector contracts, order book tracker, API/controller and tests; verify per-repo license and crypto-specific assumptions |

## 6. Source review record

At minimum, every review must record:
- canonical upstream repository and docs URL;
- exact commit SHA/tag and retrieval date;
- source files and test files inspected;
- license file and dependency license report;
- security advisories, CI status, release cadence and maintainer activity;
- reproducible commands and test results;
- benchmark environment and workload;
- architecture mapping to Airbase domain/component;
- adaptation notes, rejected assumptions and ADR reference.

## 7. Initial source register

- NautilusTrader repository: https://github.com/nautechsystems/nautilus_trader
- NautilusTrader architecture: https://nautilustrader.io/docs/latest/concepts/architecture/
- NautilusTrader licensing policy: https://nautilustrader.io/legal/open-source-licensing/
- LEAN repository: https://github.com/QuantConnect/Lean
- LEAN product/architecture overview: https://www.lean.io/
- Freqtrade repository: https://github.com/freqtrade/freqtrade
- Freqtrade bot lifecycle: https://www.freqtrade.io/en/stable/bot-basics/
- Freqtrade strategy/backtest docs: https://www.freqtrade.io/en/stable/backtesting/
- Hummingbot repository: https://github.com/hummingbot/hummingbot
- Hummingbot connector documentation: https://hummingbot.org/docs/

URLs and license labels must be rechecked at the exact version selected for any implementation.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Updates the source review status and links the pinned NautilusTrader RC11 evidence. |
