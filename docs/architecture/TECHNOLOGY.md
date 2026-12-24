# Technology Evaluation

**Document ID:** AIRBASE-ARCH-TECH-001  
**Version:** 1.0.0-proposed  
**Status:** Candidate stack; no final technology lock  
**Owner:** System Architecture / Engineering  
**Last reviewed:** 2026-12-24

**Status:** Candidate stack, not locked.

## Selection criteria
Measure tail latency, throughput, recovery, security, ecosystem maturity, license, maintainability, developer productivity and operating cost. Avoid distributed infrastructure without workload justification.

| Workload | Candidate | Rationale | Required evaluation |
|---|---|---|---|
| Web workstation | TypeScript + React | Mature interactive UI ecosystem | Rendering, bundle size, accessibility |
| Core API | Go or Rust; Python modular prototype acceptable | Typed concurrency and operational tooling | Risk/OMS p99, fault behavior, productivity |
| Quant research | Python | Numerical and ML ecosystem | Determinism, lineage and reproducibility |
| Strategy SDK | Python in sandbox initially | Quant authoring ergonomics | CPU/memory/network isolation |
| Transactional store | PostgreSQL | Transactions and constraints | Contention, HA, backup/restore |
| Cache | Redis or bounded in-process cache | Hot state and fanout | Staleness and invalidation |
| Messaging | DB outbox initially; evaluate NATS/Kafka-compatible | Durable decoupling | Replay, ordering, throughput, operations |
| Analytics | ClickHouse or PostgreSQL replica | Event/time-series queries | Query and retention profile |
| Contracts | OpenAPI; Protobuf where useful | Typed API evolution | Compatibility and generation |
| Observability | OpenTelemetry-compatible | Vendor-neutral telemetry | Cardinality and retention |

## Reverse-engineering research targets
- NautilusTrader: https://github.com/nautechsystems/nautilus_trader — inspect event model, clock, order state, portfolio, backtest/live parity and adapter boundaries.
- QuantConnect LEAN: https://github.com/QuantConnect/Lean — inspect algorithm runtime, transaction handling, brokerage models and data normalization.
- Freqtrade: https://github.com/freqtrade/freqtrade — inspect strategy lifecycle, protections, backtest and dry-run.
- Hummingbot: https://github.com/hummingbot/hummingbot — inspect connector/executor separation, order tracking and async recovery.

These are research references, not dependencies or certifications. Before reuse, review license, security advisories, dependency tree, test quality, maintenance and commit history. Prefer patterns over wholesale copying.

## Benchmark plan
Replay representative market data at expected peak and 3× burst; measure ingest-to-feature p50/p95/p99 and loss; run concurrent risk reservations at portfolio limit; inject delayed broker responses and duplicate fills; measure OMS contention and restart recovery; benchmark strategy sandbox limits; profile multi-panel chart rendering. Store dataset, environment, commit, config and raw results.

No HFT, exchange co-location or guaranteed execution performance is claimed.


## Rust-native engine and Python interface direction
Preferred engine spike: Rust workspace for typed models, event sequencing, clock, cache, order state machine and deterministic simulation. Python remains the primary quant research and strategy-authoring interface, exposed through a versioned binding layer (PyO3/maturin are candidates). Pure Rust strategies are an advanced option. The application control plane language remains open until comparative benchmark and delivery-cost review.

Measure Rust/Python boundary overhead for event batches, serialization and strategy callbacks; verify memory ownership, panic/exception containment, cancellation and leak behavior. Avoid per-tick FFI crossings if profiling shows they dominate. Keep Python strategy workers isolated when code is untrusted or resource control is required.

This is a proposed direction recorded in ADR-010, not a locked technology decision.

## Production technology qualification gate

The technology matrix above is a candidate shortlist, not an approved bill of materials. All selection and introduction decisions must comply with [Production Software Engineering Standards](../engineering/PRODUCTION-SOFTWARE-ENGINEERING-STANDARDS.md): document workload, compare alternatives (including retaining the current design), prototype and benchmark on representative workloads, assess security/license/dependencies and operational burden, and record an approved ADR with migration and exit strategy. The [Production Engineering Reference Research](../research/PRODUCTION-ENGINEERING-REFERENCE-RESEARCH.md) governs component-level evaluation of NautilusTrader, LEAN, Freqtrade and Hummingbot. No candidate is adopted merely because it is popular or used by a reference project.


## NautilusTrader v2 source-review impact

A pinned source-level review is recorded in [AIR-NT-RE-002](../research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md): `v2.0.0rc9`, commit `da6b57aefdd62b44f675e434ffcfefca7f4025dd`. Normative Airbase compatibility requirements are in [AIR-NT-COMPAT-001](../engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md).

The review supports the architectural plausibility of a Rust-native kernel with Python bindings for selected quant/strategy surfaces. It does **not** prove that Airbase's proposed architecture is implementation-compatible, that all desired Python APIs are available, or that the release candidate is production-qualified. NautilusTrader v2.0.0rc9 is a release candidate; re-review final stable 2.0.x before locking technology.

Required qualification before selecting Rust/PyO3/maturin:
- Benchmark single-owner event processing, queue handoff, cache access, serialization and FFI batch sizes using representative Airbase workloads.
- Prove Python/Rust ownership, callback re-entry, exception/panic containment, cancellation, shutdown and ABI compatibility.
- Verify the actual concurrency model; do not share `Rc<RefCell<...>>`-style objects across threads.
- Keep untrusted strategy workers process-isolated and deny broker credentials/mutation ports.
- Evaluate event-store durability separately from MessageBus and cache semantics.
- Preserve Risk Authority's cross-worker atomic reservations and OMS/EMS separation as Airbase-specific requirements.
- Complete dependency SBOM, transitive license and security review before any runtime dependency adoption.

**Current decision:** ADAPT the relevant architecture patterns; do not adopt NautilusTrader as a dependency or copy source code under this decision. Technology status remains candidate/proposed pending approved benchmark ADR and legal/security review.
