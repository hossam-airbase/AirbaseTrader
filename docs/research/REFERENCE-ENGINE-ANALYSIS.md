# Reverse-Engineering Reference Engine Register

**Document ID:** AIR-ENG-REF-001  
**Version:** 1.2.0-proposed  
**Status:** Candidate analysis plan; NautilusTrader RC11 source review recorded; no third-party code is imported.  
**Owner:** Engineering Research / System Architecture  
**Last reviewed:** 2026-12-24

## 1. Method
Airbase is original software. Mature repositories are evidence sources for architecture, state machines, tests and failure handling—not templates to copy. For each candidate: pin commit/tag and license; inspect architecture, dependencies, execution lifecycle, data model, tests, issue/release maturity and security posture; identify the exact pattern; compare against Airbase requirements; record an ADR; implement independently behind Airbase contracts. Any code adoption requires license, attribution, security and supply-chain review.

## 2. Candidate projects

| Project | Learning area | Inspect | Airbase hypothesis / trade-off |
|---|---|---|---|
| NautilusTrader — https://github.com/nautechsystems/nautilus_trader | event-driven runtime, order/position state, adapters, backtest/live parity | event model, execution engine, cache, portfolio, clock, reconciliation, test harness | leading reference for deterministic event runtime; complexity and language integration require spike |
| QuantConnect LEAN — https://github.com/QuantConnect/Lean | algorithm lifecycle, portfolio accounting, transaction processing | order tickets, transaction manager, security models, fees/slippage, history | reference for model extensibility and research/runtime separation; broad framework may not fit CFD semantics |
| Freqtrade — https://github.com/freqtrade/freqtrade | strategy callbacks, protections, dry-run, backtesting | strategy interface, protections, persistence, adapters, tests | learn strategy lifecycle and dry-run operations; crypto/exchange assumptions and callback limits |
| Hummingbot — https://github.com/hummingbot/hummingbot | connectors, executors, strategy controllers, market data | connector lifecycle, order tracking, rate limits, executor boundaries | learn connector isolation and recovery; market-making/exchange semantics are not a risk engine |

## 2.1 Current repository-level license evidence (re-check at pinned revision)

- NautilusTrader root project license at pinned v2.0.0rc11 commit `94490f6e9c61db83253c19a082f45c4ab1079772` is LGPL-3.0-only; optional features and transitive dependencies require separate review. Source-level evidence is in [AIR-NT-RE-002](AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md).
- LEAN repository states Apache-2.0.
- Freqtrade project metadata states GPL-3.0-only.
- Hummingbot repository states Apache-2.0.

These are not legal opinions. Review exact source tree, dependency manifests, optional features, notices, CLA and distribution model before any reuse. See [reverse-engineering implementation plan](REVERSE-ENGINEERING-IMPLEMENTATION-PLAN.md).

## 3. Architectural conclusions to validate
- Airbase owns broker-neutral order and position contracts; adapters are anti-corruption layers.
- Backtest, replay, demo and live share strategy-facing contracts but have isolated execution adapters and permission domains.
- Strategies emit intents; centralized risk and OMS/EMS own financial authority.
- Event time, deterministic clock and replayable inputs are mandatory.
- Position management is portfolio-aware, not confined to strategy callbacks.
- Connector recovery and order tracking are first-class.

These are Airbase decisions to test, not claims that a reference implements them exactly.

## 4. Quantitative methods to evaluate

| Area | Candidate | Validation |
|---|---|---|
| Volatility | ATR, realized volatility, EWMA | gaps, window correctness, regime stability |
| Trend | EMA/SMA slope, ADX, multi-timeframe state | lag, whipsaw and cross-instrument robustness |
| Momentum | RSI, MACD, rate of change | parameter stability and costs |
| Liquidity | spread, quote age, range/volume proxies | broker feed meaning and missing data |
| Regime | trend/volatility state machine; later probabilistic classifier | walk-forward stability and calibration |
| Sizing | stop-distance risk with contract economics and FX conversion | exact CFD payoff, rounding, margin, costs |
| Protection | ATR trailing and swing-based stops | broker stop distance, gaps and modification limits |
| Portfolio risk | gross/net, concentration, correlation clusters, drawdown | covariance instability and stress |
| Allocation | constrained risk budgets; later robust optimization | turnover, uncertainty and correlation shifts |
| Evaluation | walk-forward, purged/embargoed validation, Monte Carlo reshuffle | leakage, survivorship and overfit |

No indicator or strategy is assumed profitable. Net performance includes spread, commissions, financing, slippage, latency, rejected and partial orders.

## 5. Quantitative definitions
Define instrument payoff function PnL(quantity, entry, exit, side, contract_spec, currency); do not assume a universal pip formula. Risk cash = equity × risk fraction. Quantity is the largest valid increment whose modeled stop loss plus stressed costs stays within risk cash and passes margin/portfolio constraints. Portfolio risk also includes correlated exposure, gap risk, currency conversion and common-factor stress.

Metrics must specify sampling and denominator: expectancy/trade, profit factor, max drawdown, time-under-water, Sharpe/Sortino assumptions, turnover, exposure time, tail loss, slippage, fill ratio and rejection rate. Report sample size and uncertainty.

## 6. Work packages
REF-01 NautilusTrader order lifecycle and replay. REF-02 LEAN accounting, fee/slippage and brokerage abstraction. REF-03 Freqtrade strategy lifecycle/protection/dry-run. REF-04 Hummingbot connector/executor recovery. REF-05 license, maintenance, supply chain and test quality. REF-06 adopt/adapt/reject ADRs.

## 7. Gate
No external engine is adopted until a component-level spike proves functional fit, test parity, performance, security and license compatibility. Airbase contracts remain the stable boundary.


## 8. Current primary source links

- NautilusTrader architecture: https://nautilustrader.io/docs/latest/concepts/architecture/
- NautilusTrader overview and backtest/live caveats: https://nautilustrader.io/docs/latest/concepts/overview/
- NautilusTrader source and license: https://github.com/nautechsystems/nautilus_trader
- LEAN repository and license: https://github.com/QuantConnect/Lean
- LEAN security/instrument model example: https://github.com/QuantConnect/Lean/blob/master/Common/Securities/Security.cs
- Freqtrade strategy/backtesting documentation: https://www.freqtrade.io/en/stable/backtesting/
- Freqtrade protection documentation: https://www.freqtrade.io/en/stable/plugins/
- Freqtrade source and license metadata: https://github.com/freqtrade/freqtrade
- Hummingbot connector architecture: https://hummingbot.org/connectors/connectors/architecture/
- Hummingbot source and license: https://github.com/hummingbot/hummingbot

Source links are mutable. A work package must record the exact inspected commit/tag, source file path, line/range or documentation version, retrieval date and findings before implementation begins.
