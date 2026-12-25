> **Supersession notice (2026-12-24):** This document remains a historical high-level architecture review and is not source-level evidence. Its original scope limitation remains valid for the review it records. The pinned source-level examination is now tracked in [AIR-NT-RE-002](AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md), and normative Airbase mappings and conformance requirements are owned by [AIR-NT-COMPAT-001](../engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md). Do not use this historical document alone to declare compatibility or adoption.

# NautilusTrader Architecture Reverse-Engineering Review

**Document ID:** AIR-RE-NT-001  
**Version:** 1.1.0-detailed-design  
**Review date:** 2026-12-24  
**Status:** Historical public-documentation analysis; superseded for source-level claims by AIR-NT-RE-002; no code copied or dependency adopted.  
**Owner:** Engineering Research / System Architecture  
**Last reviewed:** 2026-12-24

## Scope and method
This review examines the current official NautilusTrader documentation and public repository descriptions to extract architectural patterns relevant to Airbase. It is not a source-code audit, security assessment, license opinion or performance benchmark. Exact source revision should be pinned before any implementation-level code study. Airbase's implementation must remain original and preserve its own contracts and safety boundaries.

## Observed architecture

### 1. Shared kernel and environment-specific nodes
Nautilus documents a common kernel coordinating shared components, lifecycle, messaging and environment-specific clocks. Backtest and live use common core semantics while adapters provide environment-specific data and execution behavior.

**Airbase application:** adopt a single EngineKernel abstraction with injected clock, data source and execution sink. Define explicit REPLAY, SIMULATION, DEMO and LIVE modes. Do not let mode selection silently change risk policy or bypass environment isolation.

### 2. Message bus and typed messaging
The documented message bus supports publish/subscribe, request/response and command/event routes. Optional external backing is used for selected streams; the documentation distinguishes live transport from durable state recovery.

**Airbase application:** keep a fast in-process typed dispatcher inside a process, and use durable outbox/inbox plus transport for cross-process events. A message bus is not the audit database. Define command, event, data and query semantics separately. Add aggregate sequence, correlation/causation and schema version.

### 3. Cache and state projection
The documented cache maintains in-memory instruments, accounts, orders, positions and recent market data. Engines update cache as events are processed; backing persistence is configurable.

**Airbase application:** implement a rebuildable typed cache with provenance and freshness. Do not treat cache persistence as a complete financial ledger or append-only Black Box. Durable order/fill/audit state must have explicit transaction and evidence guarantees. Rebuild cache from authoritative internal event history, then reconcile with broker before resuming exposure.

### 4. Separate data and execution engines
The architecture separates data subscriptions/requests from execution command routing, order lifecycle, reports, fills and reconciliation.

**Airbase application:** preserve separate MarketData and Execution bounded contexts. The market-data engine owns subscription refcounts, source provenance, sequencing and quality. Execution owns command outcomes and broker report normalization. This prevents feed concerns from contaminating order authority.

### 5. Portfolio and risk
Nautilus documents a portfolio component deriving balances, margin, PnL and exposure from events, and a risk engine validating order fields, balances, quantities, notionals, reduce-only behavior, trading state and rate limits.

**Airbase application:** use an event-derived portfolio projection, but keep Risk Authority as a separate transactional financial authority. Airbase additionally requires atomic portfolio-wide risk reservations across concurrent strategies, policy-version binding, currency conversion freshness and fail-closed behavior. Do not assume a local engine risk check alone is sufficient for cross-worker capital allocation.

### 6. Trader, actors and component lifecycle
The documented Trader coordinates strategy/actor registration, lifecycle, clocks and subscriptions; Actor message dispatch and Component lifecycle are distinct abstractions.

**Airbase application:** separate StrategyWorker identity and event handling from Fleet lifecycle orchestration. Define lifecycle state machines, ownership, restart semantics and quarantine. A strategy must emit intents only and cannot call execution adapters.

### 7. Reconciliation as a first-class live subsystem
Nautilus documents startup reconciliation before strategies start, runtime polling, explicit position reports, missing reports not automatically meaning flat, handling unknown command outcomes, and careful ordering of fills versus snapshots.

**Airbase application:** adopt the startup barrier: do not start autonomous strategy workers until required broker account/order/position state is reconciled or explicitly classified. Missing position reports are unknown, not zero. Preserve source timestamps and query windows; stale snapshots must not erase newer fills. Implement explicit discrepancy classes and manual resolution with immutable correction events.

### 8. Process isolation and operational constraints
The current architecture documentation describes one node per process due to process-wide and thread-local runtime state, with separate processes recommended for parallel execution/isolation.

**Airbase application:** do not assume multiple independent engine kernels can safely share one process until proven. Initially use one engine runtime per process and scale strategy fleets through isolated worker processes. Benchmark IPC and operational overhead before co-locating multiple nodes. This is a deliberate reliability-versus-throughput trade-off.

### 9. Backtest/live parity limits
The official overview describes shared strategy/execution code, while live documentation explicitly calls out venue, transport, timing, persistence, external activity and reconciliation differences that simulation cannot fully reproduce.

**Airbase application:** define parity as shared domain interfaces, lifecycle and deterministic inputs—not identical fills or outcomes. Model spread, latency, fees, financing, rejections, partial fills, gaps and venue constraints. Maintain a live-only recovery suite.

## Airbase adaptation decisions

| Pattern | Airbase disposition | Reason |
|---|---|---|
| Shared engine kernel | Adopt concept | Consistent mode and lifecycle boundary |
| Typed in-process message bus | Adopt concept | Low-overhead internal event dispatch |
| Cache as hot projection | Adopt with constraints | Rebuildable, never financial sole truth |
| Separate data/execution engines | Adopt | Distinct domain ownership |
| Portfolio event projection | Adopt | Consistent accounting view |
| Risk engine | Adapt substantially | Add atomic reservations and portfolio-wide authority |
| Actor/component lifecycle split | Adopt concept | Isolate strategy event logic from fleet control |
| Startup/runtime reconciliation | Adopt and extend | Broker truth before autonomous operation |
| Single-node process assumption | Evaluate | Safer isolation, but measure process and IPC costs |
| Shared strategy semantics | Adopt | Reduce research/production divergence |
| Entire third-party engine as dependency | Reject for initial design | Broker-specific semantics, architecture fit, ownership and long-term control require independent evaluation |

## Implementation spikes
- NT-01: Build a minimal Rust event loop with typed commands/events and deterministic ordering.
- NT-02: Compare single-threaded event dispatch with async fanout; benchmark queueing and backpressure.
- NT-03: Build cache restore from append-only state events and prove equivalence to uninterrupted state.
- NT-04: Simulate stale REST snapshot arriving after a newer fill; ensure no exposure regression.
- NT-05: Run one isolated Python strategy worker through PyO3/API boundary; measure throughput, latency and memory.
- NT-06: Demonstrate startup barrier with broker state mismatch and missing position report.
- NT-07: Compare per-process engine isolation against co-located runtimes under crash injection.

## Source register
1. Official overview: https://nautilustrader.io/docs/latest/concepts/overview/
2. Official architecture: https://nautilustrader.io/docs/latest/concepts/architecture/
3. Official cache: https://nautilustrader.io/docs/latest/concepts/cache/
4. Official live trading: https://nautilustrader.io/docs/latest/concepts/live/
5. Official execution reconciliation: https://nautilustrader.io/docs/latest/concepts/execution/reconciliation/
6. Official backtesting: https://nautilustrader.io/docs/latest/concepts/backtesting/
7. Public source repository: https://github.com/nautechsystems/nautilus_trader

Documentation is rolling and may change. Pin a release/tag/commit and re-check exact behavior before translating observations into implementation requirements.
