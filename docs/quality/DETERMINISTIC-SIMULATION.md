# Deterministic Simulation and Concurrency Verification

**Document ID:** AIR-QA-DST-001  
**Version:** 1.2.0-detailed-design
**Status:** Proposed quality capability.  
**Owner:** Quality Engineering / Engine Runtime  
**Last reviewed:** 2026-12-24  
**Owner:** Quality Engineering / Engine Runtime  
**Last reviewed:** 2026-12-24

## Objectives
Prove engine behavior under adverse schedules, network failures, retries, timer races and broker ambiguity. A deterministic test is reproducible from pinned code, seed, inputs, clock, scheduler policy and environment manifest.

## Simulation layers
- Unit/property: value types, state transitions, sizing, throttling, backoff and parsers.
- Component simulation: virtual clock, deterministic scheduler, fake adapters and in-memory persistence.
- Network simulation: disconnect, latency, packet loss, duplicate/reordered messages, partitions and reconnect.
- Distributed-system simulation: deterministic async scheduling across services where toolchain/runtime supports it.
- Soak: repeated lifecycle, reconnect, reconciliation and resource leak checks.
- Performance: microbenchmarks plus end-to-end workload tests.

Candidate Rust tools include proptest for property testing, Criterion for benchmarks, Miri for unsafe-code checks, and Tokio-compatible network/runtime simulation tools such as turmoil or an alternative evaluated at implementation time. A distributed scheduler simulator such as madsim is a research candidate, not a mandatory dependency. Verify current maintenance, license, compatibility and coverage before adoption.

## Seed corpus
Persist every failing seed with minimized input, engine commit, dependency/toolchain lock, scheduler config, event trace and expected/actual digest. Regression corpus runs on every relevant PR. Random tests use recorded seeds; CI can add new seeds while retaining prior failures.

## Financial scenarios\n\nThe canonical OMS/EMS transition and acceptance suite is [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md); canonical position state and account-mode tests are in [AIR-TRD-POSITION-STATE-001](../trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md). Each failing schedule is persisted with canonical event types and aggregate versions; replay must not issue external broker side effects. Position tests MUST cover NETTING/HEDGING/UNKNOWN, cross-zero, partial/full close, correction, stale snapshots, protection and reconciliation. Capital.com partial-close requests must be rejected without full-close fallback. Position state tests MUST use AIR-TRD-POSITION-STATE-001 and cover NETTING/HEDGING/UNKNOWN, cross-zero, partial/full close, correction, stale snapshots, protection and reconciliation. Capital.com partial-close requests must be rejected without a full-close fallback.
- Broker receives order but client times out.
- Ack arrives after reconnect; fill precedes ack.
- Partial fill followed by cancel race.
- Duplicate fill and out-of-order transaction event.
- Position exists at broker but not local DB after crash.
- Local order exists but broker rejects.
- Stop amendment rejected due to distance/freeze.
- Market gaps through stop; spread widens.
- Account equity/margin snapshot becomes stale.
- Risk reservation expiry races with broker acceptance.
- Simultaneous strategy intents contend for final risk capacity.
- Clock skew, daylight-saving transition and stale market feed.
- Crash between DB commit and outbox publication.
- Crash after broker submission before recording response.

## Determinism and limits
Do not claim fully deterministic production network execution. Live external venue behavior is not controllable. Deterministic simulation tests Airbase's model of those behaviors. Use fixed-point arithmetic for authoritative money/quantity; define tolerance for analytical floating-point outputs.

## CI tiers
PR: unit, property, contract, lint, schema, selected seeded scenarios. Nightly: expanded seeds, fault matrix, leak tests, Miri on supported unsafe crates, longer concurrency soak. Release candidate: pinned full suite, benchmark comparison, security scans and restore/replay drills. Long-duration certification soak is separate and pinned to exact release candidate.

## Acceptance
A failure is reproducible from artifact alone; replay reproduces divergence; no lost acknowledged event; no duplicate exposure under retries; no race over-reserves risk; no silent position loss after restart; bounded resource growth under soak.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.2.0-detailed-design | 2026-12-24 | Adds canonical netting/hedging/position state scenarios and no partial-close fallback for Capital.com. |
