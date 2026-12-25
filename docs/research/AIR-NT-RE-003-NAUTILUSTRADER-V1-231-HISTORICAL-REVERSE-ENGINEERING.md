# AIR-NT-RE-003 — NautilusTrader v1.231.0 Historical Source-Level Reverse Engineering

**Document ID:** AIR-NT-RE-003  
**Version:** 0.12.0-proposed  
**Status:** Historical pinned v1.231.0 source review; selected test sources inspected and exact-commit upstream CI success verified; no Airbase differential test; retained for release-scoped comparison  
**Owner:** Engine Architecture / Rust Engineering  
**Reference repository:** https://github.com/nautechsystems/nautilus_trader  
**Release tag:** `v1.231.0`  
**Tag object SHA:** `d3e1685e979925d7b0ffacd1b3f442547686e18f`  
**Resolved commit SHA:** `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`  
**Release metadata:** Published 2026-08-02; release name labels it Beta, while GitHub metadata marks `prerelease=false`. The tag object reports an unsigned/unverified signature.  
**License evidence:** Source headers identify GNU LGPL v3.0. Legal review remains required before copying, linking, distributing or adapting code.

## 1. Scope and evidence discipline

This report is a pinned source inspection; the audit did not directly build or execute the test suite. Exact-commit upstream CI history was later verified and is recorded in Section 32. Source paths below are pinned to the exact commit above. The tree at that commit contains 6,927 entries and is not truncated.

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


## 8. Second-pass source verification — runtime semantics and test inspection

**Review status:** Expanded source inspection completed for the paths listed below. This audit did not directly build or execute NautilusTrader tests; exact-commit upstream CI results are recorded in Section 32. All findings are pinned to commit `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`.

### 8.1 Kernel composition, lifecycle and replay mode

**Sources:** `crates/system/src/kernel.rs`, `crates/system/src/event_store.rs`, `crates/event_store/src/lib.rs`.

The Rust `NautilusKernel` directly composes shared handles for Cache, Clock, Portfolio, DataEngine, RiskEngine, ExecutionEngine, OrderEmulator, Trader and MessageBus. The handles in the inspected kernel include `Rc<RefCell<...>>`; this is single-threaded shared ownership/interior mutability, not evidence that these objects are generally safe for concurrent cross-thread access.

The kernel supports injected dependencies, optional cache database backing, optional event-store factory, state load/save configuration, start/stop/reset/dispose and run identity. The event-store abstraction exposes open, snapshot anchoring, seal, replay configuration and halted-state queries.

**Critical replay distinction:** the kernel's configured event-store replay path restores cache state, opens a child run and explicitly skips engine startup, clients, trader startup and live reconciliation. That mode is an inspection/reconstruction path, not proof that a live runtime has safely resumed broker execution. Airbase startup must separately reconcile current broker orders, executions, positions, account and protection before allowing new exposure.

The `nautilus-event-store` crate describes an embedded append-only event store with cache snapshots and tail replay. It is useful evidence architecture, but it is not interchangeable with Airbase's transactional PostgreSQL authority, financial double-entry ledger, broker raw-evidence store or external backup/retention policy. The kernel documentation states that retention enforcement is performed by a separate supervisor, outside the kernel boot path.

**Disposition: ADAPT.** Separate run capture/replay from broker recovery; persist Airbase risk reservations, OMS/EMS aggregates and financial postings in Airbase-owned durable stores. Require a post-restore broker reconciliation barrier before live dispatch.

### 8.2 MessageBus routing and delivery semantics

**Source:** `crates/common/src/msgbus/core.rs`.

The Rust bus has separate typed routing and Any-based routing structures. Typed routing uses type-specific routers/handlers; Any-based routing uses dynamic handlers and downcasting. The source explicitly warns that publishers and subscribers must use matching APIs: mixing the two routing paths can silently lose messages. The bus supports in-process routing, endpoint correlation and configurable external egress; these features do not establish transactional durability or exactly-once delivery.

The source file includes a benchmark table comparing typed and Any dispatch. These are upstream-reported benchmark results in source comments; this audit did not execute those benchmarks and does not treat them as independently reproduced performance evidence.

**Disposition: ADAPT.** Airbase's event contract must make the routing family explicit, test publisher/subscriber symmetry, and prohibit silent fallback. Cross-process publication must use durable outbox/inbox semantics and idempotent consumers. Add a negative contract test that intentionally mismatches routing APIs and proves the mismatch is detected at registration or compile time.

### 8.3 Live queueing, backpressure and exception behavior

**Sources:** `nautilus_trader/live/enqueue.py`, `nautilus_trader/live/data_engine.py`, `nautilus_trader/live/execution_engine.py`, `nautilus_trader/live/risk_engine.py`.

The live Python engines create bounded `asyncio.Queue` instances from configured queue size. `ThrottledEnqueuer.enqueue` uses `put_nowait` when capacity is available; when full it schedules an asynchronous `queue.put` task and emits throttled warnings. Pending put tasks are tracked and can be cancelled during shutdown. Thus the queue is bounded, but producers can accumulate pending asynchronous enqueue tasks outside the queue's own capacity. The queue capacity alone is not a complete bound on total buffered work or memory.

The RiskEngine and ExecutionEngine queue-processing exception handlers log and either initiate system shutdown or call `os._exit(1)`, according to configuration. Upstream unit tests cover queue saturation, task shutdown and the graceful-shutdown/immediate-exit branches. This is a deliberate fail-stop policy; it must not be copied without Airbase-specific supervisory and recovery design.

A source-level documentation inconsistency was observed: some live-engine method docstrings describe blocking behavior at capacity, while the shared enqueuer implementation schedules asynchronous `put` tasks and returns. The actual helper implementation and tests, not the method prose alone, define the behavior at this revision.

**Disposition: ADAPT.** Airbase must specify a bound for queued messages plus pending producers, per-message durability class, overload behavior, deadline/expiry, cancellation semantics, shutdown drain policy, queue-age alarms and loss accounting. Risk, execution, broker facts and audit evidence cannot be dropped. Market data may be coalesced only under an explicit data-quality contract.

### 8.4 RiskEngine scope and authority

**Sources:** `crates/risk/src/engine/mod.rs`, `nautilus_trader/live/risk_engine.py`, `tests/unit_tests/live/test_risk_engine.py`.

The Rust RiskEngine is a centralized command gate for trading commands and includes order validation, portfolio/balance checks, trading state and configured constraints such as per-instrument maximum notional. The live Python implementation adds bounded command/event queues and exception-driven fail-stop behavior. Its cache parameter is exposed as a read-only facade in the live implementation.

The inspected interface and implementation do not establish Airbase's required durable, account/portfolio-wide atomic reservation protocol across concurrent independent producers, immutable policy grants bound to the exact normalized request, or a durable audit/ledger authority. Those are Airbase requirements and must remain in Risk Authority.

The upstream unit tests include queue saturation, position-opening handling, trailing-stop risk validation and configured exception behavior. Test files were inspected; none were executed in this assignment.

**Disposition: ADAPT.** Reuse validation concepts and event filtering only after modeling their exact semantics. Do not designate Nautilus RiskEngine as a drop-in replacement for Airbase Risk Authority.

### 8.5 ExecutionEngine, order/position ownership and reconciliation

**Sources:** `crates/execution/src/engine/mod.rs`, `nautilus_trader/live/execution_engine.py`, `crates/execution/src/reconciliation/mod.rs`.

NautilusTrader ExecutionEngine is a broad execution coordinator. The inspected Rust engine handles trading commands, order events, execution reports, order reconciliation, position creation/updates, timers and external-order handling. It therefore spans some responsibilities Airbase intentionally distributes between OMS, EMS, Position Management and Reconciliation.

The live Python execution engine maintains command/event queues, startup and continuous reconciliation tasks, report endpoints, recent-fill deduplication state and special handling for netting/hedging position discrepancies. Reconciliation is a substantive runtime subsystem, not simply a one-time startup query.

The reconciliation module exports functions for order reports, fill reports, external order status, position reports, mass-status windows and position checks. The implementation can construct inferred fill/order events to repair local state. Inferred events are useful reconstruction artifacts, but they must not be mislabeled as raw broker-confirmed facts.

**Disposition: ADAPT.** Preserve the Airbase OMS Order / EMS ExecutionAttempt boundary. Model broker-confirmed facts, inferred reconstruction, internal projections and corrections as distinct provenance classes. Airbase reconciliation must retain raw report payloads and evidence references and must not turn a local inferred event into an external broker fact.

### 8.6 Cache and Portfolio

**Sources:** `crates/common/src/cache/mod.rs`, `crates/portfolio/src/portfolio.rs`, `crates/trading/src/strategy/api.rs`, `crates/portfolio/tests/portfolio.rs`.

Cache is an in-memory market/execution data store with optional persistent backing. The source includes read-only cache facades and cache APIs, and the kernel shares cache handles with engines and components. Portfolio maintains in-memory account, balance, margin, net-position, PnL and snapshot state, including price/FX staleness tracking and snapshot processing metadata.

The strategy API exposes a portfolio facade with methods for balances, initial/maintenance margins, realized/unrealized PnL, net exposure, equity and snapshots. These are read/query capabilities, not an Airbase financial ledger.

**Disposition: ADAPT.** Airbase can use similar fast projections and query facades, but its durable accounting entries, broker facts, risk reservations and audit history must remain separately authoritative and replayable.

### 8.7 Clock, Component and Actor lifecycle

**Sources:** `crates/common/src/clock.rs`, `crates/common/src/component.rs`, `crates/common/src/actor/data_actor.rs`, `crates/common/src/actor/tests.rs`.

The Clock trait exposes timestamp access, named time alerts, repeating timers, callback cancellation, timer introspection and reset. Re-registering an existing timer name cancels/replaces the existing timer; past-alert behavior is explicitly controlled by an allow-past flag. Airbase must separately define wall-clock, monotonic clock and replay logical time.

The Component trait uses explicit states and triggers and provides lifecycle operations including initialize, start, stop, resume, degrade, fault, reset and dispose. Lifecycle hooks return errors; the transition is not automatically completed when a hook fails. Actor interfaces provide data/time/order/position callbacks, registration with Trader, and save/load hooks. The actor tests cover facade access, registration, clock/cache APIs and lifecycle behavior.

**Disposition: ADAPT.** Adopt explicit lifecycle contracts and testable transitions, but define Airbase component-specific state machines, startup compensation, supervision, time domains and failure policy. Do not assume Nautilus actor lifecycle is equivalent to Airbase strategy-worker lifecycle or deployment lifecycle.

### 8.8 OrderFactory, Price/Quantity and CFD model

**Sources:** `crates/common/src/factories/order.rs`, `crates/model/src/types/price.rs`, `crates/model/src/types/quantity.rs`, `crates/model/src/instruments/cfd.rs`.

OrderFactory generates client order/list identifiers and constructs multiple order types, including market, limit, stop, trailing and conditional variants. It validates order construction but does not provide Airbase's broker capability evidence, Risk Authority reservation or adapter authorization.

Price and Quantity are precision-bearing types with raw scaled representations, checked constructors, decimal conversion and explicit rounding behavior. The inspected decimal constructors document banker's rounding (round half to even). Some constructors accept `f64`; therefore, Airbase must not treat every conversion path as safe for financial inputs. Broker wire decimals must be parsed and validated without lossy binary floating-point round trips, with instrument increments and rounding policy explicit.

The CFD model carries quote currency, price/size precision, initial and maintenance margin, fees and minimum/maximum quantity/notional constraints. It is a typed instrument model, not a complete Capital.com product contract or proof of every CFD payoff/financing convention.

**Disposition: ADAPT.** Use precision-bearing types and checked constructors as references; define Airbase decimal parsing, tick/step validation, currency and payoff metadata independently and bind them to versioned broker capability evidence.

### 8.9 Strategy and execution algorithms

**Sources:** `crates/trading/src/strategy/api.rs`, `crates/trading/src/algorithm/core.rs`, `nautilus_trader/execution/algorithm.pyx`, `crates/system/src/trader.rs`.

The strategy API provides an OrderApi capable of constructing market, limit, stop, trailing and bracket orders, and a PortfolioApi with read/query methods. Trader registers and manages strategies, actors and execution algorithms. ExecutionAlgorithmCore tracks child/spawned client order IDs, per-parent spawn sequences, pending spawn reductions and subscribed strategies; the algorithm receives a read-only portfolio facade.

**Compatibility implication:** NautilusTrader strategy order APIs are more execution-adjacent than Airbase's required intent-only Strategy SDK. Airbase must not expose a direct broker/order-dispatch capability to strategy or AI workers. An Airbase adapter may translate approved intents into Nautilus-style order objects only behind Risk Authority and OMS/EMS.

Execution algorithms are subordinate execution coordinators; they do not become a new risk authority. Parent/child quantity aggregation and cancellation/restart behavior require explicit tests.

**Disposition: ADAPT.** Reuse lifecycle and child-order coordination concepts with strict parent authorization, cumulative quantity caps and child order provenance.

### 8.10 Backtesting and simulation

**Source:** `crates/backtest/src/engine.rs`; tests: `crates/backtest/tests/backtest_engine.rs`.

BacktestEngine constructs a kernel and simulated venues, accepts instruments and market data, registers actors/strategies/execution algorithms, runs with virtual time and simulated execution/fill models, and drains deferred data/trading command queues as part of the run loop. Tests exercise actor/strategy registration and selected lifecycle and snapshot scenarios.

This provides strong reference material for deterministic orchestration and strategy runtime reuse, but it does not establish CFD-specific parity for Capital.com spreads, financing, guaranteed stops, margin close-out, broker rejections, market gaps or account hedging rules.

**Disposition: ADAPT.** Airbase's backtest acceptance must include the Capital.com CFD contract model and declared execution-cost assumptions; no generic engine parity claim is sufficient.

### 8.11 Differential test evidence inventory (inspected, not executed)

| Test source | What the test file covers at this revision | Execution status |
|---|---|---|
| `tests/unit_tests/live/test_execution_engine.py` | Queue capacity, execution reports, order status, pending cancel/update, queue exception handling | Inspected only |
| `tests/unit_tests/live/test_risk_engine.py` | Queue capacity, risk validation, trailing-stop checks, fail-stop exception handling | Inspected only |
| `tests/unit_tests/live/test_data_engine.py` | Bounded data/command/request/response queues, task lifecycle, exception handling | Inspected only |
| `tests/integration_tests/live/test_live_reconciliation.py` | Missed fills, external orders, state discrepancy, multiple fills, in-flight timeout, concurrent order reconciliation | Inspected only |
| `crates/execution/src/reconciliation/tests.rs` | Fill aggregation, partial close, close/flip, position match and reconciliation price calculations | Inspected only |
| `crates/backtest/tests/backtest_engine.rs` | Backtest actor/strategy registration, event-driven strategy scenarios and snapshots | Inspected only |
| `crates/portfolio/tests/portfolio.rs` | Portfolio balances, positions, PnL, margin and account calculations | Inspected only |
| `crates/common/src/actor/tests.rs` | Actor registration, lifecycle and cache/clock facade behavior | Inspected only |
| `crates/trading/src/strategy/api.rs` embedded tests | OrderApi order construction and PortfolioApi query behavior | Inspected only |
| `crates/trading/src/algorithm/core.rs` embedded tests | Execution algorithm child-order ID sequencing and tracking | Inspected only |

### 8.12 Source-level decision summary

| Area | Disposition | Reason |
|---|---|---|
| Kernel composition and lifecycle | ADAPT | Useful dependency composition; different durable authority and live-recovery requirements |
| MessageBus | ADAPT | Typed routing and endpoint patterns useful; separate routing paths and no durable commit guarantee |
| Cache/Portfolio | ADAPT | Useful in-memory projections; not Airbase ledger or broker truth |
| Clock/Component/Actor | ADAPT | Explicit lifecycle/time primitives; Airbase requires own supervised state machines |
| Data/Execution engines | ADAPT | Event processing and reconciliation patterns useful; Airbase ownership boundaries differ |
| RiskEngine | ADAPT, not drop-in | No evidence of Airbase-grade durable atomic reservation semantics |
| Strategy OrderApi | REJECT as an Airbase worker-facing capability | Airbase workers must emit intents, not own order dispatch |
| Execution algorithms | ADAPT | Parent/child execution coordination under unchanged authorization envelope |
| BacktestingEngine | ADAPT | Strong runtime pattern; CFD and broker execution model differences remain |
| Price/Quantity/CFD models | ADAPT | Precision-aware types useful; broker metadata and decimal wire policy remain Airbase-owned |
| Embedded event store | ADAPT | Replay/evidence reference, not Airbase financial ledger or broker recovery authority |

## 9. Revision history

| Version | Date | Change |
|---|---|---|
| 0.2.0-proposed | 2026-12-25 | Added second-pass source inspection for runtime queues, replay semantics, reconciliation, actor lifecycle, financial types and test-source coverage; no upstream tests executed. |


## 14. Additional source and upstream test-source verification

**Evidence boundary:** The following test files were fetched from the same pinned commit. Their declarations and assertions were inspected as source. This audit did not directly run Rust/Python test commands; exact-commit upstream CI results are recorded in Section 32. Individual test assertions are not independently certified by this source review.

| Pinned test source | Inspected coverage | Airbase relevance / limitation |
|---|---|---|
| `python/tests/unit/test_live_node.py` | Importable actor/strategy/controller/execution-algorithm configuration; cache/portfolio inspection; poll lifecycle; start/stop/dispose; invalid lifecycle operations; cleanup after strategy-start failure; registration validation | Supports review of node composition, lifecycle and partial-start cleanup. Does not prove Airbase DEMO/LIVE isolation or broker safety. |
| `tests/unit_tests/live/test_execution_engine.py` | Queue saturation/blocking behavior; order/fill/position reports; mass status; inflight order resolution; graceful-shutdown versus process-exit exception policies; reconciliation; position discrepancy tolerance; overfill handling | Confirms these behaviors have explicit upstream unit-test cases. Queue test names alone do not quantify total pending producer-task memory. |
| `tests/unit_tests/live/test_risk_engine.py` | Queue saturation; command/event exception policies; lifecycle; trailing-stop risk handling and supported offset validation | Confirms selected live risk-engine failure and order validation paths are represented in upstream tests. Does not provide Airbase's account-wide durable reservation semantics. |
| `crates/live/tests/node.rs` | Environment validation; client connect/readiness timeouts; start/stop/dispose; resource cleanup; startup reconciliation; mass-status failure; continuous report reconciliation; concurrent instrument updates; strategy-start failure | Strong source evidence for lifecycle and startup reconciliation behavior. Tests are upstream design evidence only; Airbase must implement independent broker recovery and reconciliation barriers. |
| `crates/risk/tests/risk_engine.rs` | Price/quantity precision; notional and balance limits; reduce-only constraints; rate limits; halted/reducing states; invalid instrument/order conditions; order modify/list validation | Shows broad upstream risk validation coverage. It does not establish equivalence to Airbase policy, cross-strategy reservations or CFD broker-specific margin/protection rules. |

### 14.1 Source/test evidence interpretation

1. The Python live-node tests explicitly cover start/stop/dispose and resource cleanup after selected failures. This supports lifecycle adaptation, not a claim that every startup failure path is safe.
2. The live ExecutionEngine and RiskEngine tests explicitly exercise queue saturation and configurable exception handling. Their test names and source assertions must be read with the corresponding queue implementation; they do not imply a hard bound on queued plus pending producer tasks.
3. The Rust live-node tests explicitly exercise connection/readiness timeouts, partial startup cleanup, mass-status failure and report reconciliation scheduling. Airbase still requires its own broker-state barrier before enabling exposure.
4. The Rust RiskEngine tests cover numerous per-order validation conditions. Airbase's centralized Risk Authority has additional durable reservation, account-wide aggregation, policy-versioning and authorization-token requirements.
5. An upstream test passing would prove only the tested upstream revision and fixture. It would not prove Airbase conformance. No upstream test command was run directly by this review; exact-commit upstream CI is recorded in Section 32.

### 14.2 Remaining source verification

| Area | Current evidence | Remaining work | Status |
|---|---|---|---|
| TradingNode / builder | Python source and Python/Rust live-node tests inspected | Complete factory failure and all lifecycle paths; verify config secret/environment handling | PARTIAL |
| Trader / Strategy / Actor | Rust Trader source and Python strategy binding source inspected | Complete ownership, thread/task affinity, fault/degrade semantics and permission boundary mapping | PARTIAL |
| OrderFactory | Rust source inspected | Complete order-type coverage, precision and broker capability validation mapping | PARTIAL |
| Execution algorithms | Python Cython source inspected | Verify child-order lifecycle, parent authorization inheritance, restart/cancel and aggregate exposure semantics | PARTIAL |
| MessageBus | Prior source inspection recorded | Re-open pinned Rust/Python implementations and exact tests for typed/Any routing, topic matching, handler errors and ordering | PARTIAL |
| Queue/backpressure | Live queue source and live engine tests inspected | Quantify queued plus pending producer task behavior; cancellation, shutdown and memory bounds | PARTIAL |
| Persistence/event store | Prior source inspection recorded | Verify transaction boundaries, event ordering, replay cursor semantics, corruption and restore failures | PARTIAL |
| Rust/Python bindings | Source paths identified | Verify GIL, ownership, thread affinity, panic/error translation, callback cancellation and object lifetime | INVESTIGATE |
| Streaming/transport | Source paths identified | Verify framing, auth, schema evolution, reconnect, duplicate delivery and backpressure | INVESTIGATE |
| Runtime monitoring | Source paths identified | Verify health/readiness semantics, failure escalation and telemetry loss behavior | INVESTIGATE |
| Instrument/financial objects | Prior source inspection recorded | Complete exact Decimal conversion/rounding tests and CFD instrument edge cases | PARTIAL |
| Reconciliation | Rust live-node tests and Python execution tests inspected | Inspect complete report aggregation, synthetic event provenance, duplicate/late/corrected facts | PARTIAL |

### 14.3 Required Airbase differential tests

The compatibility document's NT-COMP-001 through NT-COMP-010 remain proposed Airbase test requirements. None is marked passed. The upstream test-source review informs test design but cannot substitute for Airbase implementation-level tests.

## 15. Revision history

| Version | Date | Change |
|---|---|---|
| 0.2.0-proposed | 2026-12-25 | Corrected document metadata and added pinned upstream test-source inspection evidence, explicit non-execution boundary and remaining verification matrix. |


## 16. Deep verification addendum — node lifecycle, queue backpressure and algorithm ownership

**Pinned source:** NautilusTrader v1.231.0 resolved commit `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`. All paths and line numbers below refer to this exact source revision. Source/test inspection only; no upstream test command was executed.

### 16.1 Correct queue source path

The live enqueuer implementation is `nautilus_trader/live/enqueue.py`, not `nautilus_trader/live/queue.py`. Any earlier reference to `live/queue.py` is a path error and must not be used as source evidence.

| Source | Lines | Observed behavior | Airbase consequence |
|---|---:|---|---|
| `nautilus_trader/live/enqueue.py` | 24–57 | `ThrottledEnqueuer` stores a weak set of pending asyncio tasks; queue capacity is exposed from the underlying queue | Queue size is not a complete measure of all in-flight pending producer work. |
| Same | 95–126 | If queue appears to have capacity, schedules thread-safe callback; if full, creates task for `queue.put(msg)`; callback path also creates async put if queue fills between check and callback | Bounded `asyncio.Queue` does not imply a strict total work/memory bound. A sustained producer-over-consumer rate can accumulate waiting put tasks. |
| Same | 128–146 | Provides `cancel_pending_tasks()`; callback logs task exceptions | Cancellation is a separate explicit operation; exception logging is not durable message recovery. |
| `nautilus_trader/live/execution_engine.py` | 147–179, 465–482 | Command and event queues each use configured maxsize and separate enqueuers | Both queues need end-to-end pending-work accounting and explicit drain/cancel semantics. |
| `nautilus_trader/live/risk_engine.py` | 83–99, 192–208 | Risk command/event queues use same enqueuer pattern | Risk command admission must have a stricter bounded backlog and deterministic overload response. |
| `nautilus_trader/live/data_engine.py` | 254–257, 394–397 | DataEngine explicitly calls `cancel_pending_tasks()` for its four enqueuers during shutdown paths | Do not generalize this cleanup behavior to ExecutionEngine or RiskEngine. |

**Important correction:** Source search at the pinned commit found explicit `cancel_pending_tasks()` calls in DataEngine, but no corresponding calls in the inspected ExecutionEngine or RiskEngine source. Their pending-put tasks are therefore not shown to be explicitly cancelled through this method on those paths. Further lifecycle review is required before claiming cleanup completeness.

### 16.2 Upstream queue tests — exact limits of evidence

| Test source | Lines | What the assertions establish | What they do not establish |
|---|---:|---|---|
| `tests/unit_tests/live/test_enqueue.py` | 63–105 | Message is enqueued when capacity exists; when full, a second enqueue does not immediately exceed queue maxsize | Does not assert pending-task count bound, total memory bound, eventual delivery after a consumer drains, fairness, cancellation or shutdown loss policy. |
| `tests/unit_tests/live/test_execution_engine.py` | 205–269 and 271 onward | Engine queue saturation tests show queue size reaches configured capacity and command/event processing has not yet consumed the test messages | Do not prove an upper bound on waiting producer tasks or recovery behavior after overload. |
| `tests/unit_tests/live/test_risk_engine.py` | 153–248 | Risk command/event queue saturation tests exercise configured queue capacity | Do not prove aggregate risk-admission backpressure or a bounded pending producer population. |

The earlier shorthand “queue capacity is bounded” must be interpreted narrowly: the *resident asyncio queue* is bounded. The full producer-to-consumer pipeline is not proven bounded by these tests.

### 16.3 Failure and shutdown semantics

- `nautilus_trader/live/execution_engine.py` lines 486–555: command/event loops catch per-message exceptions and delegate to `_handle_queue_exception`. With `graceful_shutdown_on_exception=True`, they request system shutdown; with it disabled, source calls `os._exit(1)`.
- `nautilus_trader/live/risk_engine.py` lines 218–303: same configurable graceful-shutdown versus immediate process-exit policy is present for RiskEngine queue handling.
- `tests/unit_tests/live/test_execution_engine.py` lines 596–710 and `tests/unit_tests/live/test_risk_engine.py` lines 341–467: tests mock the shutdown callback or `os._exit` and assert invocation. These are unit-level policy tests, not proof of broker-state recovery or safe process termination in a real deployment.
- Queue loop finalizers log if messages remain after stopping; logging the residual queue is not equivalent to persisting, replaying or reconciling those messages.

**Airbase requirement:** An engine exception or process exit must trigger a platform-level state transition that blocks new exposure, preserves existing broker-account lifecycle, persists diagnostic evidence, recovers broker truth and reconciles open orders/positions/protection before trading permission can be reconsidered.

### 16.4 TradingNode lifecycle and startup barrier

| Source | Lines | Observed behavior | Compatibility conclusion |
|---|---:|---|---|
| `nautilus_trader/live/node.py` | 272–280 | Client build is one-time; data and execution clients are built before start | Airbase must validate all adapter/client registrations and environment bindings before opening sessions. |
| Same | 283–336 | `run()` either schedules `run_async()` on an already-running loop or runs it to completion; runtime exceptions are logged and optionally re-raised | An asynchronous task can outlive a synchronous caller; Airbase needs explicit lifecycle ownership and observable completion. |
| Same | 338–379 | `run_async()` requires clients built, starts kernel, then gathers engine queue tasks; optional external message streaming is another task | Node running status alone is not sufficient readiness evidence. |
| Same | 381–407 | Stop delegates to kernel asynchronous stop | Stop request and completed stop are distinct states. |
| Same | 409–487 | Dispose waits for stop with timeout, cancels external streaming, disposes kernel/executor and stops/closes loop; catches selected cancellation/runtime exceptions | Disposal is a resource lifecycle operation, not broker account deactivation and not proof that remote positions are flat. |
| `nautilus_trader/live/node_builder.py` | 143–263 | Builds data/execution clients from registered factories/config and routes by default/venue | Routing/factory configuration is not equivalent to a verified broker capability contract. |

### 16.5 Trader component startup and execution-algorithm restoration

- `crates/system/src/trader.rs` lines 1134–1335: Trader starts actors, then strategies, then execution algorithms. Execution-algorithm subscriptions are restored before the algorithm starts; selected failures trigger subscription cleanup/rollback.
- Same, lines 1344–1510: stop-after-start-failure attempts cleanup of actors, algorithms and strategies and aggregates errors; disposal deregisters strategy and algorithm endpoints and clears component registries.
- `nautilus_trader/execution/algorithm.pyx` lines 300–375: algorithm command dispatch accepts submit order, submit order list and cancel order; it checks algorithm identity and processes through algorithm callbacks. Strategy order events and position events are subscribed by strategy ID.
- Same, lines 1137 onward: public strategy/algorithm order submission methods exist. This is a material authority mismatch with Airbase's intent-only strategy contract.

**Airbase adapter constraint:** NautilusTrader Strategy/ExecutionAlgorithm objects must not be exposed directly to untrusted strategy workers. Any adopted algorithm runtime must emit a typed intent or bounded execution proposal into Airbase's Risk Authority and OMS/EMS boundary. Parent/child order lineage, authorization inheritance, aggregate exposure reservation, cancellation and restart semantics require differential tests.

### 16.6 Startup reconciliation test interpretation

- `crates/live/tests/node.rs` lines 1532–1705: tests cover hung data/execution connect and readiness timeouts, asserting failed start/run, stopped node state and disconnect attempts.
- Same, lines 2179–2235: test verifies strategy-start failure causes partial-start stop and later resource disposal.
- Same, lines 2407–2515: tests cover mass-status errors and startup reconciliation timeout, with node returning to stopped state and client disconnect attempted.
- Same, lines 2554 onward and 2651 onward: tests cover continuous report reconciliation scheduling and serialization, plus timeouts and deferred instrument updates.

These tests support the claim that the pinned upstream implementation has explicit startup and continuous reconciliation machinery. They do **not** prove Airbase's stronger readiness gate: authoritative broker account/order/execution/position/protection snapshots reconciled against durable Airbase state, unresolved ambiguity blocking new exposure, and all broker accounts remaining intact.

### 16.7 New Airbase differential verification requirements

| Test ID | Required scenario | Required assertion |
|---|---|---|
| NT-COMP-011 | Saturate risk/execution queue and producer backlog | Total resident + pending work is bounded; overload produces explicit backpressure/denial and no silent loss. |
| NT-COMP-012 | Stop/kill with pending producer tasks | All pending tasks are deterministically drained, cancelled or durably handed off; no unobserved task exception or silent command loss. |
| NT-COMP-013 | Queue handler fatal exception / process restart | New exposure remains blocked; broker state reconciliation precedes readiness; existing broker accounts are untouched. |
| NT-COMP-014 | Partial node/client/strategy startup failure | All opened sessions and owned resources are cleaned up; state transition and evidence are durable; remote account lifecycle is unchanged. |
| NT-COMP-015 | Execution algorithm creates child orders | Every child order is linked to parent intent and covered by the same or explicitly re-authorized aggregate Risk reservation. |
| NT-COMP-016 | Strategy algorithm restart and subscription restoration | No duplicate subscriptions, duplicate dispatch, orphan child orders or authority bypass after restart. |
| NT-COMP-017 | Readiness after mass-status timeout/error | Node may be operational for diagnosis but cannot receive exposure-increasing permission until Airbase reconciliation barrier passes. |

All NT-COMP-011 through NT-COMP-017 are **proposed, not passed**. Existing NT-COMP-001 through NT-COMP-010 also remain proposed. No upstream or Airbase test execution is claimed.

## 17. Revision history

| Version | Date | Change |
|---|---|---|
| 0.3.0-proposed | 2026-12-25 | Added exact pinned-source line references for TradingNode, Trader, execution algorithms, queue backpressure, exception handling and upstream test limits; corrected live enqueuer path to `enqueue.py`. |


## 18. Deep verification addendum — message bus, Python callbacks and event-store replay

**Pinned source:** `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`. Line numbers refer to this exact revision. Tests were inspected as source; the audit did not run a test suite directly. Exact-commit upstream CI is recorded in Section 32.

### 18.1 MessageBus routing contract and silent mismatch risk

| Source | Lines | Observed behavior | Airbase impact |
|---|---:|---|---|
| `crates/common/src/msgbus/core.rs` | 65–85 | Source explicitly documents separate typed routing (`publish_quote`/typed routers) and Any-based routing (`publish_any`/topic map); mismatched publisher/subscriber APIs cause silent message loss | A typed contract registry and runtime registration validation are required; topic names alone do not prove subscriber compatibility. |
| `crates/common/src/msgbus/typed_router.rs` | 171–305 | Typed router supports subscriptions, unsubscribe, priority-ordered publish and matching handler routing | Airbase should specify delivery order and duplicate registration semantics at the domain event boundary. |
| `crates/common/src/msgbus/core.rs` | 472–486, 630–708 | Streaming payload types, endpoint/topic inspection and close/dispose APIs are explicit | External streaming eligibility and internal event routing must be separate allowlisted contracts. |

### 18.2 Python callback boundary

- `crates/common/src/python/msgbus.rs` lines 230–275: Python callback wrapper derives handler identity from `repr(callable)`; it attaches to Python runtime when invoking callback; callback exceptions are logged.
- Same, lines 310–370: Python MessageBus construction registers a Rust thread-local MessageBus and stores optional serializer/backing/config state.
- `python/tests/unit/test_msgbus.py` lines 33–380: Python tests cover endpoint registration/deregistration, topic subscriptions, wildcard matching, duplicate subscriptions, priority, request/response correlation, streaming type registration and disposal.

**Airbase implication:** Python callback invocation, exception handling, object identity and thread-local bus registration are runtime-boundary concerns. Verify GIL/interpreter behavior, callback reentrancy, thread affinity, Python object lifetime and cancellation on shutdown before using Python callbacks in a safety-critical path. Logging a callback exception is not a durable failure/retry protocol.

### 18.3 Event-store writer durability and replay boundary

| Source | Lines | Observed behavior | Airbase interpretation |
|---|---:|---|---|
| `crates/event_store/src/writer/mod.rs` | 20–25 | Writer thread batches append operations; high-watermark advances only on durable acknowledgement; backend disk/corruption failures invoke a halt callback | Useful durability/backpressure pattern, but this event store is not automatically Airbase's financial ledger or transactional domain database. |
| Same | 51–76, 244–305 | Default writer configuration uses bounded batch entries/latency; submit and high-watermark APIs are explicit | Airbase needs explicit durability latency, channel capacity, halt and backpressure contracts for each event class. |
| `crates/event_store/src/backend/redb.rs` | 802–845 | Sequence-key consistency is checked; backend uses immediate transaction durability in the shown write helper | Review storage backend failure and corruption semantics before any adoption; durable event append is not atomic with external broker mutation. |
| `crates/event_store/src/replay.rs` | 619–670 | Cache snapshot restore hook runs before tail replay; replay mutates cache directly and does not publish to live message bus | Cache restoration is a local projection recovery path, not live broker reconciliation. |
| Same | 802–860 | Sealed event-store replay source open/validation functions are explicit | Replay source lifecycle and sealed-run requirements must be kept distinct from active live runtime startup. |

### 18.4 Upstream tests inspected

| Test source | Lines | Coverage inspected | Evidence limitation |
|---|---:|---|---|
| `crates/common/src/msgbus/typed_router.rs` | 398–750 | Typed routing, ordering, wildcard matching, unsubscribe, duplicate subscriptions, match-cache invalidation | Source tests inspected, not executed; not Airbase event-schema or service-auth tests. |
| `crates/common/src/msgbus/core.rs` | 863–1176 and 1257–1383 | Core MessageBus lifecycle, streaming type registration, response handlers and Any-route ordering | Does not prove typed/Any producer-consumer registry enforcement at Airbase runtime. |
| `python/tests/unit/test_msgbus.py` | 33–380 | Python bus endpoint, topic, wildcard, priority, request-response and disposal behavior | Does not establish GIL/interpreter safety or production callback latency/failure policy. |
| `crates/event_store/src/writer/mod.rs` | 1026–1175 | Submit/close durability, snapshot anchor flush, batch size threshold and stalled-writer halt behavior | Does not prove database/ledger/broker cross-system atomicity or Airbase recovery. |
| `crates/event_store/src/replay.rs` | 2832–2910, 3972–4136 | Snapshot-before-tail, anchor watermark, no bus publication, sealed-run restore and snapshot hash mismatch tests | Does not prove live account/order/position reconciliation or Airbase financial posting recovery. |

### 18.5 Additional Airbase differential tests

| Test ID | Required scenario | Required assertion |
|---|---|---|
| NT-COMP-018 | Typed publisher with Any subscriber and inverse mismatch | Contract registration fails at startup or publish is explicitly rejected/telemetrized; no silent event loss. |
| NT-COMP-019 | Python callback exception/reentrancy and shutdown | Callback failure cannot corrupt risk/OMS state; callback lifecycle and error evidence are deterministic. |
| NT-COMP-020 | Event writer stall, disk-full and corruption | Durable high-watermark never advances on failed append; new exposure blocks on evidence-store failure; recovery is explicit. |
| NT-COMP-021 | Snapshot + event-tail replay | Snapshot hash and anchor are validated; replay is idempotent, ordered, side-effect-free and does not invoke broker adapter. |
| NT-COMP-022 | Live restart after successful local replay | Broker accounts/orders/executions/positions/protection are independently reconciled before exposure permission; cache replay alone never grants readiness. |

NT-COMP-018 through NT-COMP-022 are proposed, not passed. The upstream source and test evidence expands the reverse-engineering baseline but does not complete Rust/Python FFI, persistence, transport, runtime monitoring or Airbase conformance.

## 19. Revision history

| Version | Date | Change |
|---|---|---|
| 0.4.0-proposed | 2026-12-25 | Added pinned MessageBus routing, Python callback boundary, event-store durability/replay source and test-source analysis; added NT-COMP-018 through NT-COMP-022. |


## 20. Financial value types and CFD instrument validation

**Pinned source:** NautilusTrader v1.231.0 commit `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`. Source/test inspection only.

| Source | Lines | Observed behavior | Airbase decision constraint |
|---|---:|---|---|
| `crates/model/src/types/price.rs` | 191–221, 440–512 | Price has float constructors with explicit precision checks and Decimal constructors `from_decimal_dp`/`from_decimal`; Decimal conversion uses integer mantissa/exponent scaling and banker's rounding | Do not ingress broker prices through binary float. Define explicit broker tick rounding policy; banker's rounding is not automatically suitable for conservative order pricing. |
| Same | 1142–1187 | Tests cover exact Decimal preservation, half-even rounding (1.005→1.00; 1.015→1.02) and inferred precision | Upstream test source demonstrates rounding semantics; Airbase must independently test its chosen rounding per price/order field. |
| `crates/model/src/types/quantity.rs` | 158–204, 450–507 | Float constructors exist; Decimal constructors validate non-negative quantities, fixed precision and raw range, with banker's rounding at requested precision | Airbase must validate broker min/max/step after conversion and use conservative direction-aware quantity rounding; do not assume upstream semantics match broker increment policy. |
| Same | 1356–1457 | Tests cover Decimal preservation, half-even rounding, inferred precision, excessive scale and negative quantity rejection | Test declarations inspected only; no execution claimed. |
| `crates/model/src/types/money.rs` | 180–200, 423–480 | Money has float constructors but also Decimal parsing/construction; currency precision governs scaling and range validation | Use exact decimal string parsing for broker monetary values; preserve currency precision and avoid float ingress. |
| Same | 1251–1280 | Tests cover exact USD precision and half-even rounding | Airbase ledger rounding must be separately specified by currency, posting type and accounting policy. |
| `crates/model/src/instruments/cfd.rs` | 55–80, 130–175, 397–457 | CFD model carries price/size precision, price/size increments, lot size, notional bounds, margin and fee fields; constructor validates precision/increment consistency and positive increments/lot size | Useful CFD metadata pattern. It does not establish Capital.com CFD fields, margin semantics, stop/protection rules or account eligibility. |
| Same | 483–535, 557–599 | Tests cover CFD trait accessors, price-precision mismatch, non-positive lot size, serialization and builder consistency | Test source inspected; not executed. |

**Correction to compatibility interpretation:** NautilusTrader's precision-aware types are useful reference patterns, but their default Decimal half-even rounding is not a broker contract. Airbase must define explicit rounding by semantic field: e.g. quantity down to step when preserving a risk ceiling; buy limit price and sell limit price direction rules; stop/protection rounding based on whether rounding increases or decreases worst-case loss; and accounting currency rounding under approved policy. Every conversion must retain the original broker decimal string and normalized value provenance where auditability requires it.

### New differential requirement

| Test ID | Required scenario | Required assertion |
|---|---|---|
| NT-COMP-023 | CFD price/quantity/money decimal conversion at tick, step, half-even and range boundaries | Airbase uses exact decimal ingress, explicit field-specific rounding, post-rounding min/max/step validation and preserves broker raw-value provenance; no binary float changes financial intent. |

NT-COMP-023 is proposed, not passed. NautilusTrader source and test inspection does not prove Capital.com CFD compatibility.


## 21. Additional verification — kernel state persistence, replay lifecycle and event-store integrity

**Pinned source:** `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`. The following source and test declarations/assertions were inspected; no tests were run.

### 21.1 Kernel lifecycle and state persistence

- `crates/system/src/kernel.rs` lines 565–626: kernel startup handles event-store configuration/snapshot anchoring and collects registered components before starting.
- Same, lines 654–775: async start, trader start, stop, stop-after-start-failure, final stop and state save are distinct operations.
- Same, lines 830–929: dispose, engine start/stop, and data/execution client connect/disconnect are separate lifecycle methods.
- `crates/system/src/kernel.rs` tests lines 1185–1468 cover persistence ordering, load/save callback failures, partial startup stop/save behavior and persistence error aggregation.
- `crates/event_store/tests/lifecycle.rs` lines 434–522 cover restoring a parent cache snapshot and replaying a tail, including replay without a recovered parent.
- Same, lines 628–700: configured replay does not start execution clients and requires cache state loading.
- Same, lines 754–929: configured replay overrides recovered parent, missing/quarantined run and restore failure do not open a new run.
- Same, lines 1021–1129: injected cache database restoration and database-load error paths are covered.

**Interpretation:** NautilusTrader explicitly separates configured event-store replay from live execution client startup. This is strong evidence for keeping replay and live runtime startup separate; it is not evidence that replay itself performs current broker reconciliation.

### 21.2 Event-store writer, verifier and retention

| Source/test | Lines | Inspected behavior | Airbase consequence |
|---|---:|---|---|
| `crates/event_store/tests/writer.rs` | 202–385 | Durable file append, high-watermark only after backend acknowledgement, halt rather than drop when backend stalls past channel capacity | Define durable acknowledgement and explicit fail-stop behavior for Airbase financial/audit evidence. |
| Same | 438–603 | Committed entries remain scannable after close; batch flush/high-watermark; payload/hash round-trip; drop without close does not seal | Writer close/seal lifecycle is part of evidence completeness; unsealed runs require explicit recovery handling. |
| `crates/event_store/src/verifier/mod.rs` | 120–221, 289–395 | Verifier scans sequence range, validates hashes/sequence/index/snapshot anchors and returns structured findings; corruption is not treated as clean | Airbase needs explicit audit-store integrity verification and a fail-closed policy on missing/corrupt financial evidence. |
| `crates/event_store/tests/verifier.rs` | 232–820 | Clean run, hash mismatch, truncated/corrupt entry, sequence swap, invalid snapshot anchor, gaps and verifier binary outcomes | Test sources cover corruption detection; they do not prove external backup immutability or restore to a separate site. |
| `crates/event_store/src/retention.rs` | 16–25, 89–162, 191–221 | Non-destructive retention planning for sealed runs; snapshot anchor validity influences reclaim candidates | Retention planning is not deletion authorization; Airbase retention must include regulatory/business holds and immutable financial/audit evidence. |
| `crates/event_store/tests/retention.rs` | 33–195 | Full/bounded/snapshot-anchored retention modes, running-run exclusion, corrupt anchor handling and known-good restore point preservation | Airbase must define retention policy, approval and restore drills independently. |

### 21.3 Source review status after this pass

| Area | Status | Remaining evidence |
|---|---|---|
| MessageBus typed/Any routing | SOURCE REVIEWED | Full publisher/subscriber registration inventory and runtime conformance tests |
| Python callback boundary | PARTIAL SOURCE REVIEWED | PyO3 version/ABI matrix, interpreter/GIL behavior, reentrancy, object lifetime, thread affinity and shutdown tests |
| Event-store writer/replay/verifier | SOURCE AND TEST SOURCES REVIEWED | Execute upstream tests; verify external backup/restore, corruption recovery and Airbase transactional integration |
| Kernel lifecycle | SOURCE AND TEST SOURCES REVIEWED | Complete lifecycle path review, async cancellation, client connect/disconnect fault injection |
| Streaming/transport | PARTIAL | External message bus codec, transport framing/auth, heartbeat, reconnect, duplicate delivery and slow-consumer handling |
| Runtime monitoring | OPEN | Health/readiness, telemetry backpressure/loss, metrics cardinality and alert failure paths |
| Persistence adapters | PARTIAL | Cache DB adapters, transaction boundaries, migration, backup and restore semantics |
| Legal/license | OPEN | Independent LGPL and transitive dependency/license review |

### 21.4 New differential tests

| Test ID | Required scenario | Required assertion |
|---|---|---|
| NT-COMP-024 | Configured replay followed by live startup | Replay never starts broker execution clients or grants trading readiness; explicit broker reconciliation barrier is mandatory before exposure. |
| NT-COMP-025 | Event-store corruption, sequence gap, invalid snapshot anchor and retention planning | Integrity verifier reports corruption/gaps; Airbase blocks exposure and preserves evidence; retention cannot reclaim the only valid restore point or protected financial/audit records. |

NT-COMP-024 and NT-COMP-025 are proposed, not passed. Source and test-source review is materially expanded but not complete: streaming/transport, runtime monitoring, persistence adapter semantics, FFI and legal review remain open.

## 22. Revision history

| Version | Date | Change |
|---|---|---|
| 0.6.0-proposed | 2026-12-25 | Added kernel state persistence/replay lifecycle, event-store writer/verifier/retention and lifecycle/corruption test-source analysis; added NT-COMP-024 and NT-COMP-025. |


## 23. External streaming and Redis transport — backpressure and replay caveats

**Pinned source:** NautilusTrader v1.231.0 commit `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`. Source and inline unit/integration test inspection by this audit; exact-commit upstream CI results are recorded in Section 32.

| Source | Lines | Observed behavior | Airbase consequence |
|---|---:|---|---|
| `crates/infrastructure/src/redis/msgbus.rs` | 16–28 | Module documentation explicitly states outbound messages use an unbounded Tokio MPSC channel and background publisher | External egress backlog can grow without a channel-level upper bound. Airbase must bound queued bytes/messages and define overload behavior. |
| Same | 257–305 | Publisher channel is created with `unbounded_channel`; optional inbound stream channel is bounded at 100,000 messages; background tasks are spawned for publish, stream and heartbeat | A bounded inbound channel does not bound outbound backlog or total transport memory. |
| Same | 335–345 | Publish sends to the unbounded channel; send failure is logged | Logging send failure is not a durable delivery acknowledgement. |
| Same | 417–525 | Publisher buffers messages and flushes to Redis; channel closure drains buffer before exit | Buffer flush is transport delivery behavior, not atomic coupling with the originating domain transaction. |
| Same | 620–650 | Stream reader initializes its read IDs from current wall-clock milliseconds when it starts | Restart begins from current time, not a durable per-consumer cursor; earlier unconsumed stream entries are not automatically replayed by this path. |
| Same | 660–681 | For each returned stream item, local last ID is updated before awaiting send into bounded channel | A process crash after local cursor advancement but before durable downstream handling can lose replay position; no durable consumer checkpoint is shown here. |
| Same | 700–780 | Retryable Redis read errors reconnect with configured exponential delay and maximum delay | Reconnect is implemented, but reconnect alone does not provide durable exactly-once/at-least-once application delivery. |
| `crates/common/src/msgbus/external/mod.rs` | 43–95 | External forwarding serializes allowed messages and publishes to backing; serialization failures are logged and dropped | External egress is an optional projection/transport, not a durable event ledger. Explicitly classify which message types may be dropped. |
| Same | 98–110 | Inbound messages are decoded by payload type/encoding and republished under suppression guard to prevent echo loops | Ingress requires allowlisted type registration and schema compatibility; unsupported payloads are skipped. |

### Upstream Redis test-source coverage

The Redis message bus implementation contains inline tests in the same pinned source file, `crates/infrastructure/src/redis/msgbus.rs`:

| Test | Lines | Coverage inspected | Limit |
|---|---:|---|---|
| `test_stream_messages_skips_preexisting_entries` | 1462–1517 | Explicitly seeds an old entry and asserts the reader receives only a later live entry | Confirms current-start/no-backlog behavior; does not establish durable consumer replay. |
| `test_two_live_nodes_publish_and_ingest_external_redis_stream` | 1748–1912 | Two live nodes publish and ingest registered external types; unregistered type is not republished internally | Does not prove lossless delivery during process restart or queue overload. |
| `test_stream_messages_multiple_streams` | 1913–1973 | Independent cursor behavior for multiple streams | No durable cross-restart cursor evidence. |
| `test_stream_messages_interleaved_at_different_rates` | 1974–2050 | Interleaved stream IDs across streams | Does not prove durable exactly-once processing. |
| `test_close` / `test_heartbeat_task` | 2051–2100 | Shutdown completion and heartbeat publication | Does not prove outbound unbounded queue memory limits. |

These test declarations and assertions were inspected; they were not executed. The source test explicitly validates that pre-existing messages are skipped on startup, so Airbase must not adopt this as the recovery behavior for state-affecting events.

### Airbase implications

1. Do not use an unbounded producer queue for a transport that can carry state-affecting events. Bound by both message count and bytes, and define event-class-specific overload policy.
2. Persist producer/outbox sequence and consumer cursor independently of process memory; a Redis stream's existence does not establish a recoverable Airbase event contract.
3. Choose and test delivery semantics explicitly: at-least-once with idempotent consumer, or another documented model. Exactly-once across broker, database and Redis is not assumed.
4. Never use external message-bus delivery as the authoritative broker execution fact or financial posting. Preserve raw broker response and reconciliation evidence separately.
5. On reconnect, replay from durable cursor and deduplicate by immutable event identity; do not initialize from current wall-clock for critical state-affecting streams.
6. Serialization/unsupported-payload drops must be counted, alerted and auditable where the event class is material.

### New differential tests

| Test ID | Required scenario | Required assertion |
|---|---|---|
| NT-COMP-026 | External publisher backlog under Redis outage/slow consumer | Outbound transport backlog is bounded by count and bytes; overload is explicit; durable outbox retains required events. |
| NT-COMP-027 | Redis stream reader restart/crash between cursor advancement and downstream commit | Consumer resumes from durable cursor with idempotent replay; no silent event loss or unbounded duplicate effects. |

NT-COMP-026 and NT-COMP-027 are proposed, not passed. This source review materially clarifies the transport limitations but does not complete all streaming protocol, deployment security, telemetry or failure-mode verification.

## 24. Revision history

| Version | Date | Change |
|---|---|---|
| 0.7.0-proposed | 2026-12-25 | Added pinned Redis external streaming/backpressure/reconnect analysis, noted dedicated test coverage gap and added NT-COMP-026/027. |


## 24. PyO3 / Python runtime boundary — pinned dependency evidence

| Source | Lines | Observed behavior | Remaining verification |
|---|---:|---|---|
| `Cargo.toml` | 202–211 | Workspace uses PyO3 0.29.0 with chrono/hashbrown/indexmap/macros/multiple-pymethods/rust_decimal/serde features | Confirm extension build matrix and interpreter ABI compatibility for supported deployment targets. |
| `crates/common/Cargo.toml` | 25–39, 109–111 | Python and extension-module features are optional and activate PyO3, async runtime and stub generation | Feature combinations and build artifacts require reproducible CI matrix. |
| `pyproject.toml` | 10–25 | Python classifiers include 3.12, 3.13, 3.14; requires Python >=3.12,<3.15 | Verify wheels/interpreter combinations and runtime test matrix, not just metadata. |
| `crates/common/src/python/msgbus.rs` | 221–275 | `PyCallableHandler` owns `Py<PyAny>`, uses `Python::attach` to invoke callback, and logs callback exceptions | Verify GIL/interpreter attachment, object finalization, reentrancy and callback shutdown under multithreaded runtime. |
| Same | 310–370, 650–670 | PyMessageBus registers a thread-local Rust bus; dispose clears bus state and closes optional backing | Verify no stale thread-local state, interpreter teardown hazards or close deadlocks. |

The repository configuration does not by itself prove Airbase's intended Python runtime architecture. Keep FFI/process isolation OPEN until ABI, callback, cancellation, thread-affinity, memory ownership and crash-isolation behavior are validated against Airbase's selected stack.

## 25. Revision history

| Version | Date | Change |
|---|---|---|
| 0.8.0-proposed | 2026-12-25 | Corrected Redis test coverage statement with inline test-source evidence; added PyO3 0.29/Python 3.12–3.14 dependency and callback-boundary verification. |


## 26. Runtime metrics, component readiness and clock/thread-affinity semantics

**Pinned source:** NautilusTrader v1.231.0 commit `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`. Source and inline test-source inspection only.

| Source | Lines | Observed behavior | Airbase consequence |
|---|---:|---|---|
| `crates/live/src/node/metrics.rs` | 26–70, 195–273, 317–365 | Live runner exposes per-channel dispatch counters, queue depths, last-dispatch times, busy/elapsed time and deltas; snapshot values reset when LiveNode::run enters steady state | These are runner diagnostics, not full service health/readiness, broker reconciliation or durable audit telemetry. Airbase must not equate metrics availability with permission to trade. |
| Same | 404–580 | Inline tests cover default snapshots, saturating deltas, zero-window utilization, channel counters, reset and queue depth from receiver lengths | Tests cover metric arithmetic; they do not prove metrics export/retention, alert delivery, telemetry loss handling or SLO compliance. |
| `crates/common/src/component.rs` | 19–90, 108–235 | Generic component states distinguish ready, running, stopped, degraded, faulted and disposed; lifecycle hooks perform state transitions and log hook errors | Component state is not an application-wide safety decision. Airbase readiness must be an aggregate of broker truth, risk, audit, IAM and recovery barriers. |
| Same | 744–807 | Inline tests cover borrow tracking, lifecycle borrow release and release on panic | These tests do not prove process-level isolation or financial safety under faults. |
| `crates/common/src/live/clock.rs` | 35–50, 132–160, 202–255 | LiveClock uses real-time system clock, unique monotonically increasing timestamps, thread-local runtime state and must remain on originating thread | Airbase must explicitly model event time, wall clock and monotonic duration; do not move clock-bound objects across threads. |
| Same | 369–540 | Inline tests cover timer replacement, callback persistence, reset cancellation, expiry and failed timer setup preserving existing timer | Timer unit tests do not establish cross-process deterministic replay or clock drift/step resilience. |
| `crates/common/src/cache/database.rs` | 55–175 | CacheDatabaseAdapter offers flush/close/load APIs for cached currencies, instruments, accounts, orders, positions and component state | This is cache persistence, not authoritative financial ledger storage or broker truth. Rebuild/reconcile external state independently. |

### 26.1 Monitoring and readiness boundary

NautilusTrader's runner metrics provide useful low-level observability primitives, but the inspected sources do not establish a complete application readiness contract that combines:

- Broker account/session health and authoritative account/order/execution/position/protection reconciliation.
- Durable risk reservation and policy version health.
- OMS/EMS queue/backlog and unknown-outcome resolution.
- Audit/event-store durability and integrity.
- Clock drift, market-data freshness and source sequence health.
- IAM policy availability and operator activation state.

Airbase should expose separate liveness, process readiness, domain readiness and trading authorization. A process can be alive and diagnostically ready while remaining prohibited from increasing exposure.

### 26.2 New differential tests

| Test ID | Required scenario | Required assertion |
|---|---|---|
| NT-COMP-029 | Metrics exporter unavailable or runner metrics reset during active operation | Observability loss is surfaced; trading authorization follows explicit risk policy and cannot be inferred from metrics reset/success. Critical audit evidence remains durable. |
| NT-COMP-030 | Clock object accessed from non-originating thread / wall-clock step | Thread-affinity violations are detected; wall-clock and monotonic time remain distinct; timers/replay do not create duplicate or reordered financial events. |

NT-COMP-029 and NT-COMP-030 are proposed, not passed. Full runtime monitoring, telemetry delivery, clock drift and process isolation verification remain open.

## 27. Revision history

| Version | Date | Change |
|---|---|---|
| 0.9.0-proposed | 2026-12-25 | Added live runner metrics, component lifecycle, cache persistence and LiveClock thread-affinity source/test review; added NT-COMP-029/030. |


## 28. Live queue shutdown verification — pending enqueuer tasks

**Pinned source:** NautilusTrader v1.231.0 commit 27a8e54e7ac3c57d6cbf8891f0283dfbaee97317.

### 28.1 Observed implementation

- `nautilus_trader/live/enqueue.py` lines 24–57: ThrottledEnqueuer stores pending asyncio put tasks in a WeakSet.
- Same, lines 100–125: when queue reaches maxsize, enqueue creates a task for queue.put(msg), adds a completion callback and records the task.
- Same, lines 128–143: cancel_pending_tasks() exists and its docstring says it should be called during shutdown to prevent pending-task destruction warnings.
- `nautilus_trader/live/execution_engine.py` lines 436–455: kill() calls stop(), then cancels the command/event queue consumer tasks. The inspected ExecutionEngine file has no call to cancel_pending_tasks().
- `nautilus_trader/live/risk_engine.py` lines 159–175: kill() follows the same consumer-task cancellation pattern. The inspected RiskEngine file has no call to cancel_pending_tasks().
- Same engine files, lines 162–175 (ExecutionEngine) and 86–99 (RiskEngine): each engine owns separate command/event ThrottledEnqueuer instances.

**Interpretation boundary:** This is a source-level observation in the two engine files, not proof that no external owner ever invokes the method. However, the engine-local shutdown path does not visibly drain/cancel the pending producer tasks even though the enqueuer exposes a shutdown cancellation method. This must be resolved by complete call-site review and an explicit test.

### 28.2 Upstream queue tests inspected

- `tests/unit_tests/live/test_execution_engine.py` lines 205–270 and 271–338 test bounded queue saturation and asynchronous blocking for command/event queues.
- `tests/unit_tests/live/test_risk_engine.py` lines 153–199 and 200–248 test the corresponding risk queue saturation paths.
- `tests/unit_tests/live/test_execution_engine.py` lines 350–368 and `tests/unit_tests/live/test_risk_engine.py` lines 257–275 test kill with empty queues and kill with messages already on queues.
- These tests do not establish that a large number of pending producer tasks are cancelled/drained when the consumer is killed. Test source inspected; no execution claimed.

### 28.3 Airbase requirement

**NT-COMP-031 — pending queue producer lifecycle:** Saturate command/event queues, create multiple pending enqueue tasks, then stop, kill, cancel and restart the engine. Assert all producer tasks are accounted for (drained, cancelled or durably handed off), task exceptions are observed, queue and pending-task memory remain bounded, and no command/event is silently lost or duplicated.

NT-COMP-031 is proposed, not passed. Airbase must not copy the queue design without an explicit bounded backlog and shutdown ownership contract.


## 29. ExecutionAlgorithm command authority and child-order lifecycle

**Pinned source:** NautilusTrader v1.231.0 commit 27a8e54e7ac3c57d6cbf8891f0283dfbaee97317.

### 29.1 Source behavior inspected

- `nautilus_trader/execution/algorithm.pyx` lines 150–200: registration binds an execution algorithm to a Trader, registers a MessageBus endpoint named by algorithm ID and resets spawn tracking.
- Same, lines 300–360: execute() receives TradingCommand and handles SubmitOrder, SubmitOrderList and CancelOrder. This is a command-capable API, not an intent-only proposal API.
- Same, lines 206–300: spawned order IDs are derived from primary order IDs; primary leaves quantity may be reduced; denied/rejected child orders can restore primary quantity based on tracked pending reductions.
- Same, lines 853–935 and 934–1040: spawn_market/spawn_limit build child orders carrying parent/order-list/contingency/execution-spawn relationships and may alter primary leaves quantity.
- `tests/unit_tests/execution/test_algorithm.py` lines 217–450: tests validate spawned order quantity, generated ID, inherited parameters/tags, and order-type behavior.
- Same, lines 1195–1513: tests cover primary quantity restoration on child denial/rejection, multiple spawns with one denied, and no restoration after child acceptance.
- Same, lines 1590–1716: tests cover excessive spawn quantity and missing primary order.
- `python/tests/unit/backtest/test_backtest_engine_exec_algorithms.py` lines 210–648: tests cover authoring surface, routed order methods, lifecycle preconditions, algorithm registration/configuration and duplicate/invalid registrations.

### 29.2 Airbase compatibility boundary

NautilusTrader ExecutionAlgorithm is not equivalent to Airbase's strategy worker contract. Its command endpoint can submit, modify or cancel orders and its child-order mechanism changes primary leaves quantity. Airbase strategy and AI workers must remain intent/proposal-only. If NautilusTrader ExecutionAlgorithm patterns are reused, they must be hosted behind the Airbase Intent Gateway, Risk Authority, OMS and EMS, with every child order bound to an immutable parent intent and an explicit aggregate risk reservation. No child may inherit authority merely by inheriting parent metadata.

### 29.3 Evidence gaps

The inspected upstream tests cover child-order quantity restoration and lifecycle registration, but do not prove:
- Atomic account-wide risk reservation across parent and child orders.
- Parent-child authorization expiry, revocation or policy-version change.
- Aggregate exposure during concurrent child spawn, partial fill and cancel/replace races.
- Recovery of parent/child linkage and spawn sequence after process restart.
- Broker-specific CFD protection, margin and partial-close semantics.

### 29.4 New differential tests

| Test ID | Required scenario | Required assertion |
|---|---|---|
| NT-COMP-032 | Parent intent spawns multiple child orders under partial fill/cancel/deny/reject | Every child is bound to parent intent and a single aggregate risk budget; denied/rejected children release only their own unconsumed reservation; no temporary exposure overrun. |
| NT-COMP-033 | Child order spawn after policy/grant expiry or parent authorization revocation | Dispatch is denied unless a fresh Risk Authority decision and reservation cover the child; inherited metadata cannot bypass current authorization. |

NT-COMP-032 and NT-COMP-033 are proposed, not passed. This source confirms why execution-algorithm parity must not grant direct order authority to Airbase strategy workers.


## 30. Independent pinned-source re-fetch — 2026-12-25

The following v1.231.0 files were independently re-fetched from commit `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`.

| Path | Re-fetched blob SHA | Verification result |
|---|---|---|
| `nautilus_trader/live/enqueue.py` | `0d339236c4d0feeeb58d199d5a0f0a8f5cf038c0` | `ThrottledEnqueuer` and `cancel_pending_tasks()` are present; cancellation iterates pending put tasks |
| `nautilus_trader/live/execution_engine.py` | `fb98dadea3e4558a163084c8ec3a76f2894c14fe` | Full file contains no `cancel_pending_tasks` call; `kill()` cancels command/event consumer tasks |
| `nautilus_trader/live/risk_engine.py` | `cfc133d0f8f61da804cfb02dc28e53ba23d1451e` | Full file contains no `cancel_pending_tasks` call; `kill()` cancels command/event consumer tasks |
| `tests/unit_tests/live/test_execution_engine.py` | `5ed1185c7316f88f573eb70089bcbf67dc4b517a` | Kill tests cover no-message and stopped-engine/queued-message cases |
| `tests/unit_tests/live/test_risk_engine.py` | `2bb2c28d86c06af7d4ab87d99f93390c1100d5d9` | Kill tests cover running/no-message and stopped/queue-state cases |

The `v1.231.0` tag reference resolves to annotated tag object `d3e1685e979925d7b0ffacd1b3f442547686e18f`, targeting the pinned commit above. GitHub reports the tag signature as unsigned/unverified.

**Interpretation boundary:** The absence of `cancel_pending_tasks` from the two complete engine files and their `kill()` methods is directly observed at this commit. The inspected unit tests do not create a backlog of pending producer `put()` tasks and assert their cancellation/drain behavior. The finding remains a source-level verification gap and proposed differential-test requirement, not proof of a runtime defect. Upstream CI passed at the exact commit (Section 32), but the available job summary does not establish that a targeted producer-task saturation assertion exists or passed; no Airbase differential test was executed.


## 31. Additional independent v1.231.0 queue source/test re-fetch — 2026-12-25

The following three files were independently re-fetched from exact commit `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`.

| Pinned path | Blob SHA | Directly inspected evidence |
|---|---|---|
| `nautilus_trader/live/enqueue.py` | `0d339236c4d0feeeb58d199d5a0f0a8f5cf038c0` | At capacity, `enqueue()` creates asynchronous `queue.put(msg)` tasks and tracks them in a weak set. `cancel_pending_tasks()` iterates tracked pending tasks and cancels unfinished ones. |
| `tests/unit_tests/live/test_execution_engine.py` | `5ed1185c7316f88f573eb70089bcbf67dc4b517a` | Kill tests cover running/no-message and stopped/queued-message cases; no assertion checks cancellation/drain of pending producer put tasks. |
| `tests/unit_tests/live/test_risk_engine.py` | `2bb2c28d86c06af7d4ab87d99f93390c1100d5d9` | Kill tests cover running/no-message and queue-state cases; no assertion checks cancellation/drain of pending producer put tasks. |

The complete pinned `execution_engine.py` and `risk_engine.py` files were also inspected. Their `kill()` methods cancel the command/event consumer tasks; neither file contains a call to `cancel_pending_tasks()`.

**Interpretation:** This establishes a narrow source/test coverage gap at this commit: the helper has pending-producer cancellation support, but the inspected engine shutdown paths and selected kill tests do not demonstrate that it is invoked or that pending producer tasks are drained/cancelled. It is not a runtime defect verdict; full call-site ownership, task lifecycle and runtime behavior would require execution and broader context.

**Execution boundary:** The three files and two engine files were source-inspected by this audit. Upstream CI at the exact commit reports successful build/Rust test matrix and security checks (Section 32); no targeted queue-saturation stress test or Airbase differential test was executed. The finding remains a proposed Airbase test requirement, not proof that upstream tests fail.


## 32. Exact-commit upstream CI evidence — 2026-12-25

GitHub Actions history was independently queried for the exact v1.231.0 commit `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`.

| Workflow | Run ID | Result | Exact-head evidence |
|---|---:|---|---|
| `build` | `30745762719` | SUCCESS; completed; 31 jobs | Returned jobs identify the exact pinned head SHA. The `rust tests (ubuntu-22.04)` job succeeded; the Python build matrix jobs for Python 3.12/3.13/3.14 across Ubuntu, Windows, macOS and ARM completed successfully; cargo-vet, cargo-deny and pre-commit jobs succeeded. |
| `security-audit` | `30745762716` | SUCCESS; 7 jobs | Exact pinned head SHA; OSV scanner, zizmor, cargo-vet, pip-audit, cargo-audit and cargo-deny jobs succeeded. |
| `docker` | `30745762756` | SUCCESS | Run is attached to the pinned v1.231.0 commit. |
| `build-docs` | `30745762725` | SUCCESS | Run is attached to the pinned v1.231.0 commit. |

**Limits:** These are upstream CI results from 2026-08-02, not tests run by Airbase. They demonstrate that NautilusTrader's own pinned revision passed the listed upstream build/test/security workflows. They do not establish Airbase compatibility, do not prove the specific pending-producer-task scenario is tested, and do not replace Airbase differential tests. No targeted queue-saturation stress test, broker DEMO test or Airbase test was executed in this audit.


## 33. Revision history

| Version | Date | Change |
|---|---|---|
| 0.12.0-proposed | 2026-12-25 | Adds exact-commit upstream build, Rust-test and security-audit workflow results; distinguishes upstream CI from local/targeted/Airbase test execution. |
