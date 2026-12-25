# Performance, Latency, Throughput and Reliability Specification

**Document ID:** AIRBASE-PERF-001  
**Version:** 1.1.0-proposed
**Status:** Proposed measurable engineering budgets; benchmark and approval evidence pending  
**Owner:** Platform Architecture / Performance Engineering / SRE  
**Last reviewed:** 2026-12-24

## 1. Purpose and non-negotiable constraints

Airbase targets professional users conducting intensive daily trading operations. Performance, latency predictability, throughput, availability, recovery and event reconstruction are architectural requirements, not post-release optimizations.

This specification defines measurement boundaries, provisional stage-level SLOs, benchmark workloads, broker-aware limits, overload behavior, recovery and acceptance evidence. All numeric targets are hypotheses, not measured results or production guarantees. They become accepted SLOs only after reproducible benchmarking, owner review and ADR approval.

Performance must never override these invariants:
- No bypass of IAM, deterministic Risk Authority, atomic exposure reservation or EMS authorization revalidation.
- No inference of fills from local acceptance or broker acknowledgement.
- No blind retry after an ambiguous broker submission.
- Stale, missing, out-of-order or contradictory critical data cannot authorize new exposure.
- No loss of durable audit evidence, position visibility or reconciliation for latency.
- DEMO and LIVE credentials, state, queues, caches and routes remain isolated.
- Airbase must never disable, delete, deactivate, close or alter the existence/configuration of Capital.com DEMO or LIVE accounts. Emergency suspension may restrict Airbase-originated exposure while preserving broker accounts and existing-position visibility/reconciliation.

Do not claim exchange-level HFT capability, guaranteed ultra-low latency, guaranteed fills or execution speed beyond verified broker and infrastructure capabilities.

## 2. Latency taxonomy and measurement boundaries

Durations use monotonic clocks. UTC wall-clock timestamps support event correlation, not primary duration calculations. Cross-host spans must record synchronization method and clock uncertainty; do not subtract unsynchronized timestamps and report false precision.

Every observation records trace/correlation IDs, component, operation, event/command ID, environment scope, start/end boundary, clock domain, queue wait, compute, persistence and network components, outcome, build SHA, configuration/schema/policy version and workload/benchmark ID. Account and order identifiers in telemetry must be redacted or pseudonymized.

| Stage | Start → end | Owner and exclusions |
|---|---|---|
| Market-data ingress | Adapter receives payload → validated canonical event accepted by Airbase | Adapter; excludes upstream source-to-adapter transit |
| Event dispatch | Canonical event accepted → consumer handler start/completion | Event kernel; report queue wait separately from handler execution |
| Feature/signal | Required input available → versioned signal output emitted | Feature pipeline; separate feature compute from strategy compute |
| Strategy compute | Strategy input snapshot available → proposal emitted | Strategy runtime; include scheduler delay and compute as separate spans |
| Risk authorization | Validated request received → durable deterministic decision and atomic reservation committed | Risk Authority; excludes broker/network I/O |
| Internal order processing | Durable authorized OMS command available → EMS adapter dispatch | OMS/EMS; excludes broker round-trip and fill |
| Broker communication | Adapter dispatch → broker response/acknowledgement | External dependency; measured by endpoint/request class; acknowledgement is not fill |
| Execution confirmation | Dispatch → evidence-backed accepted/rejected/partial/fill resolution | Broker adapter/reconciliation; broker capability dependent |
| Position reconciliation | Broker evidence received → validated internal position projection committed | Reconciliation service; normal stream and gap recovery measured separately |
| UI responsiveness | Local user input → visible local interaction feedback | Frontend; excludes asynchronous remote refresh |
| Availability | Eligible successful operations / eligible operations in defined window | Service owner; broker/feed/network dependencies reported separately |
| Reliability | Correct, durable, attributable processing under defined delivery semantics | Domain owner; includes loss, duplication, ordering, replay and recovery |

Capture named stage timestamps, not one ambiguous latency field: adapter receipt, ingress acceptance, consumer start/completion, signal emission, strategy start/proposal, risk receipt/commit, OMS durable commit, EMS dispatch, broker response, execution report receipt, position projection commit and UI input/feedback. Instrumentation overhead must be measured; do not remove required audit events to improve a benchmark.

## 3. Provisional service-level objectives

All targets are initial hypotheses for a declared baseline workload. Percentiles are stage-local and must not be summed to claim an end-to-end percentile.

| ID | Stage / SLI | Provisional target and exact boundary |
|---|---|---|
| PERF-SLO-001 | Market-data ingress | p99 ≤25 ms, adapter receipt to canonical ingress acceptance |
| PERF-SLO-002 | Event dispatch | p99 queue wait ≤10 ms and p99 lightweight routing handler ≤10 ms, measured separately |
| PERF-SLO-003 | Feature/signal pipeline | p99 ≤25 ms, required input available to versioned signal emission |
| PERF-SLO-004 | Strategy computation | p99 ≤50 ms for the baseline strategy class; heavy ML/optimization strategies require separate workload classes |
| PERF-SLO-005 | Risk authorization | p99 ≤20 ms, validated request to committed deterministic decision and atomic reservation |
| PERF-SLO-006 | Internal order processing | p99 ≤50 ms, durable authorized OMS command to EMS adapter dispatch |
| PERF-SLO-007 | Broker communication | No universal numeric target; report p50/p95/p99/max by endpoint and request class, plus errors, timeouts and rate limits |
| PERF-SLO-008 | Execution confirmation | Capability-specific objective only after broker semantics and stream/poll limits are verified |
| PERF-SLO-009 | Position reconciliation | Streaming path hypothesis p99 ≤1 s from broker event receipt to projection commit, only if verified stream capabilities support it; polling and gap recovery objectives remain broker-specific |
| PERF-SLO-010 | UI local responsiveness | p95 ≤200 ms, local input to visible local feedback; remote refresh is separate |
| PERF-SLO-011 | Control-plane availability | 99.9% monthly target for eligible Airbase authenticated control-plane operations; external dependencies excluded and separately reported |
| PERF-SLO-012 | Critical event durability | 100% of acknowledged critical events durably recoverable after crash/restart |
| PERF-SLO-013 | Critical event processing | At-least-once delivery with idempotent effect and zero unaccounted critical-event loss |
| PERF-SLO-014 | Throughput headroom | 3× measured expected peak rate for a declared burst duration without loss of critical events |
| PERF-SLO-015 | Event reconstruction | 100% of material order/risk/position transitions reconstructable from retained authoritative evidence |

Existing SRS targets NFR-LAT-001 (risk p99 ≤20 ms), NFR-LAT-002 (internal order p99 ≤50 ms), NFR-LAT-003 (market feature p99 ≤100 ms) and NFR-UX-001 (UI p95 ≤200 ms) remain in force. PERF-SLO-003 is a stricter proposed budget for the defined baseline feature/signal stage. Reconcile NFR-ARCH-009 so its risk budget is not weaker or ambiguous. Any target revision requires benchmark evidence and ADR; never weaken safety controls to meet latency.

### 3.1 SLO acceptance

Each SLO must define service owner, exact start/end event, eligible population, numerator/denominator, exclusions, aggregation window, percentile, sample count, workload class, clock source, hardware/runtime/network, alert threshold, error budget and degraded behavior. Report p50, p90, p95, p99, p99.9 when sample size supports it, maximum, histogram, count, errors and resource use. Averages alone are insufficient. Never derive p99 from a small sample or hide tail latency.

## 4. Workload profiles and benchmark methodology

A versioned workload manifest must include:
- instruments, asset classes, sessions and symbol distribution;
- event rate per instrument and aggregate, payload size, burstiness, duplicate/out-of-order rate;
- active strategies, strategy classes, concurrency and worker resource limits;
- feature graph depth, compute complexity, fan-in and cache warm/cold state;
- signal/proposal rate, concurrent order intents and order types;
- risk policy complexity, portfolio size, reservation contention and concurrent requests;
- account/environment count, OMS queue depth and broker request class;
- WebSocket subscribers, UI workspaces, chart panels and update-coalescing policy;
- persistence mix, event retention, replay horizon and analytical query load;
- fault profile including disconnects, rate limits, storage stalls, restarts and network jitter.

Benchmark at minimum: (1) baseline professional session at measured expected peak, (2) 3× peak/burst for a declared duration, (3) degraded session with one or more dependencies impaired, and (4) recovery/replay with backlog, reconnect, gap backfill and reconciliation. Recovery/replay benchmarks must not route orders.

Pin source commit, artifact, dependency lockfiles, runtime, OS/kernel, container limits, dataset and harness. Report warm and cold starts separately; repeat trials; retain raw histograms, traces and resource profiles. Include serialization, persistence, TLS/network and instrumentation overhead. Detect coordinated omission and load-generator saturation. Measure CPU, memory, allocations/GC, I/O, network, queue depth/age, consumer lag and dropped/coalesced events. Use equivalent workloads/hardware for comparisons. Broker-facing tests are explicitly authorized, non-destructive DEMO-only procedures within verified limits; never generate benchmark load against LIVE or mutate broker accounts.

## 5. Throughput, event handling and backpressure

Every queue has declared capacity, maximum age, admission policy, overflow behavior and owner. Critical order, risk, position and audit events are never silently dropped or coalesced. Market-data coalescing is allowed only for explicitly replaceable snapshots with sequence/gap detection and preserved evidence requirements.

Under overload:
- apply bounded admission, backpressure and per-account/instrument fairness;
- shed only explicitly optional work;
- prioritize risk, order lifecycle, position visibility/protection, reconciliation and audit over analytics, UI decoration and AI;
- isolate strategy workers with CPU, memory, process, file and event-rate limits;
- prevent worker starvation of Risk Authority, OMS/EMS, reconciliation and position management;
- bound fan-out, retries, concurrency and dead-letter storage;
- define ordering/partition keys so atomic invariants are not split;
- expose queue depth, oldest-message age, enqueue/dequeue rates, retry/DLQ counts, partition skew and consumer lag;
- define graceful shutdown/drain and idempotent replay after forced termination.

## 6. Availability, reliability and controlled degradation

Publish separate SLIs for Airbase control plane, market-data ingestion by source, event transport/durable store, Risk Authority/reservation store, OMS/EMS/broker adapter, broker API/stream, reconciliation and UI/API/stream gateway. Report service availability separately from safe trading availability. A service may be operational while refusing new exposure because state is uncertain; that is a correct fail-closed outcome, not a successful trade path.

| Failure | Required behavior | Recovery proof |
|---|---|---|
| Stale/gapped/out-of-order feed | Mark scope stale; block dependent new exposure; retain clearly labelled last-known state | Sequence continuity, backfill and fresh snapshot |
| Queue saturation | Backpressure and controlled admission; protect critical events; shed only optional work | Bounded queue/age and no critical loss after replay |
| Strategy worker overload/crash | Quarantine/restart worker; stop its proposals; central risk/position management continues | Isolation and restart tests |
| Risk service/store unavailable or too slow | Deny new exposure; preserve position visibility and safe management | Reservation consistency and fail-closed tests |
| OMS/EMS overload | Explicit defer/reject state; reject expired authorization; no stale dispatch | Idempotency, expiry and saturation tests |
| Broker slow/rate-limited/disconnected | Respect verified quotas; bounded retry/backoff; unknown outcomes reconciled before retry | DEMO-only fault test and broker evidence |
| Broker stream gap | Mark reconciliation incomplete; backfill within verified limits; block affected new exposure | Broker/internal convergence evidence |
| Projection lag | Show age/staleness; preserve broker evidence and last known state | Projection catch-up and invariant checks |
| Database/event store degraded | Stop acknowledging critical writes if durability cannot be guaranteed; fail closed for exposure | Crash/restore/replay tests |
| Analytics/AI/help/chart outage | Degrade optional capabilities; core risk/order/position/reconciliation remain available | Dependency isolation tests |
| UI stream disconnected | Show stale connection/time; reconnect by cursor/replay; no optimistic state | Reconnect/sequence-resume tests |
| Telemetry backend outage | Bounded telemetry buffer; independent mandatory audit ledger | Buffer overflow and audit-independence tests |

RPO/RTO and broker convergence objectives are set only after business-impact analysis, infrastructure selection and broker-limit verification. Reconnect recovery must authenticate and validate account/environment identity, detect gaps, retrieve broker-known orders/deals/positions within verified capabilities, deduplicate and order evidence, append corrections rather than rewrite history, reconcile projections, validate invariants and only then reopen new exposure for the affected scope. Broker accounts must remain intact.

## 7. Broker-aware performance envelope

Airbase can optimize serialization, connection reuse, scheduling, concurrency, rate-limit handling, event processing and reconciliation. It cannot guarantee broker processing time, market liquidity, slippage, order acceptance, fill price, execution speed or stream delivery.

For each broker endpoint/stream, maintain a capability record: operation semantics, verified quotas/burst/concurrency, session behavior, timeout/retry/idempotency, acknowledgement/deal-reference semantics, subscription limits, sequencing/heartbeat/gap recovery, regional/network assumptions, latency distribution, error taxonomy and verification date/source. All unverified facts carry **VERIFY_AGAINST_BROKER_SPEC**. Do not extrapolate DEMO latency to LIVE or market execution quality. If a broker does not expose timing/sequence data, mark it unavailable or estimate with explicit uncertainty; do not fabricate precision.

## 8. Observability

Use OpenTelemetry-compatible traces/metrics/logs where appropriate. Measure stage duration histograms; queue depth/age/consumer lag; market freshness and sequence gaps; strategy duration/resource use/quarantine; risk duration/reservation contention/denials; OMS dispatch delay/command age/unknown submissions; broker endpoint latency/rate limits/errors/stream health; position projection lag/mismatches/convergence; UI feedback/render/stream staleness; service availability, safe trading availability and error-budget burn.

Avoid unbounded metric cardinality from account/order/instrument/strategy identifiers. Use controlled trace/log correlation with redaction and retention. Sampling must not erase mandatory audit evidence. Never log secrets, full account identifiers or unnecessary sensitive strategy parameters.

## 9. Architecture and technology implications

Profile before optimizing. Use flame graphs, allocation/GC profiles, lock/contention analysis, queue telemetry and distributed traces. Keep broker I/O outside database transactions. Avoid blocking work on event loops and latency-sensitive threads. Isolate CPU-heavy strategy/ML work. Add Rust/C++ hot paths, Kafka, Redis, ClickHouse, specialized hardware or new service boundaries only when measured bottlenecks justify them and an ADR approves security, maintainability, licensing and operating-cost trade-offs. Caches must define staleness, invalidation, consistency, failover and source of truth. Simpler topology is preferred until evidence justifies complexity.

## 10. Verification catalogue

| Test ID | Scenario | Required assertion |
|---|---|---|
| PERF-T-001 | Baseline market-data load | Ingress distributions meet approved budget; no unexplained loss |
| PERF-T-002 | 3× peak burst | Critical events preserved; queues bounded; backpressure and recovery work |
| PERF-T-003 | Signal/strategy contention | Stage latency and resource isolation measured under mixed load |
| PERF-T-004 | Concurrent risk reservations | Atomic exposure limits hold; no duplicate reservation |
| PERF-T-005 | OMS/EMS saturation | Expired authorization rejected; no stale/unauthorized dispatch |
| PERF-T-006 | Broker delay/rate-limit | External timing separated; bounded retry; unknown outcome reconciled |
| PERF-T-007 | Stream gap/reconnect | Projection converges from evidence; affected new exposure blocked until complete |
| PERF-T-008 | UI load/stream interruption | Local feedback measured; stale stream visible; replay resumes without optimistic state |
| PERF-T-009 | Crash during critical event | No acknowledged critical event lost; replay idempotent and reconstructable |
| PERF-T-010 | Worker CPU/memory exhaustion | Worker quarantined; central risk/OMS/position services remain responsive |
| PERF-T-011 | Telemetry outage | Audit durability retained; telemetry degradation bounded |
| PERF-T-012 | Long-duration soak | Memory, queue, connection, task and latency drift within approved envelope |
| PERF-T-013 | Replay/reconstruction | Material lifecycle transitions and causal links reconstructed from evidence |
| PERF-T-014 | Dependency outage | Degradation matrix followed; no fail-open path |
| PERF-T-015 | Emergency/rollback | Capital.com DEMO/LIVE account existence/config untouched; Airbase exposure controls independent |

Every benchmark report includes owner/reviewer, commit/artifact/SBOM, workload and dataset digest, hardware/runtime/network/clock method, warm-up/duration/repetitions/sample count, percentile histogram, errors/timeouts/drops, CPU/memory/I/O/queue metrics, fault profile, raw artifacts, reproducibility instructions, limitations and ADR.

## 11. Requirement catalogue

- **PERF-001** Critical pipeline stages SHALL publish precise latency boundaries and owners; internal and external durations SHALL never be conflated.
- **PERF-002** Durations SHALL use monotonic clocks; cross-host uncertainty and synchronization quality SHALL be recorded.
- **PERF-003** Ingress, event dispatch, signal, strategy, risk, OMS/EMS, broker, execution confirmation, reconciliation and UI latency SHALL be measured separately.
- **PERF-004** Every SLO SHALL define population, numerator/denominator, exclusions, window, percentile, workload and alert policy.
- **PERF-005** Targets SHALL remain hypotheses until reproducible benchmarks and owner approval exist.
- **PERF-006** Benchmarks SHALL report percentile distributions, max, sample count, errors and resource/queue metrics; averages alone are insufficient.
- **PERF-007** Workload manifests SHALL include event rates/bursts, strategy concurrency, risk/order rates, subscribers, storage and failure profile.
- **PERF-008** The system SHALL demonstrate 3× measured expected peak throughput for a declared burst without critical-event loss, or document an approved capacity exception.
- **PERF-009** Queues, retries, fan-out and worker resources SHALL be bounded with explicit backpressure and overload behavior.
- **PERF-010** Critical risk/order/position/audit events SHALL not be silently dropped or coalesced.
- **PERF-011** Strategy/AI/analytics work SHALL not starve Risk Authority, OMS/EMS, reconciliation or position management.
- **PERF-012** Risk authorization SHALL preserve deterministic policy, atomic reservation and EMS revalidation under load.
- **PERF-013** Internal order metrics SHALL end at adapter dispatch; broker round-trip and execution confirmation SHALL be separate.
- **PERF-014** Broker objectives SHALL derive from verified capabilities; unverified facts carry VERIFY_AGAINST_BROKER_SPEC.
- **PERF-015** Reconciliation SHALL expose projection age, mismatch and convergence; unresolved scopes block new exposure.
- **PERF-016** Availability reporting SHALL separate Airbase availability, safe trading availability and external dependencies.
- **PERF-017** Acknowledged critical events SHALL be durably recoverable and replayable with idempotent effects.
- **PERF-018** Recovery SHALL reconstruct state from authoritative broker/internal evidence before reopening affected exposure.
- **PERF-019** UI feedback and remote data freshness SHALL be measured separately; stale streams must be visible.
- **PERF-020** Degradation SHALL be fail-safe and never bypass account, IAM, risk or audit invariants.
- **PERF-021** Performance changes SHALL include before/after benchmarks, profiler findings, regression thresholds and rollback plan.
- **PERF-022** No specification or marketing claim SHALL imply HFT or guaranteed ultra-low-latency execution without measured infrastructure and verified broker support.
- **PERF-023** No optimization, benchmark, failover, migration or rollback SHALL disable, delete, deactivate, close or alter the existence/configuration of Capital.com DEMO or LIVE accounts.

## 12. Open decisions

Baseline/peak workload and strategy classes; benchmark hardware/runtime/network and clock tolerance; SLO windows/error budgets/alerts; broker timing and recovery objectives after official verification; streaming/polling reconciliation mix; need for specialized infrastructure; production capacity/redundancy topology; RPO/RTO after business-impact analysis.

## 13. Related documents

- [Architecture implementation baseline](../architecture/ARCHITECTURE-IMPLEMENTATION-BASELINE.md)
- [Production software engineering standards](../engineering/PRODUCTION-SOFTWARE-ENGINEERING-STANDARDS.md)
- [Trading execution](../trading/EXECUTION.md)
- [Market data architecture](../data/DATA-ARCHITECTURE.md)
- [Backend observability and recovery](../backend/OBSERVABILITY-LOGGING-AND-RECOVERY-SPECIFICATION.md)
- [Black Box trade recorder](../audit/BLACK-BOX-TRADE-RECORDER-SPEC.md)
- [Broker integration](../broker/README.md)
- [Reference-engine research](../research/PRODUCTION-ENGINEERING-REFERENCE-RESEARCH.md)
- [Seven-domain traceability](../governance/SEVEN-DOMAIN-TRACEABILITY.md)


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds explicit review metadata; SLO targets remain provisional pending reproducible benchmarks. |
