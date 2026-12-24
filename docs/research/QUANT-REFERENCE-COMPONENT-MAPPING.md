# Quantitative Reference-Engine Component Mapping

**Document ID:** AIRBASE-RESEARCH-QUANT-001  
**Version:** 1.1.0-proposed
**Status:** Preliminary component mapping; NautilusTrader RC11 source review completed; LEAN/Freqtrade/Hummingbot pinned-source/test audits pending  
**Owner:** Quantitative Architecture / Research Engineering  
**Last reviewed:** 2026-12-24  
**Decision:** Pattern references only. No upstream runtime dependency or source adoption approved.

## 1. Evaluation standard

NautilusTrader source-level findings are in [AIR-NT-RE-002](AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md); this matrix remains preliminary for other engines. Evaluate components at immutable upstream commits, not by project reputation or feature lists. Every candidate requires source and corresponding test paths, exact commit/tag, SPDX/license and transitive dependency analysis, security/advisory review, reproducible test commands/results, representative benchmarks, operational dependency/failure map and an ADR. Unknown behavior remains OPEN. A license conflict, critical security issue, unsafe execution semantics or missing recovery evidence is a hard rejection.

## 2. Component mapping

| Airbase capability | NautilusTrader | LEAN | Freqtrade | Hummingbot | Airbase disposition |
|---|---|---|---|---|---|
| Strategy runtime | Strategy/Actor lifecycle, typed subscriptions | QCAlgorithm lifecycle and model interfaces | IStrategy callbacks/config | Strategy/controller/executor | Build versioned isolated SDK; inspect lifecycle, determinism, state restore and sandbox |
| Event kernel/clock | MessageBus, clock, event engine, backtest/live contexts | Time frontier, algorithm manager, feed sequencing | Bot loop/candle scheduling | Clock, event loop, async tasks | Own injected clock and deterministic event kernel |
| Signals/features | DataEngine, aggregators, indicators | Subscription normalization and indicators | DataProvider, informative pairs | OrderBookTracker | Build lineage/freshness-aware feature pipeline |
| Trade intent | Strategy order requests | OrderTicket/submit request | Entry/exit signals | Executor configuration | Immutable canonical TradeIntent; no strategy order mutation API |
| OMS | OrderFactory, ExecutionEngine, cache/reconciliation | OrderTicket, transaction manager | Trade/Order persistence | InFlightOrder, ClientOrderTracker | Own canonical state machine, idempotency and unknown-outcome semantics |
| EMS/adapters | ExecutionClient/venue adapters | Brokerage/transaction handlers | Exchange interface | ConnectorBase and connectors | BrokerPort + isolated EMS; capability evidence and contract tests |
| Risk | RiskEngine/Portfolio | BuyingPower/Margin/Risk models | Protections/stake sizing | Order budgets/strategy controls | Central deterministic Risk Authority and atomic reservations |
| Position/accounting | Portfolio/account state | Portfolio/holdings/cash book | Trade/profit calculations | Position/executor and fee tracking | Broker-reconciled position projection plus separate accounting ledger |
| Backtest/simulation | Backtest engine/simulated venue | Engine, brokerage/fill/reality models | Backtest/dry-run/lookahead analysis | PaperTrade/market simulators | Shared contracts, explicit fidelity, isolated execution models |
| Validation | Strategy tests/replay | Optimization/walk-forward | Hyperopt/lookahead/recursive analysis | Strategy tests | Independent staged validation and leakage controls |
| Execution analytics | Execution reports/events | Order events/statistics | Order/fill/backtest reports | Order/trade updates | Normalize timestamp/quote quality; estimates never replace broker facts |

## 3. Project-specific assessment

### NautilusTrader
- Inspect Rust core/kernel, clock/timer, message bus, data/execution engines, order cache/state, risk, portfolio, reconciliation, backtest/live contexts and corresponding tests.
- Fit: strongest pattern reference for event-driven kernel, explicit trading boundaries, order lifecycle and deterministic replay.
- License: root repository snapshot previously recorded as LGPL-3.0. Exact revision, linking/distribution, modifications and dependency obligations require legal review.
- Security: audit Rust/Python FFI, plugin/strategy execution, serialization, adapters, credentials and dependency advisories.
- Operations: Rust/Python toolchain, native builds, runtime memory/CPU, event/cache persistence and node recovery increase complexity.
- Test evidence: ordering/deduplication, clock determinism, order transitions, partial fills, reconciliation, restart/replay, risk and adapter contracts.
- Disposition: highest-priority reference; reimplement patterns unless formal adoption gates pass.

### QuantConnect LEAN
- Inspect AlgorithmManager, TimeSlice/frontier, SubscriptionManager, TransactionManager, OrderTicket, brokerage models, buying power/margin, portfolio/cash book, fill/slippage/fee models and tests.
- Fit: strong reference for composable model interfaces, brokerage abstraction, asset models and simulation/reality models.
- License: root repository snapshot previously recorded as Apache-2.0; retain notices and review patent/third-party/dependency terms at selected commit.
- Security: inspect algorithm sandbox, Python.NET/runtime isolation, user-code execution, packages and secret/network boundaries.
- Operations: broad C#/Python surface; benchmark memory, event throughput, storage and process startup.
- Test evidence: order lifecycle, buying power, margin, fee/fill, normalization, time frontier and backtest/live parity.
- Disposition: adapt interface patterns only after CFD-specific contract multiplier, financing, margin and broker constraints are verified.

### Freqtrade
- Inspect IStrategy, bot loop, DataProvider, Trade/Order persistence, Exchange interface, stoploss/ROI/protection callbacks, backtesting, lookahead/recursive analysis and tests.
- Fit: medium reference for strategy ergonomics, callback semantics, dry-run and research testing.
- License: root snapshot previously recorded as GPL-3.0; code reuse/linking/derivative distribution blocked pending legal review.
- Security: Python strategy plugins require isolation; inspect exchange credentials, API/UI auth and dependency advisories.
- Operations: simpler Python bot loop but pair/candle-centric and not a portfolio-wide risk authority.
- Test evidence: callback ordering, persistence, stoploss, protections, lookahead, dry-run divergence and exchange failures.
- Disposition: behavioral/test-method reference only; no source reuse. Local protections cannot replace central risk.

### Hummingbot
- Inspect ConnectorBase, exchange/derivative connectors, OrderBookTracker, user-stream tracker, InFlightOrder, ClientOrderTracker, strategy/controller/executor and connector tests.
- Fit: strong reference for connector contracts, order/trade updates and stream recovery.
- License: root snapshot previously recorded as Apache-2.0; verify companion repositories/connectors/dependencies independently.
- Security: inspect auth/session refresh, API key storage, websocket trust, payload validation and package advisories.
- Operations: async connector orchestration and companion packages increase operational/versioning complexity.
- Test evidence: pending-create/open/pending-cancel/partial/filled/failed, duplicate updates, missing IDs, reconnect, stream gaps and order-book sequence.
- Disposition: connector/order-state reference; crypto venue assumptions must not be projected onto CFDs without evidence.

## 4. Cross-engine patterns and anti-patterns

Preserve: explicit strategy lifecycle; injected clock; deterministic event sequencing; separate order update and fill evidence; pending/unknown states; adapter-owned broker semantics; composable fee/slippage/margin/fill models; replay and failure-injection tests.

Reject: treating exchange-centric order books or crypto pairs as universal instruments; assuming candle-close fills represent execution; treating local order/ack as fill; delegating portfolio risk to strategies; assuming one root license covers all companion packages; adopting a whole engine because one subsystem is mature.

## 5. Pinned-source audit record

For every candidate component retain repository URL, exact commit/tag, retrieval date, source and test paths, clean-checkout test commands/results, LICENSE/SPDX, dependency SBOM, security advisory snapshot, workload/hardware/latency/throughput/resource metrics, operational dependencies, failure/recovery semantics, Airbase contract mapping and ADR decision.

No score is assigned until evidence is collected. The root-license observations in the existing source review are snapshots, not legal conclusions. Revalidate exact candidate revisions and all transitive/optional dependencies.

## 6. Airbase safety invariants

Strategies and AI agents cannot reach broker credentials or mutation endpoints. Risk Authority remains the sole exposure authorization authority. Unknown broker outcomes reconcile before retry. Acknowledgement is not a fill; close requested is not flat. Capital.com DEMO and LIVE accounts must never be disabled, deleted, deactivated, closed or have existence/configuration modified by Airbase. Emergency restrictions block Airbase-originated new exposure while preserving existing-position monitoring and reconciliation. Unverified broker behavior remains VERIFY_AGAINST_BROKER_SPEC.

## 7. Status

| Workstream | Status |
|---|---|
| Architecture/component mapping | Documented |
| Root license snapshots | Recorded in existing source review; revalidate selected revision |
| Exact immutable commit pins | OPEN |
| Source and corresponding test inspection | OPEN |
| Clean upstream test execution | OPEN |
| SBOM/security advisory audit | OPEN |
| Representative benchmarks | OPEN |
| Airbase interface spikes | OPEN |
| Adoption | None |


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Updates NautilusTrader source status to RC11 inspected; LEAN/Freqtrade/Hummingbot audits remain pending. |
