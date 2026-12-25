# Clock, Event Sourcing and Deterministic Replay

**Document ID:** AIR-ENG-REPLAY-001  
**Version:** 1.1.0-detailed-design  
**Status:** Proposed normative semantics.

## Time model
Represent event timestamps with integer nanoseconds since Unix epoch plus explicit clock domain and source. Distinguish event time (source occurrence), receive time (Airbase receipt), process time (handler execution), persist time (durable commit) and monotonic time (elapsed-duration measurement).

Never compare monotonic values across process restarts or hosts. UTC wall-clock is for audit correlation; it is not the ordering authority when timestamps tie or clocks skew.

## Deterministic ordering
Each engine event receives a sequence within its engine/run partition. Ordering key is (logical_time, source_priority, partition_sequence, ingest_sequence), where source priority is explicitly configured and versioned. The tie-break rules must be stable across runs. Broker sequence IDs, where available, are preserved but not assumed globally comparable.

## Clock interface
Clock port: now_event_time(), now_monotonic(), schedule_at(), schedule_after(), cancel_timer(). Implementations:
- LiveClock: wall/monotonic clock with drift and source timestamp capture.
- ReplayClock: advances only as replay inputs advance.
- SimulationClock: virtual time controlled by deterministic scheduler.
No strategy reads system time directly; strategy timers use injected clock.

## State-affecting event log
Persist normalized events that change engine cache or financial projections: instrument definitions, account snapshots, order commands/outcomes, executions, position changes, policy/config references and component state. Store event schema, producer version, sequence, timestamps, environment, correlation/causation and payload digest. Large raw market data belongs in a versioned catalog; replay references immutable dataset partitions and offsets rather than duplicating all ticks in the state log.

## Replay modes
- **Cache restore:** apply state events to rebuild cache; do not run strategy handlers, venue connections or broker commands.
- **Strategy replay:** feed immutable market/time inputs to strategy handlers under ReplayClock; route generated intents only to simulated sink.
- **Full simulation:** strategy, risk, OMS/EMS and simulated venue execute with virtual time and deterministic fills.
- **Incident reconstruction:** combine state log, broker evidence, market dataset refs and software/config digests to reconstruct what was known at decision time.

Each mode is explicit and visually labeled. Replay never connects to live broker execution.

## Determinism boundary
Given identical ordered inputs, clock behavior, random seeds, strategy artifacts, configuration, instrument metadata, fill/fee/latency models and engine build, simulation should produce identical state-transition and output digests. External live feeds, network arrival order, OS scheduling, floating-point differences, nondeterministic parallel reductions and vendor corrections can break determinism; normalize, record and document them.

Use fixed-point/decimal arithmetic for financial values. Quantitative math may use floating point where justified, but record algorithm version, numeric method and tolerances; do not use unstable parallel reductions for authoritative decisions.

## Corrections and replay
Never rewrite historical events. Vendor data correction creates a new dataset revision with supersedes reference. Broker correction creates a compensating event and reconciliation record. Re-run research against a pinned corrected dataset; preserve previous results and lineage.

## Required evidence
Run ID, engine commit, Rust/Python versions, strategy artifact digest, config digest, instrument metadata revision, dataset partition/manifest digest, clock mode, ordering policy, random seeds, fill/fee/latency model versions and output digest.

## Acceptance tests
Same seed/input replay produces same digest; altered event order produces expected divergence; timer firing deterministic; restart cache restore equals uninterrupted state; duplicate/out-of-order event handling idempotent; replay cannot invoke broker credentials or network execution; event corrections preserve original lineage.

## NautilusTrader RC11 replay compatibility and LIVE startup barrier

NautilusTrader v2.0.0rc11 `NautilusKernel::start` restores parent cache and event-store state, but configured event-store replay deliberately skips engine/client/trader startup and live reconciliation. Airbase MUST treat this as state reconstruction only, never as broker-connected readiness or permission to release new exposure.

Airbase startup readiness is a separate ordered barrier:
1. Verify immutable event-ledger integrity and replay through the durable high watermark.
2. Rebuild projections and validate aggregate/version invariants.
3. Load immutable configuration and instrument metadata snapshots.
4. Establish the selected broker environment/session and read account mode/preferences without mutating them.
5. Reconcile open orders, executions and positions against broker facts; unresolved outcomes remain UNKNOWN.
6. Rebuild risk reservations/exposure and prove Risk Authority healthy.
7. Permit strategy activation only after operator-authorized environment readiness; LIVE activation remains a separate explicit operator decision.

Replay MUST NOT send broker commands, mutate account preferences, create synthetic broker facts or bypass Risk Authority. RC11 `ReplayAnchor` and deferred netting-flip behavior motivate replay permutation tests around snapshots, fills and zero-crossings; they are reference semantics, not an Airbase implementation dependency.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds RC11 state-only replay distinction and explicit broker reconciliation/Risk Authority startup barrier. |
