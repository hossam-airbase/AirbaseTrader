# AIR-NT-COMPAT-001 — NautilusTrader Engineering Compatibility Specification

**Document ID:** AIR-NT-COMPAT-001  
**Version:** 0.4.0-rc11-source-verified  
**Status:** Proposed normative compatibility target; owner approval and executable conformance evidence pending  
**Owner:** Engine Architecture / System Architecture  
**Last reviewed:** 2026-12-24  
**Reference:** NautilusTrader `v2.0.0rc11`, commit `94490f6e9c61db83253c19a082f45c4ab1079772` (unsigned prerelease tag)  
**Related evidence:** [AIR-NT-RE-002](../research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md)  
**Authority:** This document defines Airbase compatibility requirements. It does not adopt NautilusTrader as an implementation dependency.

## 1. Objective and compatibility definition

Airbase shall be **semantically interoperable at explicitly selected domain boundaries** with the relevant NautilusTrader v2 concepts and behavior. Compatibility is not naming similarity, code reuse, identical internal architecture, or a requirement to make Airbase a NautilusTrader fork.

A subsystem may be marked:
- **COMPATIBLE:** contract and behavioral equivalence demonstrated by pinned, repeatable conformance tests for the declared supported subset.
- **ADAPTABLE:** conceptual fit exists but an Airbase adapter, policy extension or semantic translation is required.
- **GAP:** required Airbase behavior is absent or incompatible.
- **INVESTIGATE:** source/contract evidence is insufficient.
- **NOT APPLICABLE:** explicit reason and boundary recorded.

No major Airbase engine subsystem is declared COMPATIBLE in this baseline. All statuses remain provisional until differential tests execute.

## 2. Architectural compatibility constraints

1. EngineKernel is a composition root for one engine runtime. Application control plane, durable ledger and cross-worker Risk Authority remain separate authorities.
2. In-process dispatch is typed and sequence-controlled. Cross-process transport is not assumed to preserve in-memory ordering without explicit sequence, idempotency and replay contracts.
3. Cache is a rebuildable projection, never sole authority for broker facts, financial postings or portfolio-wide risk reservations.
4. Market-data and execution ports remain distinct.
5. OMS owns canonical business order lifecycle; EMS owns dispatch attempts and broker transport; broker adapter normalizes venue-specific protocol; reconciliation owns broker-fact comparison.
6. Risk Authority is a mandatory authorization boundary for every exposure-increasing action and atomically reserves portfolio capacity before EMS dispatch.
7. PortfolioEngine is a derived view; Portfolio Accounting owns immutable postings and valuation provenance.
8. Strategy/Actor runtime may submit intents and consume authorized events; it cannot obtain unrestricted BrokerPort mutation capability.
9. Replay/backtest/simulation/demo/live share canonical domain contracts and state-transition rules, but execution outcomes need not match.
10. DEMO and LIVE are separate immutable environment scopes. Airbase trading permission is independent of broker account lifecycle. No engine, emergency or recovery path may disable, delete, deactivate or close the broker account.

## 3. Compatibility matrix

| NautilusTrader component | NautilusTrader interface / source | Airbase component | Airbase interface | Status | Required adaptation | Verification |
|---|---|---|---|---|---|---|
| NautilusKernel | `crates/system/src/kernel.rs`; builder/config | EngineKernel | `EngineKernelConfig`, component registry | ADAPTABLE | Keep composition root limited to runtime; inject environment ports; no durable account authority | NT-COMP-001, 002 |
| TradingNode / LiveNode | `crates/live/src/python/node.rs`, live node modules | Runtime Orchestrator | `RuntimeStart`, `RuntimeStop`, health/lifecycle contracts | ADAPTABLE | Explicit DEMO/LIVE isolation, startup reconciliation barrier and operator approval | NT-COMP-003 |
| Trader | `crates/system/src/trader.rs` | EngineComponentRegistry + StrategyFleet | registration/lifecycle events | ADAPTABLE | Separate component registration from process fleet control and authorization | NT-COMP-004 |
| MessageBus | `crates/common/src/msgbus/core.rs` | EngineEventBus | typed commands/events/data, sequence metadata | ADAPTABLE | In-process bus only; durable outbox/inbox and event ledger separate | NT-COMP-005, 006 |
| Cache | `crates/common/src/cache/mod.rs` | EngineStateCache | typed projection/query interface | ADAPTABLE | Rebuildable projection with freshness/provenance; ledger and reservations durable elsewhere | NT-COMP-007 |
| Clock | `crates/common/src/clock/mod.rs` | ClockService | monotonic + UTC + virtual clock ports | ADAPTABLE | Separate audit wall-clock from monotonic durations; deterministic virtual time | NT-COMP-008 |
| Scheduler | Clock timers / Trader callback scheduling | DeterministicScheduler | scheduled event contract | INVESTIGATE | Define ordering, cancellation, catch-up, missed timer and replay semantics | NT-COMP-009 |
| DataEngine | `crates/data/src/engine/mod.rs` | MarketDataEngine | market-data commands/events | ADAPTABLE | Add source provenance, feed sequence/gap/freshness and instrument capability snapshots | NT-COMP-010 |
| ExecutionEngine | `crates/execution/src/engine/mod.rs` | OMS + EMS (separate) | OrderCommand, DispatchAttempt, BrokerExecutionFact | ADAPTABLE | Preserve Airbase ownership split; map venue reports to canonical order events | NT-COMP-011–014 |
| RiskEngine | `crates/risk/src/engine/mod.rs` | Risk Authority + local EngineRiskGate | RiskRequest/Decision/Reservation | GAP | Add cross-worker atomic reservation, policy version and fail-closed durable transaction | NT-COMP-015, 016 |
| Portfolio | `crates/portfolio/src/portfolio.rs` | PortfolioEngine + Portfolio Accounting | PortfolioProjection, LedgerPosting | ADAPTABLE | Separate hot projection from immutable financial ledger and reconciliation | NT-COMP-017 |
| OrderFactory | `crates/common/src/factories/order.rs` | OrderFactory | typed canonical Order aggregate | ADAPTABLE | Map IDs, decimal precision, capability snapshot, environment/account scope | NT-COMP-018 |
| Strategy | `crates/trading/src/strategy/core.rs` | StrategyWorker / Strategy SDK | TradeIntent and read-only market/context API | ADAPTABLE | Prohibit direct broker mutation; bind strategy/config digest and intent expiry | NT-COMP-019 |
| Actor | `crates/common/src/actor/` | EngineActor / Worker | typed subscriptions and bounded message handlers | ADAPTABLE | Explicit actor capability grants, mailbox bounds, timeout and isolation | NT-COMP-020 |
| Component lifecycle | `crates/common/src/component.rs` | ComponentLifecycle | state transition contract | ADAPTABLE | Define restart/quarantine vs trading permission and durable state | NT-COMP-021 |
| BacktestingEngine | `crates/backtest/src/engine.rs` | BacktestingEngine | deterministic input/replay/execution ports | ADAPTABLE | Shared canonical transitions; explicit model assumptions and experiment manifest | NT-COMP-022 |
| Execution algorithms | `crates/trading/src/algorithm/{mod.rs,core.rs,twap.rs,config.rs}` | ExecutionAlgorithmRuntime | constrained execution plan / child-order commands | ADAPTABLE | Parent Strategy owns positions; child order submit routes through NT RiskEngine; Airbase requires per-child Risk Authority/OMS/EMS authorization and broker-confirmed cancel semantics | NT-COMP-023, 037, 038 |
| Instrument model | `crates/model/src/instruments/` | InstrumentDefinition | decimal/tick/step/multiplier/currency/capabilities | ADAPTABLE | Preserve broker instrument identity and metadata version; never infer unsupported capability | NT-COMP-024 |
| Reconciliation | `crates/execution/src/reconciliation/{orders,positions}.rs`, `crates/live/src/node/reconciliation.rs` | ReconciliationEngine | BrokerSnapshot, ExecutionFact, Discrepancy | ADAPTABLE | Broker evidence immutable; missing report UNKNOWN; stale snapshot cannot overwrite newer fills; NT's inferred/synthetic reconciliation fills are not broker facts and must remain a separate Airbase evidence class | NT-COMP-025–027, 041 |
| Persistence / event store | `crates/event_store/src/{writer,backend/redb,verifier,replay}.rs`, `crates/persistence/src/` | Event Ledger + Projection Store | Append-only envelope, snapshot and replay contract | ADAPTABLE WITH OPEN DURABILITY QUALIFICATION | Bounded writer, durable watermark after batch commit, contiguous sequence, hash/index verification and state-only replay inspected; filesystem/power-loss and Airbase ledger durability remain unverified | NT-COMP-028, 040 |
| Rust/Python bindings | `crates/trading/src/python/algorithm.rs`, `crates/common/src/python/`, `python/pyproject.toml`, workspace Cargo.toml | Airbase Python API / PyO3 boundary | versioned typed FFI | ADAPTABLE | Pinned NT PyO3 0.30.1/maturin 1.16.0/Python 3.13–3.15; unsendable wrapper and callback exception semantics are reference-specific; Airbase must independently define GIL, worker isolation, ABI and shutdown policy | NT-COMP-029–031, 039 |
| Streaming / transport | common live/backing and adapter modules | Internal Transport | versioned event stream | INVESTIGATE | Distinguish delivery from durability; define ordering, replay, backpressure and reconnect | NT-COMP-032 |
| Runtime monitoring | live runner, logging/tracing modules | Runtime Observability | health, lag, state and readiness | ADAPTABLE | Instrument per-component state, reconciliation lag, queue depth and exposure uncertainty | NT-COMP-033 |

## 4. Canonical interface mapping

### 4.1 Domain types

| Nautilus domain concept | Airbase canonical type | Mapping rule |
|---|---|---|
| Instrument | InstrumentDefinition | Broker mapping, contract type, quote/base/settlement currencies, precision, tick/step, multiplier and capability snapshot are explicit. |
| Price / Quantity / Money | Decimal value objects | No binary floating-point for authoritative financial arithmetic; preserve scale and rounding policy. |
| Order | Order aggregate | Stable Airbase order ID, intent ID, account/environment, instrument, side, type, TIF, quantity, limit/stop, protection and state version. |
| Order event | OrderLifecycleEvent | Typed event with aggregate sequence, occurred/received/recorded times and causal identifiers. |
| Fill | BrokerExecutionFact | Only broker-confirmed execution evidence increments confirmed filled quantity. Corrections append reversal/correction facts. |
| Position | PositionProjection | Netting/hedging account semantics explicit; projection is reconciled against broker facts. |
| Account | BrokerAccountReference + AccountSnapshot | Account identity/environment immutable; snapshot carries source, currency, as-of time and freshness. |
| Strategy | StrategyDefinition + StrategyVersion | Immutable artifact/config digest, capability grants and lifecycle. |
| Command | Versioned command envelope | Idempotency key, request digest, actor, scope, expiry, correlation and causation. |
| Event | Versioned event envelope | Producer, schema version, event ID, aggregate ID/version, sequence, source and timestamps. |

No lossy implicit conversion is allowed. Unsupported NautilusTrader or broker-specific fields are retained in an adapter extension envelope only when schema-governed and non-authoritative to core policy.

### 4.2 Order and execution behavior

Airbase conformance shall compare the supported order lifecycle subset, including:
- Initialized / validated / risk-approved / reserved.
- Dispatch pending / submission unknown / broker acknowledged / broker rejected.
- Partially filled / filled.
- Cancel pending / cancel unknown / canceled / cancel rejected.
- Amend pending / amend unknown / amended / amend rejected.
- Expired / denied / rejected.
- Execution correction, bust/void and reconciliation-driven repair where supported.

Airbase-specific pre-dispatch risk reservation is an intentional extension. A NautilusTrader state transition that does not model Airbase's RiskReservation shall be compared only after a mapping rule is declared; never erase Airbase's authorization evidence to force apparent parity.

A timeout after possible broker write MUST produce SUBMISSION_UNKNOWN. No automatic resubmission is permitted until reconciliation resolves the original attempt or an explicit risk-reviewed exception proves safe idempotency.

### 4.3 Netting and hedging

The instrument/position model comparison must declare account mode:
- **NETTING:** one net position per account/instrument/direction model as supported by the selected broker semantics.
- **HEDGING:** distinct position identities and allocations may coexist for an instrument.
- **UNKNOWN/UNVERIFIED:** no position aggregation or close-all assumptions; block exposure increase until account semantics are verified.

NautilusTrader netting/hedging behavior shall be tested per supported instrument/venue model; Airbase must not infer Capital.com behavior from NautilusTrader defaults.

## 5. Runtime and concurrency compatibility

| Concern | Required Airbase contract |
|---|---|
| Rust core | EngineKernel, model, state transitions and deterministic dispatch use typed Rust domain contracts. |
| Python | Strategy authoring, quantitative research and approved orchestration use versioned APIs; Python is not a second authority for order/risk state. |
| PyO3/maturin | Pin toolchain, Python ABI, PyO3/maturin and wheel targets; test ownership, lifetimes, panic/exception translation, callback re-entry and shutdown. |
| Thread ownership | Declare the owner thread for mutable engine state; cross-thread producers communicate through bounded channels and enqueue immutable messages. |
| Process isolation | Untrusted strategy/model workers are isolated processes with explicit resource quotas and no broker secrets. |
| Async I/O | Network, persistence and inference are async/background tasks; they return results to the authoritative state owner through versioned messages. |
| Ordering | Every aggregate has monotonic sequence/version; global ordering is not assumed across independent aggregates. |
| Backpressure | Bounded queues, overload signals and deterministic degradation; never silently drop financial commands/events. |
| Serialization | Versioned schemas; decimal, timestamp, enum and identifier encodings are canonical and round-trip tested. |
| Shutdown | Stop new dispatch, drain or durably record in-flight commands, preserve uncertain outcomes, flush audit/outbox and require reconciliation before restart. |

NautilusTrader's source includes `Rc<RefCell<...>>` ownership patterns in core components and thread-local message-bus behavior. Airbase may use similar single-owner state semantics but must not share non-thread-safe objects across worker threads. Any use of `Arc<Mutex<...>>`, channels or Tokio must be justified by measured workload and ownership invariants.

## 6. Differential conformance test specification

All tests below are required specifications; none is claimed executed.

| Test ID | Test | Method | Acceptance criteria |
|---|---|---|---|
| NT-COMP-001 | Kernel composition parity | Instantiate mapped component graph in both systems | Same declared component set and dependency graph for supported profile; unsupported components explicitly listed |
| NT-COMP-002 | Lifecycle ordering | Compare initialize/start/stop/dispose traces | No illegal transition; deterministic dependency order; restart leaves no duplicate subscriptions |
| NT-COMP-003 | TradingNode startup barrier | Inject broker state mismatch / incomplete reports | Strategies cannot start exposure before reconciliation readiness |
| NT-COMP-004 | Trader/registry mapping | Register/remove/restart actors and strategies | Identity and lifecycle mapping stable; duplicate registration rejected deterministically |
| NT-COMP-005 | Message routing | Compare typed publish/subscribe/request-response traces | Same subscriber set and per-topic order for deterministic test input |
| NT-COMP-006 | Event durability separation | Crash after publish and before consumer acknowledgement | Durable event/outbox recovery has no silent loss or duplicate side effect |
| NT-COMP-007 | Cache projection | Replay event sequence into clean cache | Projection matches reference state; cache rebuild is deterministic |
| NT-COMP-008 | Clock parity | Fixed virtual clock and timer schedule | Exact event-time and timer-fire ordering under supported precision |
| NT-COMP-009 | Scheduler edge cases | Cancellation, same-time timers, missed deadlines | Deterministic tie-break and documented catch-up behavior |
| NT-COMP-010 | Data normalization | Normalize identical instrument/quote/trade/bar fixtures | Field values, precision, timestamps and source provenance match declared mapping |
| NT-COMP-011 | Order creation | Equivalent order inputs | Same normalized order semantics; invalid values rejected with mapped reason |
| NT-COMP-012 | Partial fills | Sequence of partial execution reports | Cumulative quantity and remaining quantity match after each event |
| NT-COMP-013 | Cancel race | Fill and cancel acknowledgements in varied order | Final state derived from authoritative events; no impossible negative remaining quantity |
| NT-COMP-014 | Amend race | Amend acknowledgement, fill and reject permutations | Versioned order terms and filled quantity remain internally consistent |
| NT-COMP-015 | Risk denial | Boundary and invalid input corpus | Every exposure-increasing request is denied absent valid approval/reservation |
| NT-COMP-016 | Atomic reservation concurrency | N concurrent intents against one capacity limit | No oversubscription; serializable/linearizable accepted reservation total |
| NT-COMP-017 | Portfolio calculations | Same event/mark/FX fixture | Position quantity, average price, realized/unrealized PnL and margin match defined rounding model |
| NT-COMP-018 | OrderFactory | Property-based construction corpus | Canonical IDs, precision, defaults and validation behavior stable |
| NT-COMP-019 | Strategy isolation | Strategy attempts direct execution or credential access | Denied; only TradeIntent emitted; authorization is independently checked |
| NT-COMP-020 | Actor/component lifecycle | Crash, restart, timeout and quarantine | Worker failure isolated; no authority state corruption |
| NT-COMP-021 | State machine | Model-based generated valid/invalid transition sequences | No invalid transition accepted; event history reconstructs current state |
| NT-COMP-022 | Backtest replay | Same data, clock, seed and configuration | Deterministic event trace and results for supported deterministic models |
| NT-COMP-023 | Execution algorithms | Parent/child order, cancel and partial-fill scenarios | Parent/child quantities, reservations and broker dispatch remain consistent |
| NT-COMP-024 | Instrument model | Tick/step/contract/FX fixture matrix | No precision loss; invalid increment rejected |
| NT-COMP-025 | Reconciliation matching | Broker order/fill/position snapshots | Matching discrepancies and resulting canonical projection agree with declared mapping |
| NT-COMP-026 | Stale snapshot | New fill followed by older snapshot | Older snapshot cannot regress confirmed fill/position state |
| NT-COMP-027 | Unknown submit | Timeout after broker receives request | State remains unknown until lookup/history reconciliation resolves it; no blind retry |
| NT-COMP-028 | Event store recovery | Crash at each persistence boundary | Replay integrity, sequence and hash verification pass; no acknowledged evidence lost under declared model |
| NT-COMP-029 | Rust/Python serialization | Round-trip canonical model fixtures | No value, precision, enum or timestamp loss |
| NT-COMP-030 | FFI fault isolation | Python exception, Rust panic boundary, callback re-entry | Failure is contained and reported; core financial state remains consistent |
| NT-COMP-031 | ABI/build matrix | Supported Python/Rust target matrix | Reproducible wheel/build metadata; unsupported targets fail explicitly |
| NT-COMP-032 | Streaming resilience | Disconnect, duplicate, gap, reorder and backpressure | Gap is detected; replay/resync works; no silent financial event loss |
| NT-COMP-033 | Observability | Inject component and queue faults | Readiness, health, lag, freshness and exposure uncertainty are visible and alertable |
| NT-COMP-037 | Execution algorithm authority boundary | Parent order plus spawned child orders; attempt direct dispatch and local cancel edge cases | Every child is independently risk-authorized and enters OMS/EMS; local cancel cannot be presented as broker cancellation |
| NT-COMP-038 | TWAP schedule and recovery | Fixed horizon/interval, precision, remainder, timer stop/resume and submit failure fixtures | Exact parent quantity conservation; deterministic child schedule; no child loss or duplicate after failure |
| NT-COMP-039 | Python execution-algorithm callback boundary | Callback exceptions, weakref lifetime, exclusive borrow, thread-affinity and shutdown fixtures | No unsafe cross-thread access; exception policy explicit; engine financial state remains consistent |
| NT-COMP-040 | Event-store durable acknowledgement and corruption | Writer backpressure, batch commit, abrupt drop, seal, gap/hash/index corruption and snapshot-tail replay | Acknowledged high watermark only after commit; failed writer halts; corruption is detected; replay performs no external side effect |
| NT-COMP-041 | Snapshot reconciliation and replay correction | Replayed fills around position snapshots, netting zero-crossings, inferred fills and synthetic adjustment fixtures | No duplicate position application; broker facts remain immutable; synthetic correction cannot be mistaken for broker execution evidence; reconciliation must complete before LIVE dispatch |

### Differential comparison algorithm

For each scenario:
1. Pin both engine revisions, configuration, instrument metadata and model version.
2. Build normalized inputs with identical timestamps and decimal precision.
3. Execute the same event sequence in isolated harnesses.
4. Capture commands, events, state snapshots, rejection reasons and output metrics.
5. Normalize only explicitly approved identifier/time/environment differences.
6. Compare ordered event sequences and per-aggregate state after every event.
7. Compare arithmetic using exact decimal equality where contractually exact; otherwise use a documented tolerance derived from rounding policy, never an arbitrary epsilon.
8. Emit a machine-readable deviation report with test ID, first divergence, expected/actual values, source path, owner and disposition.
9. Preserve fixtures and results with content hashes.

## 7. Required deviation register

| Deviation ID | Difference | Classification | Required action |
|---|---|---|---|
| NT-DEV-001 | Airbase Risk Authority performs durable portfolio-wide atomic reservations beyond a local engine risk check | Intentional safety extension | Preserve as normative Airbase authority; prove concurrent reservation correctness |
| NT-DEV-002 | Airbase keeps OMS and EMS as separately owned bounded contexts | Intentional domain boundary | Map NautilusTrader integrated execution engine behind separate Airbase contracts |
| NT-DEV-003 | Airbase broker facts and financial ledger are immutable evidence; cache is rebuildable | Intentional authority distinction | Validate append-only correction/replay and reconciliation |
| NT-DEV-004 | Airbase requires operator LIVE activation and immutable DEMO/LIVE separation | Product safety requirement | Verify all mode and adapter paths; no broker account lifecycle operations |
| NT-DEV-005 | NautilusTrader v2.0.0rc11 is an unsigned release candidate | Reference maturity risk | Revalidate against final stable 2.0.0 and record changes |

Any new difference discovered in testing must be added here; unexplained divergence blocks compatibility acceptance.

## 8. Acceptance gates

- [ ] Exact NautilusTrader release and commit pinned in test manifests.
- [ ] Airbase interface versions and supported subset approved.
- [ ] All 41 differential tests implemented in a separate conformance harness.
- [ ] No test result claimed without artifact, command, environment and commit.
- [ ] Every deviation classified intentional, accepted adaptation, defect or open.
- [ ] Risk, OMS, EMS, Portfolio and reconciliation owners approve mappings.
- [ ] License/security review completed before any code or dependency adoption.
- [ ] Final stable NautilusTrader 2.0.x release reviewed before technology lock.

## 9. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-compatibility-baseline | 2026-12-24 | Established component mapping, Airbase deviations, runtime requirements and 33 differential conformance test specifications. |


## 10. Explicit high-risk semantic deviations

### 10.1 Risk bypass

The pinned NautilusTrader RiskEngine contains a configurable `bypass` branch that forwards a submit command directly to execution. Airbase SHALL NOT expose an equivalent production bypass through operator, strategy, AI, API, configuration or emergency controls. A test-only bypass, if ever needed, must be compile-time/test-harness scoped, unavailable in production artifacts, and independently proven unreachable in LIVE. Risk Authority unavailability fails closed for exposure increase.

### 10.2 Inferred fills

The reference ExecutionEngine may infer fill events for execution clients whose reports do not require authoritative fills; for clients requiring authoritative fills, fill-dependent state transitions are deferred until fill reports arrive. Airbase canonical `BrokerExecutionFact` and confirmed filled quantity SHALL advance only from verified broker execution evidence. Any estimate, inferred fill or simulator fill must use a distinct non-authoritative type and cannot satisfy reconciliation or ledger posting as a broker-confirmed fill.

### 10.3 Fill corrections and snapshots

A snapshot may report a cumulative fill decrease that represents a void/correction. Airbase must require verified snapshot scope/freshness and explicit broker evidence, preserve the original fact, and append a correction/reversal record. A stale or incomplete snapshot cannot decrease confirmed cumulative fills.

Additional required tests:

| Test ID | Test | Acceptance criteria |
|---|---|---|
| NT-COMP-034 | Risk bypass negative-path | All production builds/configurations reject or make the bypass capability unreachable; no actor/agent/API path can route around Risk Authority |
| NT-COMP-035 | Inferred vs confirmed fill typing | Simulated/inferred estimates never increment broker-confirmed filled quantity or post to the authoritative broker execution ledger |
| NT-COMP-036 | Snapshot correction evidence | Fill decrease is accepted only with fresh, complete, broker-authoritative correction evidence; original fact remains immutable and reversal is linked |

## 11. Revision history

| Version | Date | Change |
|---|---|---|
| 0.2.0-compatibility-safety | 2026-12-24 | Added explicit no-risk-bypass, inferred-fill authority and snapshot correction constraints with three additional differential tests. |
| 0.3.0-compatibility-source-verified | 2026-12-24 | Added source-verified execution-algorithm, Python callback and event-store conformance requirements; corrected pinned source paths and expanded the differential suite to 40 tests. |
| 0.4.0-rc11-source-verified | 2026-12-24 | Re-pins the latest v2.0.0rc11 source, updates PyO3/maturin facts, adds replay/reconciliation correction conformance and expands the differential suite to 41 tests. |
