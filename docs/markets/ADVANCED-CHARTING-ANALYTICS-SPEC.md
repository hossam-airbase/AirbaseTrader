# Advanced Charting, Market Analysis and Performance Analytics Specification

**Document ID:** AIRBASE-MKT-CHART-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed engineering baseline  
**Owner:** Market Intelligence / Frontend Analytics Engineering  
**Last reviewed:** 2026-12-24

## 1. Purpose and scope

Specify an advanced day-trading charting and analytical workstation. Charts are synchronized views over canonical market, strategy, execution, position and portfolio data—not independent financial truth. The same event/feature lineage supports live display, history, replay, simulation and backtesting.

## 2. Functional requirements

### 2.1 Charting workstation

Support:
- live/historical series, multiple synchronized timeframes and configurable session boundaries;
- candlestick/OHLC, line, area, bars, Heikin-Ashi and other derived types, clearly labeled;
- volume and market activity only where the data source supplies it; do not imply centralized volume for OTC/CFD instruments;
- multi-chart grids, linked crosshair/time/scroll/zoom, synchronized or independent instruments/timeframes;
- built-in/custom indicators, overlays, drawings, annotations, support/resistance, trendlines, Fibonacci, market structure, volatility and momentum studies;
- strategy signals, candidate entry/exit, submitted orders, acknowledgements, fills, open positions, stop/limit and historical trade overlays;
- chart templates, watchlists, favorites and workspace persistence;
- deterministic replay/simulation with injected clock, pause/step/speed and visible replay state.

### 2.2 Analytics

Provide market regime, volatility, momentum, liquidity and data-quality views; equity curves; realized/unrealized P&L; risk/reward distributions; expectancy; win/loss statistics; attribution; drawdown magnitude/duration; exposure/margin history; concentration/correlation matrices; strategy comparisons; and execution-quality analytics including decision-to-submit, submit-to-ack, ack-to-fill, benchmark slippage, spread, rejects, partial fills, cancel/replace, fees/financing and protection coverage.

Filters include account/environment, strategy/version, instrument, timeframe, session, date range and trade cohort.

## 3. Architecture and bounded contexts

1. **Market Data Gateway:** validated ticks/bars, source metadata, timestamps, sequence and quality.
2. **Bar/Aggregation Service:** deterministic OHLC aggregation and session/calendar policy.
3. **Indicator/Feature Engine:** versioned pure computations over immutable input windows.
4. **Chart Query API:** historical range, latest snapshot, subscriptions, paging and cache policy.
5. **Realtime Fanout:** bounded subscriptions, backpressure, sequence/gap detection and resync.
6. **Annotation/Workspace Service:** user drawings, templates, layouts and permissions.
7. **Trade Overlay Projector:** correlate strategy intents, orders, fills and positions with chart coordinates.
8. **Analytics/Attribution Service:** metrics over authoritative portfolio, trade, risk and execution ledgers.
9. **Replay Service:** deterministic historical playback with injected clock and stable ordering.
10. **Frontend Chart Runtime:** rendering, interaction, viewport and ephemeral local state only.

Chart runtime must not calculate authoritative P&L, risk permission, fill status or account balance. These come from backend read models with provenance.

### 3.1 Data flow

    Broker / licensed market data
       -> Market Data Gateway -> Canonical Event Log
       -> Bars/Aggregations -> Chart Query API
       -> Indicator/Feature Engine -> Chart Query API
    OMS / fills / positions -> Trade Overlay Projector -> Chart Query API
    Portfolio and Risk Ledgers -> Analytics/Attribution -> Analytics Query API
    Canonical Event Log -> Replay Service -> Chart Query API
    Chart UI <-> Workspace / Annotation Service

## 4. Data contracts and provenance

Every market observation/bar includes instrument ID, source/broker, source symbol/epic where applicable, timeframe, event time, receive time, session/calendar version, sequence or gap marker, quality, derivation metadata and schema version. Store UTC; render selected timezone.

Every feature snapshot includes stable indicator ID and semantic version, parameter/config hash, input instrument/timeframe and exact input event/bar range, calculation time, clock mode (live/historical/replay/simulation), warm-up status, missing-data policy, quality and provenance.

Every trade overlay references immutable strategy version, intent ID, order ID, broker order reference, fill IDs, position ID, timestamps and lifecycle state. Distinguish signal, proposed entry, approved intent, submitted, acknowledged, partially filled, filled, cancelled, rejected and unknown. A chart line is not proof of execution.

Every analytics result includes metric definition/version, account/environment, currency/FX convention, time range, data watermark, inclusion/exclusion rules, fee/financing treatment and completeness. Unrealized P&L states mark source and timestamp.

## 5. Computational correctness

- Indicators are deterministic and versioned; identical inputs/configuration/clock yield identical outputs.
- Prevent look-ahead bias: a bar-based signal is unavailable until declared completion/availability. Intrabar calculations are explicitly provisional.
- Warm-up windows and missing bars are explicit; never silently forward-fill across closures or gaps.
- Adjustments/contract rolls apply only when relevant and are versioned. CFD contract/price semantics come from verified adapter metadata, not assumptions.
- Custom indicators execute in resource-limited workers with no broker credentials, filesystem/network access by default, or trading mutation authority.
- Indicator failures/timeouts are isolated; show unavailable/stale/error, not fabricated continuity.
- Alternative chart transforms (e.g. Heikin-Ashi) are display/analysis derivatives; order prices and P&L use canonical tradable prices.
- Support/resistance and market-structure algorithms expose parameters, confidence/heuristics and source window; they are not guaranteed barriers.

## 6. Realtime, replay and performance

Subscriptions are authenticated, scoped and quota-limited. Use bounded queues/backpressure; coalesce display-only updates only where safe. Never discard canonical execution/audit events. Detect sequence gaps and resnapshot/backfill. Reconnect marks panels stale until recovery.

Benchmark separately: ingestion-to-fanout; event-to-bar/indicator snapshot; frame/render latency by panel count/data rate; historical query latency by range/series count; replay determinism/throughput. Record hardware, browser, instruments, event rate, indicator count and p50/p95/p99. Do not promise sub-millisecond rendering or broker feed latency without evidence.

Replay consumes immutable historical events with deterministic clock/order. It is isolated from broker adapters and real execution by construction. Backtest and replay share indicator/strategy semantics to prevent look-ahead and implementation drift.

## 7. Metric definitions

Version and test formulas for realized/unrealized P&L net of declared costs; equity/balance with deposit/withdrawal treatment; peak-to-trough drawdown and recovery duration; risk/reward, expectancy, profit factor and trade duration; gross/net exposure, leverage, margin utilization and concentration; pairwise correlation with stated sampling/frequency/minimum observations/missing-data policy; execution slippage versus named benchmark; fill ratio, rejection/cancel rate and order-to-fill latency.

Comparisons disclose capital base, currency, leverage, fees, financing, date range, universe, coverage and strategy version. Disclose small samples and selection/survivorship bias. Correlation is descriptive, not a diversification guarantee.

## 8. API and event contracts

Proposed API families: GET /market/bars, /market/series, /market/instruments; GET /indicators/catalog; POST /indicators/evaluate (sandboxed/bounded); GET /trades/overlays; GET /portfolio/analytics; GET /execution/quality; POST /replay/sessions and /replay/sessions/{id}/control; GET/PUT /workspaces/{id}; POST /annotations.

Realtime events: MarketTick, BarUpdated, BarFinalized, FeatureSnapshotPublished, DataGapDetected, DataResynchronized, OrderLifecycleChanged, FillConfirmed, PositionProjectionChanged, AnalyticsSnapshotPublished, ReplayClockAdvanced.

Contracts define pagination, subscription lifecycle, schema version, authorization scope, idempotency for mutations, stale markers, quotas and error taxonomy. API names are provisional until aligned with interfaces/API-CONTRACTS.md.

## 9. UI integration

Embed shared chart components in Command Center, Market Intelligence, Live Trading Terminal, ITME, Research/Backtesting, Black Box and Analytics. Modules may select distinct defaults but share canonical instrument/timeframe state.

Support responsive layouts, keyboard navigation, accessible non-color cues, high-contrast states, saved templates, multi-monitor where supported, and safe workspace import/export excluding credentials, permissions, risk policy and LIVE activation grants.

Chart-originated one-click actions follow Trading Mode and Assisted Approval contracts. Crosshair/selection never determines final quantity or risk. Preview exact account, environment, instrument, side, quantity, order type, protection, risk, freshness and source.

## 10. Security and failure modes

Enforce data entitlements and account/environment authorization server-side. Sanitize custom scripts/annotations; prevent XSS, injection and resource exhaustion. Never expose credentials or sensitive account data in URLs, browser storage, logs or exports. Rate-limit subscriptions and history queries; isolate noisy clients.

If feed freshness is unknown, show stale and block chart-originated exposure approvals. If overlays cannot reconcile to OMS/ledger, show divergence and evidence time. If analytics lags, label watermark/completeness. Replay failure preserves checkpoint and never connects replay to live execution. Persist annotations/workspaces separately from authoritative financial ledgers.

## 11. Acceptance and verification

- Golden-vector tests for bars, indicators, regime features, P&L, drawdown, correlation and execution metrics.
- Property tests for determinism, ordering, gap handling, session boundaries and no-look-ahead availability.
- Replay-vs-backtest parity for shared strategy/indicator inputs.
- Load tests document hardware, browsers, chart grids, instruments, event rates and custom-indicator workloads.
- Reconnect/gap/backpressure tests prove resnapshot and stale-state behavior.
- Security tests cover indicator sandbox, XSS, tenant/account isolation and subscription abuse.
- E2E tests cover linked charts, templates, drawings, overlays, replay, analytics filters and accessibility.
- Reconciliation proves displayed order/fill/position overlays match broker-confirmed projections and preserve unknown/divergent states.
- Financial metrics require independently reviewed formulas and fixtures.

## 12. Reverse-engineering evaluation

Inspect specific components, not whole-platform adoption:
- **NautilusTrader:** market data types, aggregation, indicators, clock/replay and portfolio/account projections. Verify license, deterministic behavior, event model, adapter assumptions and tests.
- **LEAN:** consolidators, indicators, history providers, charting/reporting and backtest/live parity. Verify data semantics, memory/performance, .NET interop, license and test coverage.
- **Freqtrade:** candle pipeline, strategy indicators, plotting, backtesting and trade analytics. Evaluate candle-centric assumptions, look-ahead protections, data quality, plotting dependencies and operations.
- **Hummingbot:** market data feeds, candles, executors and telemetry. Evaluate async subscription behavior, connector model, high-frequency updates, dependency/security posture and CFD fit.

For every candidate pin source commit; record SPDX/license/attribution, advisories/dependencies, bounded-context mapping, upstream and Airbase test evidence, representative benchmarks, data semantics, failure handling, maintainability and operational complexity; document adoption/rejection in an ADR. Do not add dependencies merely because upstream has a feature.

## 13. Traceability

Canonical requirements: REQ-CHT-001 through REQ-CHT-012 in SRS. Related: REQ-MKT-*, REQ-AUD-*, REQ-UX-*, REQ-DEP-*, REQ-REP-*, REQ-EXE-*, REQ-ITM-* and market-data, instrument, replay, portfolio-accounting and Command Center specifications.
