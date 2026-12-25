# AIR-NT-COMPAT-001 — NautilusTrader Engineering Compatibility Specification

**Document ID:** AIR-NT-COMPAT-001  
**Version:** 0.10.0-proposed  
**Status:** Proposed compatibility baseline; conformance not yet established  
**Owner:** Engine Architecture / Trading Systems Engineering  
**NautilusTrader tag:** v1.231.0  
**NautilusTrader commit:** 27a8e54e7ac3c57d6cbf8891f0283dfbaee97317  
**Reverse-engineering evidence:** [AIR-NT-RE-002](../research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md)  
**Airbase baseline:** db7b5db9ba97fa6c8de99aeda71164d5af858e88

## 1. Purpose and compatibility definition

Compatibility means Airbase's normalized domain semantics and externally observable engine behavior can be mapped to NautilusTrader concepts without silently changing meaning, losing broker evidence, bypassing risk authority or corrupting deterministic replay.

Compatibility does not mean identical class names, direct dependency adoption, replacing Airbase broker-facing authority, treating cache as durable truth, treating every Nautilus event as a broker-confirmed fact, or claiming parity before differential tests pass.

Every subsystem remains NOT VERIFIED unless an explicit source-backed mapping and test evidence establish otherwise.

## 2. Non-negotiable Airbase boundaries

1. Capital.com remains the initial broker integration; DEMO and LIVE remain separate.
2. Broker facts are authoritative for external order, execution, position and account observations.
3. Risk Authority is the sole Airbase authorization boundary for exposure-increasing actions.
4. OMS owns the logical order aggregate; EMS owns broker dispatch attempts and transport outcomes.
5. Position and portfolio projections consume confirmed broker execution facts and explicit correction records.
6. Durable ledger/audit/event evidence is separate from in-memory engine cache.
7. AI agents may propose and request actions only through scoped authorization; no direct unrestricted broker execution.
8. Operator authority is required for LIVE activation.
9. Broker account lifecycle is independent of Airbase trading permissions. No compatibility design may disable, delete, deactivate or close a broker account.
10. An unknown external submission outcome is reconciled before retry; no blind resend.

## 3. Target integration model

Logical flow:

- Operator / IAM / Agent policy -> Trade Intent Gateway -> Risk Authority -> OMS logical Order aggregate.
- OMS commits its state and a durable event/outbox record.
- Runtime Orchestrator composes Clock, Scheduler, typed Event Bus, Data Engine, Strategy/Actor Runtime, EMS, Portfolio projections, State Cache and Reconciliation.
- EMS dispatches through the Capital.com Adapter to the selected DEMO or LIVE environment.
- Broker reports flow to Reconciliation and become immutable broker facts with provenance.
- Confirmed facts update projections and accounting through explicit contracts.
- Durable application authority remains outside volatile runtime memory.

This is a logical boundary, not a deployment topology. Process topology requires a separate ADR.

## 4. Formal compatibility matrix

| NautilusTrader component | NautilusTrader interface/source | Airbase component | Airbase interface | Compatibility status | Required adaptation | Verification test |
|---|---|---|---|---|---|---|
| Kernel | NautilusKernel; crates/system/src/kernel.rs | Engine Kernel / Runtime Orchestrator | EngineRuntimePort, lifecycle contract | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Keep durable authority external; explicit environment/process identity, startup ordering, failure cleanup | Lifecycle contract + crash-at-each-startup-stage |
| TradingNode | TradingNode; nautilus_trader/live/node.py; TradingNodeBuilder | Runtime Orchestrator | RuntimeAssembly, adapter factory registry | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Gate client registration by environment and capabilities | DEMO/LIVE isolation and factory rollback |
| Trader | Trader; crates/system/src/trader.rs | Strategy/Actor Supervisor | ComponentRegistry | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Explicit per-component permissions and fault domains | Lifecycle/property and duplicate registration tests |
| MessageBus | MessageBus; crates/common/src/msgbus/core.rs | Event Bus | Versioned typed command/event envelopes | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Durable outbox/inbox; sequence, idempotency and schema versioning | Ordering, duplicate, crash-between-commit-and-publish |
| Cache | Cache; crates/common/src/cache | State Cache | Projection/cache repository interfaces | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Rebuildable cache only; no durable risk/order/ledger authority | Cache loss/rebuild and projection equivalence |
| Clock | Clock; crates/common/src/clock.rs | Clock / Scheduler | ClockPort, SchedulerPort | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Live/replay/test clock semantics, monotonic deadlines, timestamp provenance | Deterministic timer ordering and replay |
| DataEngine | DataEngine; crates/data/src/engine; live Python engine | Data Engine | MarketDataPort, normalized data events | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Staleness, quality, source/receive timestamps, bounded backpressure | Queue saturation, reconnect and normalized data comparison |
| ExecutionEngine | ExecutionEngine; crates/execution/src/engine; live Python engine | EMS | ExecutionAttemptPort, broker reports | SEMANTIC GAP; NOT VERIFIED | Separate logical OMS order from immutable EMS attempt; ambiguous submission policy | Submit/cancel race, timeout/reconcile, duplicate fill |
| RiskEngine | RiskEngine; crates/risk/src/engine; live Python engine | Risk Authority | RiskDecisionPort, reservation/grant contract | SEMANTIC GAP; NOT VERIFIED | Durable cross-strategy reservations and exact request-bound grants | Concurrent reservation, stale grant, bypass-negative |
| Portfolio | Portfolio; crates/portfolio/src/portfolio.rs | Portfolio / Accounting Projections | PortfolioProjectionPort, ledger posting contract | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Separate valuation projections from immutable double-entry ledger | Worked examples, multi-currency and reconciliation |
| OrderFactory | OrderFactory; crates/common/src/factories/order.rs | OMS Order Factory | Canonical order construction API | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Broker capability validation, request digest, instrument increments | Order normalization round-trip and invalid precision |
| Strategy | Native Strategy and Python bindings | Strategy Runtime | Versioned Strategy SDK | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Strategy outputs intents only; no direct broker authority | SDK contract and unauthorized dispatch |
| Actor | DataActor / Actor runtime | Actor/Component Runtime | Actor lifecycle and permission envelope | INVESTIGATE | Supervision, resource budgets, actor identity and tool scopes | Fault isolation, timeout and restart |
| Component lifecycle | Component state/lifecycle helpers | Component Supervisor | Lifecycle state contract | INVESTIGATE | Define legal states and failed-start compensation | State-machine/property tests |
| BacktestingEngine | crates/backtest/src | Backtesting Engine | Deterministic simulation interface | INVESTIGATE | Include CFD spread, financing, margin, broker protection and execution costs | Differential backtest fixtures |
| Execution algorithms | Trader registration; nautilus_trader/execution/algorithm.pyx; examples | Execution Algorithm Runtime | Scoped child-order plan API | INVESTIGATE | Algorithm can split/pace orders but cannot widen Risk authorization | Parent/child cumulative exposure and cancel/restart |
| Instrument model | crates/model/src/instruments; CFD type | Instrument Catalog | Normalized instrument contract | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Map broker EPIC, currency, precision, min/max, lot size, margin and protection | Broker metadata round-trip and precision |
| Reconciliation | crates/execution/src/reconciliation; live execution reconciliation | Reconciliation Engine | Broker fact ingest + discrepancy workflow | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Preserve raw broker facts, corrections and inferred projections distinctly | Missing/duplicate/late fill and discrepancy |
| Persistence/state recovery | Kernel save/load, cache database adapter, event-store hooks | Durable Event Ledger / State Recovery | Outbox, snapshots, immutable facts | SEMANTIC GAP; NOT VERIFIED | Durable event sequence and transactional DB authority; broker startup reconciliation | Crash/restart/replay equivalence |
| Rust/Python bindings | PyO3 and crates/*/src/python | Rust core + Python quant interface | Typed FFI / Strategy SDK | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Specify GIL, ownership, thread affinity, serialization and error boundaries | FFI stress, lifetime, cancellation and determinism |
| Streaming/transport | MessageBus external egress codecs and live clients | IPC / Streaming Gateway | Versioned internal transport contracts | INVESTIGATE | Explicit trust boundary, schema evolution, authentication, bounded queues | Fuzz, compatibility, backpressure and auth |
| Runtime monitoring | Logging, engine checks, live loops | Observability / Runtime Health | Health, metrics, trace and audit contract | PARTIAL CONCEPTUAL FIT; NOT VERIFIED | Correlate every command/order/attempt/fill/reconciliation | Fault injection and telemetry completeness |

## 5. Canonical Airbase semantic mapping

### 5.1 Orders and execution

NautilusTrader's order/event lifecycle provides a reference vocabulary for initialized, submitted, accepted, pending update/cancel, updated, canceled, rejected, expired, filled and fill-voided events. Airbase must not flatten these into a single broker call status.

Airbase's required aggregates remain:

- OMS Order: business request, requested terms, risk authorization reference, cumulative confirmed fills, cancel intent and aggregate version.
- EMS ExecutionAttempt: immutable external dispatch attempt, transport outcome, broker references, raw request/response evidence and reconciliation state.
- BrokerExecutionFact: immutable broker-originated execution evidence, with correction/void linkage where supported.
- Position projection: broker-confirmed or explicitly reconciled state, rebuildable from facts.
- Ledger transaction: immutable financial posting; not a direct mirror of an order status.

A Nautilus event is mapped by semantic meaning and evidence provenance, not by matching class names.

### 5.2 Unknown submission outcome

If the adapter times out after dispatch may have occurred, Airbase transitions the attempt to an unresolved state. It retains conservative risk reservation, queries/reconciles broker orders and executions, and only creates a new attempt after authoritative evidence proves the earlier attempt did not create exposure and Risk Authority reauthorizes the exact request. A transport timeout is not a broker rejection.

### 5.3 Partial fills, cancel races and corrections

Confirmed fills are append-only facts. A cancel acknowledgement is not a cancellation fact until broker evidence confirms the remaining quantity is canceled. A late fill after cancel request is applied and reconciled. Fill corrections/voids append compensating facts; they never erase original evidence. Aggregate quantities are derived using instrument precision and unique broker execution identity.

### 5.4 Netting and hedging

NautilusTrader exposes OMS mode concepts and portfolio/position structures. Airbase must preserve account-level broker position semantics. A netting account aggregates opposing fills according to broker rules; a hedging account preserves separately addressable long/short positions/deals where supported. Airbase must not infer account mode from instrument naming or strategy behavior.

### 5.5 Risk and portfolio

NautilusTrader RiskEngine command filtering and Portfolio valuation are reference subsystems, not proof that Airbase's account-wide reservation and accounting requirements are met. Airbase Risk Authority remains deterministic and centralized. Portfolio projections are reconciled with broker facts; financial ledger balances are derived through explicit accounting entries.

## 6. Runtime, concurrency and language boundary

Airbase target: Rust for deterministic execution-critical domain logic and state machines; Python for strategy research/quantitative workflows behind a typed, versioned interface.

Required contract:

- Every runtime component declares owner thread/task and lifecycle.
- No unsynchronized shared mutable state crosses worker/process boundaries.
- Every queue has bounded capacity, overflow behavior, backpressure and shutdown semantics.
- Every Python callback has timeout/cancellation/error handling and explicit GIL behavior.
- Serialization preserves Decimal/price/quantity precision and schema version.
- Process isolation is preferred for untrusted or failure-prone AI/strategy workloads; exact topology requires ADR.
- IPC authenticates peers, authorizes commands and applies message-size/rate limits.
- No IPC or strategy path bypasses Risk Authority.
- Resource ownership and cleanup are explicit for timers, sockets, clients, tasks and FFI objects.

The inspected Nautilus Rust kernel uses Rc<RefCell<...>> shared handles in key orchestration paths, while its live Python node/engines use asyncio queues. This is evidence of implementation choices at the pinned revision, not a universal concurrency guarantee. Airbase must establish its own thread-safety model rather than copying those primitives by name.

## 7. Differential conformance specification

Each differential fixture contains normalized instrument metadata and precision, deterministic clock seed and event timestamps, initial account/order/position/portfolio snapshots, input command/event sequence, pinned Nautilus result where semantics overlap, Airbase result, and explicit expected deviations with rationale.

Compare normalized order/instrument inputs; ordered event sequences and provenance; state transitions; cumulative fills and fees; cancel/amend race outcomes; netting/hedging positions; margin/equity/PnL where payoff models are identical; deterministic replay output/event hashes; and reconciliation under duplicate, missing, delayed and corrected broker reports.

Do not compare floating-point serialized strings blindly. Use declared precision, currency, rounding mode and tolerances. Every tolerance must be justified by instrument contract and must not conceal missing broker facts.

## 8. Conformance gates and acceptance criteria

A subsystem may be marked COMPATIBLE only when source revision and interface are pinned; semantic mapping and intentional deviations are documented; Airbase schema is versioned; required transition/failure cases have tests; differential fixtures are reproducible; no Risk Authority, broker truth or ledger invariant is violated; owner approves; and test evidence references exact Airbase commit/toolchain.

Allowed statuses: NOT ASSESSED, INVESTIGATE, PARTIAL, INCOMPATIBLE, COMPATIBLE, REJECTED. Compatibility cannot be inferred from architectural resemblance.

## 9. Explicit decisions and open ADRs

| Decision | Proposed disposition | Approval |
|---|---|---|
| Use NautilusTrader as mandatory compatibility reference | ACCEPT as design/conformance reference, not automatic runtime dependency | Pending owner |
| Replace Airbase OMS/EMS aggregates with Nautilus order state | REJECT | Pending owner |
| Use in-memory cache as durable authority | REJECT | Non-negotiable |
| Adopt RiskEngine as sole Airbase Risk Authority without extension | REJECT | Pending owner |
| Reuse typed model, lifecycle, event-driven and reconciliation patterns | ADAPT subject to source/test/license review | Pending owner |
| Rust core / Python strategy boundary | ADAPT; specify FFI and process boundaries | Pending owner |
| Add NautilusTrader LGPL code as dependency or copy code | INVESTIGATE; legal approval required | Pending legal review |

## 10. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-proposed | 2026-12-25 | Established pinned compatibility target, matrix, semantic mapping and conformance gates; all subsystem compatibility claims remain unverified. |


## 11. Pinned-source clarifications that constrain compatibility

The following details are source-verified at the pinned NautilusTrader revision and are normative constraints on the Airbase mapping:

1. **MessageBus routing is not interchangeable.** Typed and Any-based routing use separate internal paths. A publisher/subscriber mismatch can silently lose messages. Airbase must detect mismatched route registration and test it explicitly; cross-process durability remains an outbox/inbox responsibility.
2. **Live queue capacity does not bound all pending work.** The Python live engines use bounded asyncio queues, but when full the shared enqueuer creates pending asynchronous `put` tasks. Airbase must budget queue contents plus pending producers/tasks and define shutdown drain/cancellation semantics.
3. **Fail-stop behavior is explicit.** Live RiskEngine and ExecutionEngine queue handlers either request graceful system shutdown or terminate the process immediately on configured exception behavior. Airbase must make its supervisor/recovery policy explicit and must not equate process exit with safe broker-state recovery.
4. **Replay is not live restart.** Nautilus event-store replay restores cache state and opens a child inspection run while skipping engine/client/trader startup and live reconciliation. Airbase live startup must independently reconcile broker orders, executions, positions, account and protection before authorizing exposure.
5. **ExecutionEngine spans multiple Airbase ownership domains.** Nautilus execution orchestration handles order commands/events, execution reports, positions and reconciliation. Airbase deliberately splits OMS, EMS, Position Management and Reconciliation; compatibility must preserve Airbase ownership rather than clone the Nautilus boundary.
6. **Reconciliation may infer missing events.** Nautilus can synthesize inferred fill/order events from reports and local state. Airbase must classify inferred reconstruction separately from immutable raw broker facts and must never present inferred data as a broker-originated confirmation.
7. **Strategy OrderApi is not Airbase Strategy SDK parity.** Nautilus strategy APIs can construct order objects and expose execution-oriented order methods. Airbase strategy and AI workers remain intent-only; any conversion to Nautilus-style order objects must occur behind Risk Authority and OMS/EMS.
8. **Price/Quantity conversions have explicit rounding paths.** The source documents banker's rounding for Decimal conversion and also provides floating-point constructors. Airbase broker-wire financial inputs must avoid lossy float round trips and must bind precision/increment/rounding policy to versioned instrument metadata.
9. **Portfolio and cache are projections.** Nautilus cache and Portfolio expose useful query, margin, balance, PnL and position state. They do not replace Airbase's immutable financial postings, external broker fact store or durable risk reservation records.
10. **Performance numbers are not independently verified here.** MessageBus source comments include upstream benchmark comparisons; this review inspected the comments but did not run the benchmark suite. No performance claim is accepted as Airbase evidence.

## 12. Airbase differential conformance additions

The following tests are required before any relevant matrix row can move from PARTIAL/INVESTIGATE to COMPATIBLE:

| Test ID | Scenario | Required assertion |
|---|---|---|
| NT-COMP-001 | Typed publisher with Any subscriber and inverse | Mismatch rejected or detected; no silent event loss |
| NT-COMP-002 | Saturated live queue with sustained producer pressure | Total pending work remains within Airbase memory/deadline budget; critical facts are durably retained |
| NT-COMP-003 | Queue worker exception | Airbase supervisor transitions to declared degraded/fail-stop state; new exposure is blocked and broker reconciliation remains available |
| NT-COMP-004 | Event-store replay startup | Replay does not authorize live dispatch; broker reconciliation barrier is mandatory for live runtime |
| NT-COMP-005 | Missing fill reconstructed from mass status | Inferred record remains distinct from raw broker execution fact and preserves evidence provenance |
| NT-COMP-006 | Strategy attempts direct order submission | Strategy worker cannot reach OMS/EMS or broker mutation; only intent gateway is reachable |
| NT-COMP-007 | Decimal values at half-way precision boundaries | Exact broker decimal parsing, instrument increment checks and declared rounding mode are deterministic |
| NT-COMP-008 | Netting/hedging reconciliation with partial fills and external orders | Position projections match broker reports without double counting or treating inferred data as confirmed |
| NT-COMP-009 | Cache loss and replay | Cache is rebuilt from durable Airbase facts and then reconciled to current broker state |
| NT-COMP-010 | Cross-run replay and clock restart | Logical ordering remains deterministic; wall-clock and monotonic clock are not conflated |
| NT-COMP-011 | Saturate risk/execution queue and producer backlog | Total resident plus pending work is bounded; overload produces explicit backpressure/denial and no silent loss |
| NT-COMP-012 | Stop/kill with pending producer tasks | Pending tasks are deterministically drained, cancelled or durably handed off; no unobserved exception or silent command loss |
| NT-COMP-013 | Queue handler fatal exception / process restart | New exposure remains blocked; broker reconciliation precedes readiness; broker account lifecycle is unchanged |
| NT-COMP-014 | Partial node/client/strategy startup failure | Opened sessions/resources are cleaned up; state/evidence are durable; remote account lifecycle is unchanged |
| NT-COMP-015 | Execution algorithm creates child orders | Every child order is linked to parent intent and covered by same or explicitly re-authorized aggregate risk reservation |
| NT-COMP-016 | Execution algorithm restart/subscription restoration | No duplicate subscriptions, duplicate dispatch, orphan child orders or authority bypass after restart |
| NT-COMP-017 | Readiness after mass-status timeout/error | Exposure-increasing permission remains blocked until Airbase reconciliation barrier passes |
| NT-COMP-018 | Typed publisher with Any subscriber and inverse mismatch | Contract registration fails or publish is explicitly rejected/telemetrized; no silent event loss |
| NT-COMP-019 | Python callback exception/reentrancy and shutdown | Callback failure cannot corrupt risk/OMS state; callback lifecycle and error evidence are deterministic |
| NT-COMP-020 | Event writer stall, disk-full and corruption | Durable high-watermark never advances on failed append; new exposure blocks on evidence-store failure; recovery is explicit |
| NT-COMP-021 | Snapshot plus event-tail replay | Snapshot hash and anchor are validated; replay is idempotent, ordered, side-effect-free and does not invoke broker adapter |
| NT-COMP-022 | Live restart after successful local replay | Broker accounts/orders/executions/positions/protection are independently reconciled before exposure permission; cache replay alone never grants readiness |
| NT-COMP-023 | CFD price/quantity/money Decimal conversion at tick, step, half-even and range boundaries | Exact decimal ingress, explicit field-specific rounding, post-rounding broker min/max/step validation and broker raw-value provenance; no binary float changes financial intent |
| NT-COMP-024 | Configured replay followed by live startup | Replay never starts broker execution clients or grants trading readiness; explicit broker reconciliation barrier is mandatory before exposure |
| NT-COMP-025 | Event-store corruption, sequence gap, invalid snapshot anchor and retention planning | Integrity verifier reports corruption/gaps; Airbase blocks exposure and preserves evidence; retention cannot reclaim the only valid restore point or protected financial/audit records |
| NT-COMP-026 | External publisher backlog under Redis outage/slow consumer | Outbound transport backlog is bounded by count and bytes; overload is explicit; durable outbox retains required events |
| NT-COMP-027 | Redis stream reader restart/crash between cursor advancement and downstream commit | Consumer resumes from durable cursor with idempotent replay; no silent event loss or unbounded duplicate effects |
| NT-COMP-028 | PyO3 callback across supported Python interpreters, worker threads, interpreter shutdown and bus disposal | Callback ownership, GIL attachment, thread affinity, exception propagation and teardown are deterministic; no stale thread-local bus or use-after-finalize |
| NT-COMP-029 | Metrics exporter unavailable or runner metrics reset during active operation | Observability loss is surfaced; trading authorization follows explicit risk policy and cannot be inferred from metrics reset/success; critical audit evidence remains durable |
| NT-COMP-030 | Clock object accessed from non-originating thread / wall-clock step | Thread-affinity violations are detected; wall-clock and monotonic time remain distinct; timers/replay do not create duplicate or reordered financial events |
| NT-COMP-031 | Pending producer tasks during queue saturation, stop, kill and restart | Every producer task is drained/cancelled/durably handed off; task errors are observed; total queue plus pending work is bounded; no loss or duplicate effects |
| NT-COMP-032 | Parent intent spawns multiple child orders under partial fill/cancel/deny/reject | Every child is bound to parent intent and a single aggregate risk budget; denied/rejected children release only their own unconsumed reservation; no temporary exposure overrun |
| NT-COMP-033 | Child order spawn after policy/grant expiry or parent authorization revocation | Dispatch is denied unless a fresh Risk Authority decision and reservation cover the child; inherited metadata cannot bypass current authorization |

These are Airbase test requirements, not claims that the corresponding upstream tests or Airbase tests have passed. NT-COMP-001 through NT-COMP-033 are all proposed and none is marked passed.

## 13. Revision history

| Version | Date | Change |
|---|---|---|
| 0.10.0-proposed | 2026-12-25 | Added parent/child execution-algorithm risk-budget and authorization-expiry conformance requirements; aligned with AIR-NT-RE-002 v0.11.0. |
