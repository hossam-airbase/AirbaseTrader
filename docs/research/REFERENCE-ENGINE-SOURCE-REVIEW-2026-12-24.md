# Reference Engine Source Review — 2026-12-24

**Document ID:** AIRBASE-RESEARCH-ENG-002  
**Version:** 1.1.0-proposed
**Status:** Superseded for NautilusTrader by AIR-NT-RE-002 RC11 source audit; other engine pinned-commit/test-suite audit pending  
**Owner:** Engineering Research / System Architecture  
**Last reviewed:** 2026-12-24  
**Decision:** Continue pattern-level reverse engineering. Adopt no upstream runtime dependency or copied source in this review.

## 1. Review method and evidence limits

This is a historical preliminary review and is superseded for NautilusTrader source-level claims by [AIR-NT-RE-002](AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md). This review supplements REFERENCE-ENGINE-EVALUATION.md. It records source files and official documentation inspected during the current review window. Git blob SHAs below identify retrieved LICENSE/source file contents, not repository commit SHAs. A production adoption review must resolve and record an immutable upstream commit/tag, then repeat the source, test, dependency and security inspection at that exact revision.

Evidence classes:
- **Observed:** directly present in the retrieved upstream source or official documentation.
- **Fit hypothesis:** a candidate pattern for Airbase, not yet proven by an implementation spike.
- **Open:** requires exact source commit, test inspection, benchmark, security review or legal review.

## 2. License and source snapshot register

| Project | License file observation | Retrieved LICENSE blob SHA | Initial engineering consequence |
|---|---|---|---|
| NautilusTrader | GNU LGPL v3 text in repository LICENSE | 5550e2db15f239ea8d3cf54bfa3b035eab8d3174 | Linking, modification, distribution and relinking obligations require counsel review; prefer independent pattern implementation unless a formal license plan is approved |
| QuantConnect LEAN | Apache License 2.0 text in repository LICENSE | 6faed93d21a1a9551b11434e87c9000a393d73f2 | Permissive license is not a substitute for notice, patent, attribution, dependency and trademark review |
| Freqtrade | GNU GPL v3 text in develop branch LICENSE | 9cecc1d4669ee8af2ca727a5d8cde10cd8b2d7cc | Treat code reuse/linking as blocked pending legal review; behavior and test methodology may be studied independently |
| Hummingbot | Apache License 2.0 text in repository LICENSE | e998fcfee5d9d1ba105679b6a755d10fa68cdc97 | Check each companion repository and connector separately; do not infer a uniform license across the ecosystem |

These are point-in-time observations of repository LICENSE files. They do not certify the complete dependency tree, optional modules, plugins, generated assets or distribution model. Re-run license scanning at the exact candidate release and preserve SPDX identifiers and notices.

## 3. Component findings

### 3.1 NautilusTrader

**Observed**
- Official architecture documentation describes DDD, event-driven messaging, ports-and-adapters and crash-only design.
- The architecture describes a common kernel with cache, portfolio, engines, trader, clock and messaging shared across backtest, sandbox and live contexts.
- Execution/reconciliation, risk, portfolio and trader responsibilities are explicit components.
- Official overview describes a Rust-native engine with Python control/orchestration and shared strategy/execution semantics across research and live contexts.

**Airbase fit hypotheses**
- Study kernel lifecycle and deterministic event ordering for EngineKernel.
- Study injected clock and common event semantics for backtest/replay parity.
- Study execution reconciliation and explicit order/position state as references for OMS recovery.
- Study portfolio projections as derived state, but retain Airbase's separate broker-reconciliation and accounting authority.

**Risks/open work**
- LGPL v3 obligations and Rust/Python toolchain/FFI complexity.
- A per-node trading kernel is not a replacement for Airbase's enterprise command, IAM, mission and capital governance planes.
- Same strategy code does not eliminate venue, network, persistence, broker or reconciliation divergence.
- Inspect exact source and tests for message ordering, persistence guarantees, crash recovery, duplicate handling and reconciliation before relying on any claimed semantics.

**Disposition:** Highest-priority reference for event kernel, clock, execution lifecycle and reconciliation patterns; no dependency adoption approved.

### 3.2 QuantConnect LEAN

**Observed**
- Official repository identifies Apache-2.0 licensing and a Python/C# algorithmic trading engine.
- Existing Airbase evaluation identifies brokerage abstractions, transaction handling, portfolio models, reality/fill models and algorithm lifecycle as inspection targets.

**Airbase fit hypotheses**
- Study model interfaces and brokerage abstraction for instrument, fee, margin and fill-model boundaries.
- Study transaction/order event handling for asynchronous lifecycle and broker normalization.
- Study simulation assumptions and reality models to improve CFD spread, financing, slippage and gap modeling.

**Risks/open work**
- Apache-2.0 does not remove obligations for notices, patents, third-party dependencies or trademarks.
- Validate CFDs, leverage, financing, guaranteed stops, account currency and Capital.com-specific capabilities; equity/options-centric abstractions may not map directly.
- Inspect source tests and runtime boundaries at a pinned commit before adopting any interface.

**Disposition:** Strong reference for extensible model interfaces and simulation/reality models; no dependency adoption approved.

### 3.3 Freqtrade

**Observed**
- Repository LICENSE inspected from develop branch contains GNU GPL v3 text.
- Official strategy documentation describes callback-based strategy lifecycle and warns that backtest outcomes can diverge from reality.
- Official protections documentation describes trading locks such as stoploss guard, max drawdown, low-profit pairs and cooldown periods, with explicit backtest enablement.

**Airbase fit hypotheses**
- Study strategy callbacks, parameter validation, dry-run semantics, lookahead analysis and test ergonomics.
- Study bounded trading locks as examples of strategy-level circuit controls, but keep portfolio-level risk authority centralized and authoritative.

**Risks/open work**
- GPL v3 presents material code reuse, linking and distribution implications; no copying/linking without legal approval.
- Candle/pair-centric assumptions are not a complete multi-asset CFD portfolio model.
- Strategy-local protections cannot substitute for atomic portfolio reservations, broker reconciliation or account-wide risk controls.

**Disposition:** Behavioral and test-method reference only; no source reuse or dependency adoption approved.

### 3.4 Hummingbot

**Observed**
- Repository LICENSE inspected contains Apache License 2.0 text.
- Official connector documentation describes connector composition around exchange/derivative classes, order-book tracking and user-stream tracking.
- Retrieved in-flight order source models explicit pending-create, open, pending-cancel, canceled, partially-filled, filled and failed states, with separate order and trade updates.

**Airbase fit hypotheses**
- Study connector lifecycle, order-book/user-stream separation and normalized order/trade update records.
- Study connector test harnesses and recovery behavior as references for adapter contract tests.
- Preserve the distinction between order-state update and trade/fill update in Airbase canonical contracts.

**Risks/open work**
- Hummingbot is crypto-oriented; connector semantics, position modes, fee models and order-book assumptions may not map to CFD broker products.
- The Hummingbot ecosystem includes companion repositories; verify license and security independently for every component.
- Inspect how state transitions handle missing exchange IDs, duplicate updates, stream gaps, reconnect and partial fills.

**Disposition:** Strong connector and order-state modeling reference; no dependency adoption approved.

## 4. Airbase implementation implications

The review supports the following independent Airbase design obligations:

1. A deterministic event kernel with explicit clock and ordering contracts.
2. A canonical order state machine that distinguishes command, broker acknowledgement, execution/fill and reconciliation.
3. An adapter port with account/instrument capability evidence and contract tests.
4. A central Risk Authority with atomic reservation; strategy-local protections are secondary signals only.
5. A broker-confirmed position projection and a separate financial accounting ledger.
6. Replay and simulation with explicit assumptions and no implied live equivalence.
7. Worker isolation and a typed TradeIntent interface.
8. A license/security/test evidence record for every upstream pattern considered.

## 5. Required next source-audit work

For each project, create an immutable review manifest containing repository URL, commit SHA, release/tag, retrieval timestamp, LICENSE blob SHA, dependency lock/SBOM, security advisory snapshot and exact inspected file/test paths. Then:

- Inspect event kernel, clock, ordering, state persistence and replay tests.
- Inspect order lifecycle, reconciliation, duplicate/out-of-order events and ambiguous submission handling.
- Inspect risk checks, concurrency guarantees, portfolio accounting and currency/margin models.
- Inspect adapter contract tests, rate limiting, authentication refresh, reconnect and stream-gap recovery.
- Run the relevant upstream test subsets from a clean checkout and record commands/results.
- Benchmark only the components with plausible Airbase fit using an identical representative workload.
- Complete legal review before code reuse, linking or distribution.
- Record each accepted/rejected pattern in an ADR with failure semantics and Airbase acceptance criteria.

## 6. Source register

- NautilusTrader architecture: https://nautilustrader.io/docs/latest/concepts/architecture/
- NautilusTrader overview: https://github.com/nautechsystems/nautilus_trader/blob/develop/docs/concepts/overview.md
- LEAN repository and license: https://github.com/QuantConnect/Lean
- Freqtrade strategy interface: https://github.com/freqtrade/freqtrade/blob/develop/docs/strategy-101.md
- Freqtrade protections: https://github.com/freqtrade/freqtrade/blob/develop/docs/includes/protections.md
- Hummingbot connector architecture: https://hummingbot.org/connectors/connectors/architecture/
- Hummingbot in-flight order model: https://github.com/hummingbot/hummingbot/blob/master/hummingbot/core/data_type/in_flight_order.py

## 7. Review status

| Dimension | Status |
|---|---|
| Initial architecture pattern review | Completed at documentation level |
| License file snapshot | Completed for four root repositories; legal interpretation pending |
| Exact immutable upstream commit pins | Pending |
| Full dependency/SBOM audit | Pending |
| Security advisory and vulnerability review | Pending |
| Relevant upstream tests inspected and executed | Pending |
| Representative benchmarks | Pending |
| Airbase implementation spikes | Pending |
| Adoption decision | None; references only |


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Marks the preliminary review superseded for NautilusTrader by the RC11 source-level report. |
