# Crude Oil Validation, Acceptance and Rollout Plan

**Document ID:** ATP-OIL-VAL-001 | **Version:** 0.1.0-proposed  
**Status:** Research gates; no deployment or trading authorization

## 1. Validation philosophy

A strategy is not accepted because it has a high historical win rate or a profitable single backtest. It must survive realistic costs, time-ordered out-of-sample testing, walk-forward analysis, parameter perturbation, regime changes, execution stress and independent review.

## 2. Historical dataset gates

- [ ] Verify `OIL_CRUDE` market identity from broker market search/details.
- [ ] Capture official API specification revision and exact historical response fixtures.
- [ ] Establish maximum available lookback for every resolution.
- [ ] Reconcile paginated overlap and detect timestamp gaps/duplicates.
- [ ] Verify timestamp and OHLC price-side semantics.
- [ ] Capture live DEMO quotes and classic OHLC stream with synchronized receive clocks.
- [ ] Measure bid/ask spread by time-of-day and volatility regime.
- [ ] Obtain independently licensed dated WTI futures references for roll analysis.
- [ ] Obtain broker transaction-history evidence for daily premium/cash adjustments.
- [ ] Publish a coverage manifest and unresolved-data register.

## 3. Backtest protocol

1. Use chronological train/validation/test partitions; never random-shuffle time series.
2. Reserve a final untouched holdout and do not tune against it.
3. Apply walk-forward parameter estimation and purged/embargoed boundaries where labels overlap.
4. Include bid/ask execution, spread distributions, latency, slippage, commissions, margin, financing and applicable cash adjustments.
5. Model gaps, session breaks, market closures, rejected orders, partial fills, stop slippage and ambiguous outcomes.
6. Use conservative fill assumptions when only OHLC bars exist; disclose intrabar ambiguity.
7. Compare against simple baselines and a no-trade benchmark.
8. Conduct parameter sensitivity, bootstrap/trade-sequence analysis and regime-specific attribution.
9. Report all strategy variants tested to expose selection bias and multiple testing.
10. Require independent review of data lineage, code, assumptions and results.

## 4. Statistical and economic metrics

For trade returns `r_i`, net expectancy is:

`E[R] = p(win) * avg(win) - p(loss) * avg(loss) - avg(cost)`

Report:
- net expectancy in currency and R-multiples;
- profit factor after all costs;
- maximum drawdown and time under water;
- Sharpe/Sortino with sample-size and serial-correlation caveats;
- tail loss, expected shortfall and worst gap scenario;
- average adverse/favorable excursion;
- spread/slippage/cost-to-gross ratios;
- fill, reject, cancel and unknown-outcome rates;
- turnover, exposure duration and trade frequency;
- performance by session, weekday, volatility regime and event proximity;
- stability across walk-forward folds and parameter perturbations.

Minimum sample sizes and acceptance thresholds must be approved before final holdout evaluation. No universal threshold is asserted in this proposed package.

## 5. Risk and round-trip tests

- quantity rounding and broker minimum/step/max;
- stop-distance and contract-value conversion;
- spread widening and slippage shocks;
- partial fill and partial exit accounting;
- rejected entry, timeout after write, duplicate response and reconciliation;
- stop/target same-bar ambiguity;
- stop gap-through and market closure;
- session cutoff and daylight-saving transition;
- daily loss limit, portfolio drawdown and concurrent reservation race;
- broker cash adjustment and realized P&L reconciliation;
- stale quote, WebSocket disconnect and REST recovery;
- prove no order request is sent when risk authorization is absent/expired;
- prove no blind retry after unknown broker outcome.

## 6. Rollout stages

**Stage 0 — Documentation and contract evidence:** pin broker spec; verify instrument identity and API schemas.  
**Stage 1 — Read-only DEMO discovery:** discover accounts and instrument; account selection remains explicit; no order methods enabled.  
**Stage 2 — Historical/stream data research:** backfill, stream capture, quality manifests and roll/basis analysis.  
**Stage 3 — Offline simulation:** deterministic replay, strategy research and independent validation.  
**Stage 4 — Paper execution:** simulated OMS/EMS round trips and failure injection; no broker orders.  
**Stage 5 — Controlled DEMO execution:** requires separate explicit authorization, completed broker contract tests and existing project release gates.  
**Stage 6 — LIVE consideration:** separate governance decision; this package does not grant LIVE authority.

## 7. Operational controls and invariants

- Research defaults to disabled order submission.
- Strategy activation is versioned and operator-approved.
- Risk limits are centrally owned and cannot be changed by a strategy or AI.
- Account identity is selected by the operator; never auto-select.
- DEMO and LIVE secrets/state are isolated.
- Kill switch/Offline blocks new Airbase exposure but preserves Capital.com account existence and configuration.
- Logs and evidence redact credentials, tokens and personal account data.
- Market calendar, instrument metadata and cost model have explicit version and expiry.

## 8. Definition of done

The crude-oil engine is not implementation-complete until all relevant requirements have code, tests, fixture provenance, CI evidence, monitoring, runbooks and architecture-owner acceptance. A successful research backtest is not permission to trade. A DEMO result is not LIVE approval.
