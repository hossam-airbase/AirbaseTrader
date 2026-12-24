# AIR-NT-RE-002 — NautilusTrader Source-Level Reverse Engineering

**Document ID:** AIR-NT-RE-002  
**Version:** 0.3.0-source-traces  
**Status:** Source inspection recorded; component-by-component verification and owner approval pending  
**Reference release:** `v2.0.0rc9`  
**Resolved source commit:** `da6b57aefdd62b44f675e434ffcfefca7f4025dd`  
**Repository:** https://github.com/nautechsystems/nautilus_trader  
**Audit date:** 2026-12-24  
**Authority:** Non-normative third-party reverse-engineering evidence. Airbase normative requirements remain in Airbase contracts and accepted ADRs.

## 1. Scope, pinning and evidence rules

The annotated Git tag `v2.0.0rc9` resolves to commit `da6b57aefdd62b44f675e434ffcfefca7f4025dd`. The source tree at that revision contains 6,638 entries. Source files were fetched using that exact commit reference. GitHub code-search results from the moving default branch were excluded from pinned evidence.

The tag object reports GitHub signature verification as `verified: false` / `unsigned`; the commit pin is immutable by SHA, but tag authenticity is not cryptographically established by that response. Release notes identify this as a release candidate, not a final 2.0.0 GA. Airbase must record this maturity limitation in the technology decision.

Evidence levels:
- **S1 — source inspected:** file content retrieved at pinned commit and responsibility/interface assessed.
- **S2 — test path identified:** relevant test or benchmark exists in the pinned tree; test content/result not necessarily inspected or executed.
- **S3 — docs corroboration:** official docs support the broad behavior; not a substitute for source evidence.
- **OPEN:** further inspection required; do not claim verified implementation semantics.

No NautilusTrader test, benchmark, build or runtime was executed in this audit. No third-party code was copied.

## 2. Release and licensing assessment

| Item | Finding | Disposition |
|---|---|---|
| Release | v2.0.0rc9, 2026-11-10 | Use as a pinned study target only; also compare final GA when available. |
| Commit | da6b57aefdd62b44f675e434ffcfefca7f4025dd | Pin all source claims to this SHA. |
| Tag signature | Tag object reports unsigned / unverified | Record provenance risk; independently verify release provenance before any adoption. |
| License | Repository LICENSE is GNU LGPL v3; inspected Rust source files carry LGPL-3.0 headers | Architecture reference does not require code copying. Any linking, modification, redistribution or source reuse requires a separate legal/license review. |
| Dependencies | Workspace and crate manifests define substantial native/Rust dependency graph | Full SBOM and transitive license/security review not completed. |
| Adoption | No dependency or source reuse approved | ADAPT concepts only after Airbase contract and benchmark review. |

## 3. Component reverse engineering

### 3.1 Kernel and runtime composition

**Source:** `crates/system/src/kernel.rs` (blob `176f49ac25f91ebbc0c1ad7d45b515d6431975b6`); `crates/system/src/builder.rs`; `crates/system/src/config.rs`; `crates/system/src/lib.rs`.

The kernel source describes ownership/orchestration of the shared clock, cache, portfolio, trader, order emulator and data/risk/execution components. This is the composition root and common runtime boundary, not the application control plane or durable financial ledger.

**Airbase mapping:** Rust EngineKernel as in-process composition root; application control plane and transactional Risk Authority remain outside the hot-loop kernel. **Disposition: ADAPT.** Preserve explicit environment injection, lifecycle ordering and dependency ownership; do not place account lifecycle authority inside the kernel.

### 3.2 TradingNode / LiveNode / Trader

**Sources:** `crates/system/src/trader.rs` (blob `acaf9ec47820d8a269981d164e049917552d696f`); `crates/live/src/python/node.rs`; `crates/live/src/node/reconciliation.rs`; `crates/backtest/src/node.rs`.

The Rust `Trader` is a registry/orchestrator for actors, strategies and execution algorithms. Live-node construction and Python-facing TradingNode are environment orchestration surfaces. Do not conflate Trader registration/lifecycle with the kernel, strategy business logic, or broker execution.

**Airbase mapping:** Runtime Orchestrator owns process lifecycle and environment composition; Trader/Component registry concept maps to EngineComponentRegistry; StrategyFleet service owns worker deployment/quarantine. **Disposition: ADAPT.** The Airbase application must explicitly separate account identity, environment permission and worker lifecycle.

### 3.3 MessageBus

**Source:** `crates/common/src/msgbus/core.rs` (blob `8a39ba71663525d8a6f62fa9270759e2b2e35387`), plus `crates/common/src/msgbus/typed_handler.rs`, config and Python bindings.

The core provides typed and dynamic message routing. Official architecture describes point-to-point, publish/subscribe and request/response. The source's thread-local/single-thread design must not be mistaken for a distributed durable event log. External backing/streaming is a separate transport capability.

**Airbase mapping:** typed in-process dispatcher for kernel-local messages; versioned durable event envelope, outbox/inbox, idempotent consumers and persistent event ledger for cross-process/application integration. **Disposition: ADAPT.**

### 3.4 Cache

**Source:** `crates/common/src/cache/mod.rs` (blob `21efa48273d534deeb1430d699311660094338da`), cache API/index/database modules.

Cache is in-memory indexed state for market and execution objects, with optional backing. Cache is a low-latency projection and convenience access layer; optional persistence does not automatically make it Airbase's immutable financial ledger or transactional risk reservation authority.

**Airbase mapping:** rebuildable EngineStateCache with source provenance, freshness and projection version. **Disposition: ADAPT.** Risk reservations, immutable broker facts and accounting postings must remain durable authoritative records.

### 3.5 Clock and scheduler

**Source:** `crates/common/src/clock/mod.rs` (blob `a4e1129dc99f86752ecabf7c66e2efa20d019db9`), `clock/api.rs`, `clock/virtual.rs`, `system/clock_factory.rs`.

The clock module exposes real-time and virtual time abstractions, enabling controlled time advancement. Clock semantics are central to timers, strategy callbacks, replay and backtest determinism.

**Airbase mapping:** injected Clock port with monotonic duration source and UTC audit source kept distinct; deterministic virtual clock for replay/backtest; scheduler tasks must be sequence-stable. **Disposition: ADOPT concept; ADAPT interfaces.**

### 3.6 Component and Actor lifecycle

**Sources:** `crates/common/src/component.rs` (blob `a461b5362df8fc047b2dbca59160e90bd198aaf7`); `crates/common/src/actor/{mod.rs,dispatch.rs,registry.rs,invocation.rs}`; `crates/trading/src/strategy/core.rs` (blob `1314423ba6dc65258a592c81c6dd1eace3be8ee3`).

The source separates stateful component lifecycle from actor/strategy event-dispatch responsibilities. StrategyCore composes actor behavior and trading-specific strategy API. The actor model is not permission to let every actor mutate broker state.

**Airbase mapping:** explicit EngineComponent lifecycle and StrategyWorker adapter; Fleet control plane owns process health/restart/quarantine; strategies emit TradeIntent only. **Disposition: ADOPT lifecycle concepts; ADAPT authorization.**

### 3.7 DataEngine

**Source:** `crates/data/src/engine/mod.rs` (blob `966990a73f52b72407dc7e8f1139f2d277262f28`), `crates/data/src/engine/config.rs`, data client and aggregation modules.

DataEngine orchestrates market-data clients, subscriptions, requests, aggregation and routing to consumers. The broader architecture separates data clients and engine responsibilities from execution clients.

**Airbase mapping:** MarketDataEngine owns source adapters, normalization, sequencing, subscription ownership, freshness, gap detection and fanout. **Disposition: ADAPT.** Add broker/source provenance and explicit stale/gap state to canonical Airbase contracts.

### 3.8 ExecutionEngine

**Source:** `crates/execution/src/engine/mod.rs` (blob `903bb5646a51de1a0c916164c8dbe800cd5cd434`), engine config, report processing and position/fill modules.

ExecutionEngine coordinates execution clients, routes execution commands and applies execution reports/events to local order/position state. Execution clients are the venue-specific boundary. A local accepted/initialized order is not equivalent to broker acceptance or fill.

**Airbase mapping:** Airbase EMS owns broker dispatch and transport attempts; OMS owns canonical business order lifecycle. The adapter normalizes broker facts; reconciliation resolves ambiguity. **Disposition: ADAPT.** Do not merge Airbase OMS and EMS merely because NautilusTrader has an integrated ExecutionEngine.

### 3.9 RiskEngine

**Source:** `crates/risk/src/engine/mod.rs` (blob `69eba8324005b00d57eb88634d7cc933432f7525`), `crates/risk/tests/risk_engine.rs`.

RiskEngine is a gateway between strategy-originated orders and execution. It performs deterministic order validation and applies trading-state/risk checks. The source's local cache/portfolio context is not equivalent to Airbase's required transactional, cross-worker portfolio-wide reservation authority.

**Airbase mapping:** EngineRiskGate can provide fast deterministic local checks, but the application Risk Authority owns policy versioning, atomic capital reservation and cross-strategy serialization. **Disposition: ADAPT; do not delegate Airbase final authority to a per-node engine check.**

### 3.10 Portfolio

**Source:** `crates/portfolio/src/portfolio.rs` (blob `8bc277e0dc94d298c353ba63c16bc17de707e689`), `portfolio/src/manager.rs`, `portfolio/tests/portfolio.rs`.

Portfolio maintains derived account/position and valuation state from trading events and market inputs. It is an analytical/runtime projection, not proof that all external broker financial facts have been durably posted to Airbase's ledger.

**Airbase mapping:** PortfolioEngine provides hot derived view; Portfolio Accounting service owns immutable postings, valuation provenance and broker-vs-internal reconciliation. **Disposition: ADAPT.**

### 3.11 OrderFactory and instrument model

**Sources:** `crates/common/src/factories/order.rs` (blob `e8103e8c41f52995e3b6cec678d388558a907da2`); `crates/model/src/instruments/mod.rs` (blob `ecebd7a6e93dbb246cffbd034d475fa4c959bc0e`); model order, identifier, price and quantity modules.

OrderFactory centralizes construction of typed order objects using identity/time/configuration context. Instrument types are specialized and carry instrument-specific trading/valuation semantics. Airbase must map these to its broker-neutral InstrumentDefinition with explicit decimal scale, tick/step, contract multiplier, currency and capability version.

**Airbase mapping:** typed OrderFactory and Instrument model adapter. **Disposition: ADAPT.** Do not reuse external object identities or silently coerce precision.

### 3.12 Reconciliation

**Sources:** `crates/execution/src/reconciliation/mod.rs` (blob `e0a5409795d0b00560b476070924c5ed5aafc092`), `reconciliation/orders.rs`, `reconciliation/positions.rs`, `crates/live/src/node/reconciliation.rs`, `crates/live/src/execution/reconciliation.rs`.

The execution reconciliation module describes pure reconciliation functions for bringing local order/fill/position state into line with venue reports. Live orchestration schedules reconciliation and manages report flow. This is a separate layer from the pure comparison logic.

**Airbase mapping:** reconciliation domain compares immutable broker facts with local projections; orchestration controls windows, deadlines, retry and startup barrier. Missing or incomplete broker reports are UNKNOWN, never proof of flatness. **Disposition: ADOPT separation; ADAPT discrepancy taxonomy and Airbase ledger integration.**

### 3.13 Backtesting and execution algorithms

**Sources:** `crates/backtest/src/engine.rs` (blob `f953678756a35088502d1ead81da0765958bba92`), `crates/backtest/src/node.rs`, `crates/trading/src/strategy/`, `crates/trading/src/algorithm/{mod.rs,core.rs,twap.rs,config.rs}` (exact pinned paths; only TWAP is exported as a built-in implementation in this module).

BacktestEngine composes a kernel with simulated data/execution and performance outputs. The strategy and execution-algorithm APIs are separate extension surfaces; an execution algorithm is not a strategy and neither owns broker credentials.

**Airbase mapping:** common canonical order/risk contracts and injected clock/data/execution ports, with explicit simulator fill/fee/latency assumptions. **Disposition: ADAPT.** Parity means shared domain semantics, not identical simulated and live fills.

### 3.14 Rust/Python bindings

**Sources:** `crates/common/src/python/mod.rs` (blob `3b3b8f6f46d5c10c790d6e5304b88bb3644ee850`), `crates/live/src/python/node.rs`, `crates/trading/src/python/strategy.rs`, `crates/model/src/python/`, crate manifests.

Python bindings expose Rust-native types and components. The v2 layout makes Python an interface/facade/strategy-authoring layer over Rust domain/runtime code for supported surfaces. The exact PyO3, maturin, ABI, ownership, callback and async behavior must be validated per binding and build configuration.

**Airbase mapping:** versioned PyO3 boundary for stable value objects and coarse-grained strategy/quant calls; use isolated worker processes for untrusted or resource-constrained strategies. **Disposition: ADAPT.**

### 3.15 Persistence, event store and runtime monitoring

**Sources:** `crates/event_store/src/{kernel.rs,writer/mod.rs,reader/mod.rs,replay.rs,verifier/mod.rs}`; `crates/persistence/src/`; `crates/live/src/` monitoring/runner paths.

The pinned tree contains a dedicated event-store crate with capture, writer, reader, replay, snapshot, verification and retention modules, plus separate persistence/catalog infrastructure. This is more explicit than treating MessageBus or Cache as durable history. The complete event-store schema, atomicity, crash semantics and supported capture boundaries need a dedicated detailed pass before Airbase adoption.

**Airbase mapping:** evaluate as reference for append-only event evidence and deterministic replay, while retaining Airbase's own ledger, audit and broker-evidence authority. **Disposition: INVESTIGATE.**

## 4. Source and test evidence register

The following paths exist at the pinned tree revision. Their presence is not evidence that tests were run or passed.

| Component | Source paths inspected / identified | Relevant test or benchmark paths | Evidence |
|---|---|---|---|
| Kernel / Trader | `crates/system/src/kernel.rs`, `trader.rs`, `builder.rs` | `crates/live/tests/integration/node.rs` | S1/S2 |
| MessageBus | `crates/common/src/msgbus/core.rs`, `typed_handler.rs` | message-bus module tests (dedicated test inventory pending) | S1/OPEN |
| Cache | `crates/common/src/cache/mod.rs` | `crates/common/src/cache/tests.rs`; cache benchmarks | S1/S2 |
| Clock | `crates/common/src/clock/mod.rs` | `crates/common/src/clock/tests.rs` | S1/S2 |
| Component / Actor | `crates/common/src/component.rs`, `actor/` | `crates/common/src/actor/tests.rs` | S1/S2 |
| DataEngine | `crates/data/src/engine/mod.rs` | `crates/data/tests/integration/engine/` | S1/S2 |
| ExecutionEngine | `crates/execution/src/engine/mod.rs` | `crates/execution/tests/integration/` | S1/S2 |
| RiskEngine | `crates/risk/src/engine/mod.rs` | `crates/risk/tests/risk_engine.rs` | S1/S2 |
| Portfolio | `crates/portfolio/src/portfolio.rs` | `crates/portfolio/tests/portfolio.rs` | S1/S2 |
| OrderFactory / model | `crates/common/src/factories/order.rs`, `crates/model/src/instruments/` | model and factory tests require dedicated inventory | S1/OPEN |
| Reconciliation | `crates/execution/src/reconciliation/`, `crates/live/src/node/reconciliation.rs` | `crates/execution/src/reconciliation/tests.rs`, `crates/live/tests/integration/node/` | S1/S2 |
| Backtest | `crates/backtest/src/engine.rs`, `node.rs` | `crates/backtest/tests/integration/` | S1/S2 |
| Execution algorithms | `crates/trading/src/algorithm/{mod.rs,core.rs,twap.rs,config.rs}` | Embedded Rust tests in `mod.rs` and `twap.rs`; examples in `python/tests/strategies/ema_cross_twap.py` | S1/S2 |
| Python | `crates/common/src/python/`, `crates/live/src/python/node.rs`, `crates/trading/src/python/strategy.rs` | Python integration/ABI suite inventory pending | S1/OPEN |
| Event store | `crates/event_store/src/` | `crates/event_store/tests/integration/` | S2/OPEN |

## 5. Architecture findings for Airbase

1. **Do not equate MessageBus with durable event storage.** Separate in-process dispatch, durable event ledger, transport and projections.
2. **Do not equate Cache with financial authority.** Rebuildable state and durable accounting/reservation state have different consistency guarantees.
3. **Do not collapse OMS and EMS.** NautilusTrader's integrated execution subsystem is a useful implementation reference; Airbase retains explicit business order ownership and dispatch ownership.
4. **Do not copy per-node RiskEngine authority semantics.** Airbase requires atomic portfolio-wide reservations across concurrent workers.
5. **Do not assume backtest/live outcome identity.** Share interfaces and state transitions; explicitly model broker latency, rejection, partial fill, financing, spread and reconciliation.
6. **Treat v2.0.0rc9 as a release candidate.** Re-run the compatibility review against the final stable release before a production technology lock.
7. **Keep third-party source reuse separate from design learning.** LGPL-3.0 obligations and full dependency-license review require legal/security review before any code adoption.

## 6. Open source-review work

- Complete function-level call traces for all kernel construction and shutdown paths.
- Complete MessageBus queueing, nested dispatch, backpressure and external backing review.
- Complete DataEngine subscription ownership and request fan-in/out analysis.
- Complete ExecutionEngine order command, execution report, correction and position update traces.
- Complete RiskEngine validation order, bypass configuration, rate limits and state behavior.
- Complete reconciliation algorithm edge-case and property-test review.
- Complete custom execution-algorithm registration/plugin lifecycle review and validate whether Airbase needs TWAP or additional algorithms; built-in TWAP and the generic ExecutionAlgorithm extension surface have now been inspected.
- Complete filesystem/power-loss durability and backend-specific event-store crash review; the writer/batcher, redb append/seal path, verifier and cache replay path have now been inspected.
- Complete Rust/Python GIL and callback re-entry tests, full supported wheel/ABI matrix and shutdown stress; the Python ExecutionAlgorithm wrapper and workspace build metadata have now been inspected.
- Run no third-party tests as part of this documentation-only task unless a separate research environment is explicitly authorized; report actual commands/results if performed.

## 7. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-source-audit | 2026-12-24 | Pinned v2.0.0rc9 commit; inspected primary Rust subsystem sources; recorded source/test paths, licensing and adaptation findings. |


## 8. Detailed source call paths and state semantics

The following line ranges are from the pinned commit and are useful review anchors. They are not line references to a moving branch.

| Flow | Pinned source evidence | Observed behavior and Airbase implication |
|---|---|---|
| Kernel construction | `crates/system/src/kernel.rs:303-517` | `new`, `new_with`, `new_with_dependencies` build the common runtime with injected dependencies; composition is centralized. |
| Kernel startup | `kernel.rs:755-817` | Opens/restores event-store run when configured, starts engines, initializes Trader; event-store replay takes a distinct branch and skips live clients/Trader startup. |
| Trader startup | `kernel.rs:861-905` | `start_trader` explicitly expects clients connected and instruments cached; loads state, starts emulator and components; partial start failure stops components and attempts state save. Airbase must put broker reconciliation readiness before StrategyFleet activation. |
| Graceful shutdown | `kernel.rs:906-1000` | Trader stop may emit residual order events; caller continues processing during grace period; `finalize_stop` saves state, finalizes portfolio, stops engines, cancels timers, seals event store and flushes writer. |
| MessageBus lifecycle | `crates/common/src/msgbus/core.rs:321-561`, `:759-849` | Bus registers typed routers/endpoints, external egress/ingress and subscriptions; disposal/close and request-response handler registration are explicit. Do not confuse bus transport with durable persistence. |
| Data subscription | `crates/data/src/engine/mod.rs:923-1255` | Subscription intent is retained and grouped; subscribe/unsubscribe dispatch is routed through clients; subscription ownership/refcount semantics matter for shared consumers. |
| Data request pipeline | `data/engine/mod.rs:1613-1758`, `:1883-2341` | Requests are validated, responses and failures are correlated, multi-leg pipeline/join handling exists. Airbase should specify request IDs, timeout, cancellation and partial fan-in semantics. |
| Risk submit path | `crates/risk/src/engine/mod.rs:584-663` | Optional `bypass` routes directly to execution; otherwise resolves cached order/instrument, validates reduce-only position, price/quantity and account risk, then enters execution gateway with local reservations. Airbase must not expose bypass as an operational permission and must add durable cross-worker reservation authority. |
| Risk reservations | `risk/engine/mod.rs:1227-1292`, `:1348-1461` | Groups orders by account, calculates account-level checks and holds/replaces/releases in-memory reservations as broker/cache state reflects them. This is valuable local protection but not Airbase's required cross-process transactional reservation ledger. |
| Execution report dispatch | `crates/execution/src/engine/mod.rs:1058-1130` | ExecutionReport variants route to order, fill, order-with-fills, position or mass-status reconciliation. Raw report is published before local status reconciliation. |
| Missing authoritative fills | `execution/engine/mod.rs:1128-1195` | If report cumulative filled quantity exceeds locally known fills and client requires authoritative fills, fill-dependent state transition is deferred; external orders may be materialized. Airbase must preserve unknown/unconfirmed fill quantity separately. |
| Reconciliation correction | `crates/execution/src/reconciliation/orders.rs:59-130`, `:596-773` | Normal reports and authoritative snapshots have distinct logic; material fill decreases are ignored absent explicit void/snapshot evidence; snapshot path can generate fill-void corrections. Airbase corrections must be append-only and linked to broker evidence. |
| Live reconciliation scheduling | `crates/live/src/node/reconciliation.rs:134-320`, `:544-637` | Open-order and position report tasks use deadlines; targeted queries retain IDs for cancellation; timeouts are explicit; result handling feeds execution manager. |
| Order construction | `crates/common/src/factories/order.rs:43-123`, `:144-1141` | Factory owns client order ID and order-list ID generation and constructors for market, limit, stop, trailing and bracket order types. Airbase factory maps semantics but retains broker-specific capability checks. |
| Strategy API | `crates/trading/src/strategy/core.rs:55-154`, `:282-371` | StrategyCore composes actor core, configuration, identity and order API; order factory is a strategy-facing abstraction. Airbase SDK must expose only TradeIntent and constrained order proposals, not direct BrokerPort. |
| Clock contract | `crates/common/src/clock/mod.rs:59-314` | Clock separates UTC and high-resolution timestamp methods and owns timer registration, schedules, cancellation and reset. Airbase adds explicit monotonic-duration source and wall-clock audit source. |
| Component lifecycle | `crates/common/src/component.rs:79-372`, `:378-534` | Component contract exposes initialize/start/stop/resume/degrade/fault/reset/dispose and state transitions; registry uses shared interior mutability. Thread ownership must be explicit. |
| Portfolio valuation | `crates/portfolio/src/portfolio.rs:467-916`, `:1082-1540` | Computes locked balances, margin, realized/unrealized PnL, equity, mark values and net exposure from cached account/position/instrument/market data. Derived valuation must retain data freshness and formula provenance. |
| Event store writer | `crates/event_store/src/writer/mod.rs:166-405` | Writer accepts entry drafts, exposes high watermark, snapshot anchors and backpressure handling, and closes with run-ended record. Queueing/backpressure policy must be evaluated before adoption. |
| Event store lifecycle | `crates/event_store/src/kernel.rs:80-200`, `:288-421` | Recovery outcome, recovered run, session, halt signal and close lifecycle are first-class. Airbase must specify durable acknowledgment boundary and what constitutes acknowledged financial evidence. |
| Event store replay / verification | `crates/event_store/src/replay.rs:105-490`; `verifier/mod.rs:55-402` | Replay plans inputs and reports; verifier scans entries, checks gaps, indices, anchors and manifest. Airbase should use equivalent integrity checks as design references. |

## 9. Source-level test and benchmark inspection

The following test files were fetched and test definitions inspected at the pinned commit. **They were not executed in this assignment.**

| Source/test path | Concrete test evidence | What it demonstrates |
|---|---|---|
| `crates/common/src/msgbus/core.rs` | `test_subscription_ordering_laws`, handler and response-handler tests | Subscription ordering and request/response handler lifecycle have explicit unit coverage. |
| `crates/common/src/cache/tests.rs` | `test_build_index_restores_pending_cancel_order`, `test_check_integrity_detects_missing_or_stale_index_entries`, FX path overflow and alternate-route tests | Cache indexes, pending states, consistency and FX lookup error paths are covered. |
| `crates/risk/tests/risk_engine.rs` | `test_deferred_risk_command_is_checked_before_execution`, `test_deferred_risk_approval_preserves_command_order`, reduce-only and precision/notional denial tests | Deferred commands, command ordering, risk denial and bypass behavior have targeted tests. |
| `crates/execution/src/reconciliation/tests.rs` | Position accumulation/partial close/flip and price precision/tolerance tests | Reconciliation arithmetic covers netting transitions, partial close, flips and tolerance. |
| `crates/live/src/node/reconciliation.rs` | `test_position_report_acceptance_strict_deadline`, `test_position_report_acceptance_rejected_fill_retries_and_filters_replay`, `test_position_report_acceptance_keeps_healthy_snapshot_after_finish_error` | Deadline, retries, replay filtering and error handling are represented in live reconciliation tests. |
| `crates/backtest/tests/integration/backtest_engine.rs` | `FailingStartStrategy`, `RecurringTimerShutdownActor`, TWAP and netting-flip scenarios | Backtest integration includes partial startup failure, timer shutdown, execution algorithm and position behavior. |
| `crates/trading/src/algorithm/mod.rs` | `test_algorithm_submit_order_routes_unemulated_spawn_to_risk`, `test_algorithm_routes_modify_and_cancel_commands_through_engine_queues`, `test_spawned_order_denied_restores_primary_quantity` | Child orders route through RiskEngine; parent quantity restoration and command routing have explicit unit tests. |
| `crates/trading/src/algorithm/twap.rs` | `test_twap_calculates_size_schedule_evenly`, `test_twap_timer_failure_preserves_primary_for_retry`, `test_twap_resume_preserves_spawn_accounting`, `test_twap_refused_modify_preserves_remaining_quantity_schedule` | TWAP sizing, timer recovery, parent/child accounting and modification refusal are covered. |
| `crates/event_store/tests/integration/replay.rs` | `forensics_replay_loads_entries_from_sealed_redb_run`, catalog replay tests | Sealed run replay and durable sidecar/catalog replay are covered. |
| `crates/event_store/tests/integration/writer.rs` | `writer_high_watermark_advances_only_after_backend_ack`, `writer_halts_instead_of_dropping_when_backend_blocks_past_channel_capacity`, `writer_does_not_seal_when_dropped_without_close` | Durable acknowledgement, bounded backpressure and unsealed crash predecessor behavior are tested. |
| `crates/event_store/tests/integration/verifier.rs` | `flipped_entry_byte_reports_hash_mismatch`, `manufactured_seq_swap_surfaces_as_finding`, `zero_tail_truncated_run_file_reports_corrupt`, `manufactured_multi_gap_surfaces_two_findings` | Hash, sequence, truncated-file and gap corruption are surfaced by verifier. |
| `crates/event_store/tests/integration/lifecycle.rs` | `kernel_start_restores_parent_cache_snapshot_and_replays_tail`, `kernel_start_configured_replay_does_not_start_execution_clients` | Cache restoration/replay and no execution-client startup in replay mode are tested. |
| `crates/trading/src/python/algorithm.rs` | `test_python_callback_errors`, `test_python_algorithm_callback_exception_preserves_traceback`, `test_default_callback_during_exclusive_borrow`, `test_execute_refusal_during_exclusive_borrow` | Python callback exception propagation/logging and exclusive-borrow behavior have targeted unit coverage. |
| `crates/backtest/benches/engine.rs` | canonical, run, position history, data route and order-type workloads | Benchmarks exist for named workloads; no performance result is claimed here. |

## 13. Detailed execution algorithm, Python binding and event-store source verification

### 13.1 Execution algorithms

- `crates/trading/src/algorithm/mod.rs:19-37` documents the execution-algorithm flow and declares the trait as a specialized `DataActor`; `mod.rs:42-71` exports `TwapAlgorithm` and shared core/config.
- `ExecutionAlgorithm::execute` at `mod.rs:103-180` ignores commands unless the component is Running, subscribes to the parent Strategy event stream and dispatches submit/modify/cancel commands to algorithm handlers.
- `submit_order` at `mod.rs:1039-1120` adds the child order to Cache, publishes initialization for a new order, and routes `TradingCommand::SubmitOrder` to `risk_engine_queue_execute`; this is the key evidence that child dispatch remains behind RiskEngine in NautilusTrader.
- `handle_cancel_order` at `mod.rs:250-330` can cancel an algorithm-managed local order by updating Cache and publishing a local order event. It must not be mistaken for broker cancellation confirmation. Non-local broker cancellation follows a separate path.
- `ExecutionAlgorithmCore` at `core.rs:100-125, 190-285, 360-422` owns algorithm identity, parent/child ID sequence, strategy subscriptions, pending spawn reductions/fill debts and submit parameters. Native core borrows use `Rc<RefCell<...>>` and are explicitly excluded from Python/plugin-facing interfaces.
- TWAP at `twap.rs:260-355, 364-465` computes instrument-precision child quantities, validates exact total quantity, schedules time events, submits first slice immediately and retains a pending child if submission fails. Stop/resume/reset semantics are explicit.

### 13.2 Rust/Python boundary evidence

- Workspace pins PyO3 `0.30.1` (`Cargo.toml:220-227`); the Python package pins maturin `1.15.0` and declares Python `>=3.13,<3.16` (`python/pyproject.toml:25,43-55`). This is the pinned release's packaging contract, not a recommendation to Airbase without its own supported-runtime decision.
- `PyExecutionAlgorithm` is declared `#[pyclass(..., unsendable, subclass, weakref)]` and wraps `Rc<UnsafeCell<PyExecutionAlgorithmInner>>` (`crates/trading/src/python/algorithm.rs:65-135`). The source safety comment explicitly relies on single-threaded access; this must not be generalized to arbitrary cross-thread Python object use.
- Python callbacks use `Python::attach` for method dispatch (`algorithm.rs:213-319`); the Python object is weakly referenced, not strongly retained. Order callbacks map Python exceptions into Rust errors; order/position event callbacks log callback errors (`algorithm.rs:396-635`). These differences require explicit Airbase callback error policy and worker isolation.
- Embedded tests include weak-reference ownership, callback exception traceback, callback errors and exclusive-borrow refusal (`algorithm.rs:1673-2817`). The exact GIL/no-GIL scheduling, callback re-entry and shutdown behavior still require dedicated supported-runtime testing; no claim is made that Python callbacks are parallel or safe to invoke from arbitrary engine threads.

### 13.3 Event-store writer, redb backend, verifier and replay

- `EventStoreWriter::spawn` creates a bounded `sync_channel` and dedicated writer thread (`writer/mod.rs:202-238, 262-290`). `submit` applies backpressure; a stall beyond threshold fires a terminal halt callback. The public high watermark advances only after durable backend acknowledgement.
- The batcher assigns contiguous sequence numbers, flushes by batch size or latency, drains pending entries on graceful close, writes the RunEnded entry and seals only after successful flush (`writer/batcher.rs:110-225, 285-350`). Dropping without explicit close leaves the run unsealed; this is an intentional crash signal, not a graceful close (`writer/mod.rs:405-455`).
- Redb `append_batch` validates contiguous sequence, encodes entries, writes entries and client/venue indices in one immediate write transaction, commits, then advances the in-memory durable high watermark (`backend/redb.rs:535-615`). `seal` writes a terminal manifest state and matching high watermark (`:771-810`).
- Verifier scans every sequence through the durable high watermark, cross-checks indices, snapshot anchor and manifest; sequence gaps/mismatches and hash failures become typed findings (`verifier/mod.rs:120-220, 290-370`).
- Cache replay restores snapshot then applies the tail directly to Cache and does not publish to the live message bus or invoke adapters (`replay.rs:750-830`). Replay is state restoration, not proof of broker reconciliation or permission to resume dispatch.
- The source establishes application-level batch transaction/ack semantics for the inspected redb backend. It does not by itself establish hardware power-loss guarantees, filesystem flush policy, storage-device behavior, or Airbase PostgreSQL ledger durability. Those remain separate engineering verification obligations.

## 14. Performance and concurrency findings

- Key kernel components use `Rc<RefCell<...>>` and the MessageBus uses thread-local routing semantics; mutable engine state is designed around a single owner/dispatch context, not arbitrary shared-thread mutation.
- Component registry uses `Rc<UnsafeCell<dyn Component>>` with borrow guards; this is an implementation-specific internal design and must not be copied without independent Rust safety review.
- Tokio/async tasks are used for live client/report collection and background I/O; results are delivered back to the core state owner.
- DataEngine maintains request/subscription bookkeeping, including grouped subscriptions and multi-leg request pipelines.
- EventStoreWriter has explicit queue backpressure and high-watermark behavior; event-store durability/acknowledgement semantics require further deep inspection.
- Benchmarks exist for cache and backtest workloads, but this audit did not run them or establish comparable Airbase performance.

## 15. Explicit adaptation warnings

1. NautilusTrader's configurable risk bypass must never become an Airbase production bypass or agent capability.
2. NautilusTrader may infer fills for clients that do not require authoritative fills. Airbase's canonical confirmed execution quantity must only advance from verified broker facts; any inferred estimate must remain separately typed and non-authoritative.
3. NautilusTrader's local reservations are runtime-level behavior; Airbase's reservations must be durable and linearizable across all strategy workers.
4. A snapshot-driven fill decrease can represent void/correction only with explicit freshness/evidence semantics. Airbase must append corrections rather than rewrite history.
5. NautilusTrader's integrated execution engine does not supersede Airbase's separate OMS/EMS ownership boundary.
6. A successful local event-store replay does not prove broker reconciliation is complete. Airbase must reconcile broker state before authorizing new exposure after restart.

## 16. Revision history

| Version | Date | Change |
|---|---|---|
| 0.2.0-source-traces | 2026-12-24 | Added pinned line-level call paths, explicit state semantics, test-name evidence, performance/concurrency findings and Airbase adaptation warnings. |
| 0.3.0-source-traces | 2026-12-24 | Completed the built-in TWAP source trace, corrected execution-algorithm paths, inspected PyO3/maturin boundary and event-store writer/redb/verifier/replay semantics with concrete test names. |
