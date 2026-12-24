# Trading Engine Architecture — Rust Core, Python Edge

**Document ID:** AIR-ENG-CORE-001  
**Version:** 1.2.0-proposed  
**Status:** Proposed target; benchmark, NT conformance and implementation spike required.

## Objective
Build one broker-neutral event-driven engine whose domain semantics are shared by research, deterministic simulation, DEMO and LIVE. Rust is the preferred implementation language for correctness-critical core state, typed models, event dispatch, clocks, cache, risk primitives and execution state machines. Python is the quantitative/control interface for strategy authoring, experiments, configuration and orchestration. Pure Rust strategies remain possible.

This is a target architecture, not a claim that nanosecond end-to-end trading or any specific throughput has been achieved.

## Logical layers
1. **airbase-model (Rust):** identifiers, money/price/quantity, instruments, orders, fills, positions, account snapshots, enums and validated value objects.
2. **airbase-core (Rust):** event loop, clock abstraction, message bus, command routing, cache, component lifecycle and deterministic scheduler.
3. **airbase-market (Rust):** data normalization, catalog access, aggregation, quality checks and subscriptions.
4. **airbase-risk (Rust):** deterministic pre-trade and post-trade checks, reservation interface and policy evaluation. Database transaction authority remains in the risk application service.
5. **airbase-execution (Rust):** canonical order state machine, command validation, execution report processing and reconciliation primitives.
6. **airbase-sim (Rust):** virtual clock, fill models, fee/slippage/latency models, deterministic venue simulators and replay.
7. **airbase-adapters:** venue-specific protocols behind ports; Capital.com adapter initially.
8. **airbase-python (PyO3/maturin candidate):** stable typed bindings, Python event handlers, strategy configuration and research APIs.
9. **Application control plane:** identity, policy workflow, persistence, API, operator actions and orchestration. Select Python, Go or Rust after benchmark and team capability review.
10. **Web workstation:** TypeScript/React API-only client; never links native engine or broker credentials directly.

## Runtime ownership
The engine owns in-memory event sequencing, component lifecycle, cache consistency and deterministic processing. Application services own durable transaction boundaries, identity, authorization, policy versions and persistence. Broker owns actual external financial state. Analytics owns derived read models only.

A fast in-process event bus is not durable cross-process messaging. Persist critical commands/events via database transaction plus outbox before dispatch. Cache is rebuildable.

## Message taxonomy
- Data: quote, trade, bar, book update, instrument update.
- Time: timer fired, session boundary, scheduled event.
- Command: submit/cancel/modify order, subscribe/unsubscribe, component lifecycle.
- Event: order accepted, execution report, position changed, risk decision, reconciliation.
- Request/response: account snapshot, historical data, instrument metadata.

Commands express intent; events express facts. Never publish a command as though it were a broker-confirmed fact.

## Component lifecycle
CREATED -> INITIALIZING -> READY -> RUNNING -> STOPPING -> STOPPED; failure transitions to FAILED or QUARANTINED. Startup dependencies are explicit. Crash-only components must be restartable from durable configuration and broker reconciliation, not hidden in-memory assumptions.

## Cache model
Typed cache holds instrument metadata, account snapshots, orders, fills, positions, strategy state and custom projections. Every entry has provenance, environment, source time, receive time and freshness. Cache restore replays state-affecting events in sequence; it does not reconnect to venues or run strategy handlers. After restore, broker reconciliation occurs before new exposure.

## Rust/Python boundary
- Use stable, versioned Python APIs; hide internal Rust layout.
- Convert Python values into validated Rust domain types at boundary.
- Never release the GIL while accessing unsynchronized Python objects.
- Do not expose raw pointers or mutable aliases across FFI.
- Define ownership, lifetime, exception mapping and cancellation behavior.
- Batch market-data transfer where profiling justifies it; avoid per-tick Python callbacks for latency-critical paths.
- Pin Rust toolchain, Python ABI/wheels and maturin/PyO3 versions.
- Test leak behavior and crash isolation under repeated create/destroy and exception paths.

## Performance model
Use monotonic hardware-backed clocks for duration measurement; wall clock for audit timestamps. Nanosecond timestamp representation is not a promise of nanosecond accuracy or execution latency. Benchmark event dispatch, serialization, cache lookup, order state transitions and FFI separately. Report p50/p95/p99/max, CPU, allocation, lock contention and workload characteristics.

## Failure semantics
A component crash cannot silently discard acknowledged financial state. Recover from durable events, rebuild cache, reconnect with bounded backoff, query broker state, reconcile and only then resume exposure. If state is uncertain, enter SAFE/READ_ONLY mode. Strategy crashes quarantine that worker; do not crash central risk or OMS.

## Acceptance
Engine spike demonstrates deterministic event order under fixed inputs, backtest/live interface parity, bounded resource use, FFI safety, restart recovery, benchmark reproducibility and no direct strategy-to-broker path. Nanosecond timestamp storage is tested separately from actual timing precision.

## NautilusTrader v2 compatibility boundary

The reference mapping is defined normatively by [AIR-NT-COMPAT-001](AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md), based on source revision `v2.0.0rc9` / `da6b57aefdd62b44f675e434ffcfefca7f4025dd`. Source-level evidence is recorded in [AIR-NT-RE-002](../research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md). This reference is a release candidate and does not establish adoption or production qualification.

Airbase runtime composition shall distinguish:
- **EngineKernel:** in-process component graph, typed dispatch, clock, cache, market and execution engines.
- **Runtime Orchestrator:** process lifecycle, configuration, environment selection and readiness barrier.
- **Application authorities:** identity, permissions, Risk Authority, transactional reservations, durable OMS/EMS command state and ledger.
- **External authority:** broker-confirmed account, order, execution and position facts, subject to verified broker report semantics.

The in-process event bus is not the durable event ledger. Cross-thread or cross-process producers submit immutable, bounded messages to the state-owning runtime; each aggregate uses explicit sequence/version. Network, persistence and inference work may run asynchronously, but financial state transitions are applied by the designated authoritative owner.

The engine RiskGate may perform low-latency deterministic checks, but the application Risk Authority remains final for portfolio-wide capacity and atomic reservations. PortfolioEngine is a projection; Portfolio Accounting is the durable posting authority. OMS and EMS remain separate Airbase bounded contexts even where the reference engine integrates execution responsibilities.

NautilusTrader v2 source uses single-owner/thread-local and `Rc<RefCell<...>>` patterns in key runtime components. Airbase must explicitly document ownership and channel boundaries rather than sharing mutable engine objects across threads. The Python boundary is versioned and typed; untrusted strategy code remains process-isolated and cannot access broker credentials or mutation interfaces.

## Compatibility status

No Airbase subsystem is certified compatible yet. Status and test IDs are maintained in AIR-NT-COMPAT-001. Compatibility acceptance requires deterministic input normalization, ordered event comparison, per-transition state comparison and an explicit deviation report. The reference release must be re-evaluated against final stable NautilusTrader 2.0.x before any technology lock.

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.2.0-proposed | 2026-12-24 | Reconciled runtime boundaries with pinned NautilusTrader v2 source review; clarified authority, concurrency and compatibility gates. |
