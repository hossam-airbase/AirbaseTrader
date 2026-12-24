# AIR-NT-RE-002 — NautilusTrader Source-Level Reverse Engineering

**Document ID:** AIR-NT-RE-002  
**Version:** 0.1.0-proposed  
**Status:** Source snapshot pinned; targeted source examination in progress  
**Owner:** Engine Architecture / Rust Engineering  
**Reference repository:** https://github.com/nautechsystems/nautilus_trader  
**Release tag:** `v1.231.0`  
**Tag object SHA:** `d3e1685e979925d7b0ffacd1b3f442547686e18f`  
**Resolved commit SHA:** `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`  
**Release metadata:** Published 2026-08-02; release name labels it Beta, while GitHub metadata marks `prerelease=false`. The tag object reports an unsigned/unverified signature.  
**License evidence:** Source headers identify GNU LGPL v3.0. Legal review remains required before copying, linking, distributing or adapting code.

## 1. Scope and evidence discipline

This report is a pinned source inspection, not a claim that NautilusTrader has been built or its test suite executed in this environment. Source paths below are pinned to the exact commit above. The tree at that commit contains 6,927 entries and is not truncated.

Source-level claims are based on the actual source files and public test paths. Any behavior not inspected in source is marked **INVESTIGATE**. Performance characteristics are not inferred from architecture or benchmarks that were not executed.

## 2. Repository and release pin

The immutable source reference for this review is:

- Repository: `nautechsystems/nautilus_trader`
- Tag: `v1.231.0`
- Resolved source commit: `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`
- Tag object: `d3e1685e979925d7b0ffacd1b3f442547686e18f`
- Tag verification: GitHub tag object reports unsigned/unverified; do not treat tag signature as cryptographic provenance.
- Relevant source revision links use the resolved commit, not a moving branch.

## 3. Component-level source findings

### 3.1 Nautilus Kernel

**Source:** `crates/system/src/kernel.rs`

The Rust `NautilusKernel` composes a shared in-memory cache, clock, portfolio, data engine, risk engine, execution engine, order emulator, trader and message bus. It provides builder/dependency injection points, environment identity, startup/shutdown orchestration, connected-state checks, reset/dispose, state save/load and optional event-store integration.

Observed lifecycle entry points include `start`, `start_async`, `start_trader`, `stop_trader`, `stop_trader_after_start_failure`, `save_trader_state`, `reset`, `dispose`, `start_engines` and `stop_engines`.

**Airbase disposition: ADAPT.** Use composition and explicit lifecycle ownership as a design reference. Do not make Nautilus Kernel the durable application authority: Airbase needs durable risk reservations, broker facts, ledger and audit authority outside process memory. Airbase's runtime should define its own process boundary and account/environment lifecycle.

**Open verification:** inspect full startup ordering, shutdown error propagation, persistence adapter semantics, event-store replay, partial startup cleanup and state restore failure tests.

### 3.2 TradingNode and node builder

**Sources:** `nautilus_trader/live/node.py`, `nautilus_trader/live/node_builder.py`

Python `TradingNode` constructs the Nautilus kernel, creates a builder wired to kernel engines/cache/clock/message bus/portfolio, registers client factories, builds clients, runs asynchronously, stops and disposes. The builder separately registers and constructs data-client and execution-client factories.

**Disposition: ADAPT.** Retain an explicit composition root and adapter factories. Airbase's orchestrator must additionally enforce DEMO/LIVE isolation, environment-scoped credentials and Risk Authority policy before adapter registration or order dispatch.

**Open verification:** inspect complete build/run/start/stop paths, factory failure rollback and live node tests.

### 3.3 Trader, Strategy, Actor and execution algorithm registration

**Sources:** `crates/system/src/trader.rs`, `crates/trading/src/python/strategy.rs`

Rust `Trader` owns registration and lifecycle of actors, strategies and execution algorithms. It exposes separate add/register and start/stop/reset/dispose/clear operations, including Python importable configuration and Python strategy-instance paths. Strategy bindings expose order/position callbacks and lifecycle hooks including start, stop, resume, reset, dispose, degrade, fault, save and load.

**Disposition: ADAPT.** Map Strategy to a strategy execution component and Actor to a supervised event-driven component. Execution algorithms are execution-time orchestration helpers, not an alternative source of risk authority. Airbase must preserve a separately authorized intent and risk decision before an order can be submitted.

**Open verification:** full Actor trait, native Strategy trait, execution algorithm contract, registry behavior, component fault containment, state persistence serialization and tests.

### 3.4 MessageBus

**Source:** `crates/common/src/msgbus/core.rs`

The Rust MessageBus exposes topic routers, endpoint maps, subscriptions, response-handler correlation, stream type filtering, external egress configuration and explicit disposal/close behavior. It is a typed/in-process routing abstraction with optional external streaming/egress mechanisms, not evidence of a durable distributed event log.

**Disposition: ADAPT.** Airbase may use in-process typed dispatch within the engine. Durable business events must cross a transactional outbox/event-ledger boundary; delivery must be idempotent and versioned. Do not equate in-memory publish with durable commit.

**Open verification:** exact dispatch ordering, wildcard/topic semantics, handler failure isolation, external codec guarantees, re-entrancy and concurrency assumptions.

### 3.5 Cache

**Source:** `crates/common/src/cache/mod.rs`

The cache API exposes lookup and query methods for orders, positions, identifiers, open/closed/inflight order categories, position snapshots and PnL helpers. Kernel and engine source hold shared cache handles.

**Disposition: ADAPT.** Airbase requires a rebuildable low-latency projection/cache, but authoritative broker facts and financial history must be persisted independently. Cache loss must be recoverable from durable event/evidence sources and broker reconciliation.

**Open verification:** cache database adapter behavior, cache consistency under event replay, eviction/retention and recovery tests.

### 3.6 Clock and scheduler

**Source:** `crates/common/src/clock.rs`

The `Clock` trait provides timestamp access, alert/timer registration, callback cancellation and reset. The same module contains test-clock functionality, timer validation and callback registry behavior. Kernel receives a clock through a factory/dependency path.

**Disposition: ADAPT.** Airbase should define explicit live and deterministic test/replay clocks, monotonic versus wall-clock semantics, clock source provenance and deadline policy. Broker timestamps and local receive timestamps must remain separate.

**Open verification:** timer ordering for equal timestamps, DST/UTC edge cases, cancellation races, callback errors and scheduler drift.

### 3.7 DataEngine

**Source:** `crates/data/src/engine/mod.rs`

The Rust DataEngine registers message-bus handlers and data clients, supports venue routing/default client selection, start/stop/reset/dispose, client connection status, subscription introspection and command execution. The live Python DataEngine adds separate bounded asyncio queues for commands, requests, responses and data, with queue exception handling and async consumers.

**Disposition: ADAPT.** Retain data/execution separation, explicit client routing and bounded asynchronous ingestion. Airbase must attach source timestamps, receive timestamps, quality/staleness and broker-vs-derived provenance to market data.

**Open verification:** queue overflow policy, backpressure, ordering across queues, reconnect replay and data loss behavior.

### 3.8 ExecutionEngine

**Sources:** `crates/execution/src/engine/mod.rs`, `nautilus_trader/live/execution_engine.py`

The Rust engine registers execution clients and routing, supports OMS type registration, external order claims, client lifecycle, snapshot timers, database flush, and explicit reconciliation methods for execution, order-status, fill and position reports. The live Python engine includes command/event queues, continuous reconciliation loops, inflight-order checks, position consistency, missing-fill queries, order consistency and venue report processing.

**Disposition: ADAPT.** Strong reference for separating client transport from centralized execution event processing and for continuous reconciliation. Airbase must retain its own OMS logical-order aggregate and EMS attempt aggregate: the Nautilus lifecycle is not automatically identical to Airbase's two-aggregate model.

**Open verification:** every execution event handler, cancel/modify race, unknown submission handling, fill correction/void behavior, account/position reconciliation algorithms and adapter-specific tests.

### 3.9 RiskEngine

**Sources:** `crates/risk/src/engine/mod.rs`, `nautilus_trader/live/risk_engine.py`

Rust RiskEngine registers message-bus handlers, executes trading commands, processes order/position events, manages trading state and exposes order submission/modify/list handlers and per-instrument maximum notional configuration. Live Python risk engine has asynchronous command/event queues and exception handlers.

**Disposition: ADAPT.** Adopt the concept of a central deterministic engine-side gate for commands. Do not treat this implementation as satisfying Airbase Risk Authority's required durable, account-wide reservations, cross-strategy exposure, policy versioning, idempotent grants and independent authorization boundary without further evidence.

**Open verification:** complete risk decision algorithm, exact rejection semantics, all command paths and proof that no alternate client path bypasses risk.

### 3.10 Portfolio

**Source:** `crates/portfolio/src/portfolio.rs`

Portfolio subscribes to account/order/position and market data updates and provides realized/unrealized PnL, total PnL, net exposure, equity, mark values, margin values, snapshots and initialization routines. The source includes a bounded snapshot buffer and explicitly recommends long-running live deployments consume snapshots through the message bus rather than relying on that in-memory buffer.

**Disposition: ADAPT.** Reuse calculation patterns only after instrument-specific CFD valuation, currency conversion and broker semantics are reconciled. Durable ledger accounting remains a separate Airbase authority.

**Open verification:** formulas by instrument type, missing price behavior, stale FX handling, hedging/netting semantics, commissions/financing treatment and precision tests.

### 3.11 OrderFactory and instrument model

**Sources:** `crates/common/src/factories/order.rs`, `crates/model/src/instruments/cfd.rs`

OrderFactory creates market, limit, stop, trailing, conditional and bracket/list order structures and generates client IDs. The CFD model carries currency, precision/increment, margin and fee metadata, lot size and min/max quantity fields.

**Disposition: ADAPT.** Treat order factories and typed instrument metadata as useful patterns. Airbase's Capital.com instrument catalog must map broker-specific deal sizing, quote/contract economics, minimum/maximum distance, protection constraints and currency fields without inventing missing metadata.

**Open verification:** order type coverage versus broker support, quantity/price normalization and exact CFD valuation semantics.

### 3.12 Reconciliation

**Source:** `crates/execution/src/reconciliation/mod.rs`; live orchestration in `nautilus_trader/live/execution_engine.py`

The Rust reconciliation module documents pure functions for mass-status fill reconstruction, venue-temporal event generation, order-report reconciliation, fill deduplication, external order status and position quantity/average-price checks. It explicitly states invariants around final position quantity, average price tolerance, PnL preservation and deterministic synthetic IDs for replay deduplication. Live execution code invokes recurring order/position checks and missing-fill reconciliation.

**Disposition: ADAPT.** Adopt reconciliation as a first-class engine subsystem, but Airbase broker facts remain immutable source evidence. Reconciliation must never silently convert unknown broker outcomes into rejection/absence or fabricate broker-confirmed executions. Synthetic inferred events must be explicitly labelled as inferred projections, not broker facts.

**Open verification:** inspect all pure reconciliation functions and tests; evaluate tolerances, partial history windows, synthetic identity collisions, corrections and broker-specific completeness.

### 3.13 Backtesting engine

**Source family:** `crates/backtest/src/engine.rs`, `exchange.rs`, `node.rs`, associated tests and Python bindings.

The pinned tree confirms distinct Rust backtest engine/exchange/node modules, Python bindings and extensive tests, including netting-fill-void scenarios.

**Disposition: INVESTIGATE.** The core paths and tests must be read before any parity or adoption decision. Airbase's backtest acceptance must include broker-specific CFD spreads, financing, slippage, margin and protection behavior.

### 3.14 Rust/Python bindings

**Source evidence:** `crates/trading/src/python/strategy.rs`, Python node/engine modules and `crates/*/src/python` bindings. The pinned tree includes PyO3-facing Rust bindings and Python integration.

**Disposition: ADAPT.** A Rust core with Python strategy/quant interface is structurally plausible. Airbase must define ownership, GIL interaction, thread affinity, object lifetime, serialization, exception translation, cancellation and backpressure explicitly. Do not assume that embedding Python callbacks inside a Rust runtime is equivalent to a separate Python worker process.

**Open verification:** inspect PyO3/maturin configuration, binding feature flags, callback thread rules, GIL release/hold points and build matrix.

## 4. Source paths and test evidence inventory

The following pinned source paths were inspected directly in this pass:

- `crates/system/src/kernel.rs`
- `crates/system/src/trader.rs`
- `nautilus_trader/live/node.py`
- `nautilus_trader/live/node_builder.py`
- `nautilus_trader/live/data_engine.py`
- `nautilus_trader/live/execution_engine.py`
- `nautilus_trader/live/risk_engine.py`
- `crates/common/src/msgbus/core.rs`
- `crates/common/src/cache/mod.rs`
- `crates/common/src/clock.rs`
- `crates/data/src/engine/mod.rs`
- `crates/execution/src/engine/mod.rs`
- `crates/risk/src/engine/mod.rs`
- `crates/portfolio/src/portfolio.rs`
- `crates/common/src/factories/order.rs`
- `crates/execution/src/reconciliation/mod.rs`
- `crates/model/src/instruments/cfd.rs`
- `crates/trading/src/python/strategy.rs`

Relevant test paths located in the pinned tree include:

- `tests/unit_tests/live/test_execution_engine.py`
- `tests/unit_tests/live/test_risk_engine.py`
- `tests/unit_tests/live/test_data_engine.py`
- `tests/integration_tests/live/test_live_reconciliation.py`
- `crates/execution/src/reconciliation/tests.rs`
- `crates/execution/src/reconciliation/proptests.rs`
- `crates/backtest/tests/backtest_engine.rs`
- `crates/backtest/tests/backtest_node.rs`
- `crates/portfolio/tests/portfolio.rs`

These test paths were located, not executed. Their assertions must be read before using them as proof of a specific behavioral guarantee.

## 5. License and reuse disposition

Source headers identify LGPL-3.0. Architecture inspiration and independent interface design are distinct from copying source. Before adopting code or linking a dependency, record the exact component, license obligations, static/dynamic linking implications, modifications, notices, distribution model, transitive dependencies and legal approval. No source code is copied into Airbase by this report.

## 6. Current findings and remaining work

This is a targeted source-level examination, not yet a complete reverse-engineering sign-off. The following remain open:

1. Full source and test examination for Actor, Component lifecycle, execution algorithms, backtesting, instrument/price/quantity precision, cache persistence, event-store replay and transport.
2. Detailed sequence diagrams for submit, modify, cancel, partial fill, correction, restart and reconciliation.
3. Concurrency and thread ownership proof for native and Python paths.
4. Measured performance from repeatable benchmarks on declared hardware.
5. Full licensing and dependency review.
6. Airbase interface-by-interface differential conformance tests.
7. Capital.com-specific mapping, which must be verified separately against official broker documentation.

## 7. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-proposed | 2026-12-25 | Pinned v1.231.0 source commit and recorded targeted source-path analysis; broader inspection remains open. |
