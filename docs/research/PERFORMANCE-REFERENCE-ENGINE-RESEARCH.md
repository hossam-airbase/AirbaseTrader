# Performance and Reliability — Reference-Engine Research Plan

**Document ID:** AIRBASE-RE-PERF-001  
**Version:** 1.0.0-proposed  
**Status:** Research plan; NautilusTrader RC11 source review completed, comparative benchmark execution pending  
**Owner:** Performance Engineering / Research  
**Last reviewed:** 2026-12-24

## 1. Objective

Continue component-level reverse engineering of NautilusTrader, QuantConnect LEAN, Freqtrade and Hummingbot for performance and reliability patterns that may be independently adapted to Airbase. No repository is a dependency candidate by default. NautilusTrader source-level findings are in [AIR-NT-RE-002](AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md). Prior source reviews are historical evidence only; selected source/test inspection does not prove current upstream behavior, full-suite success, comparative performance, security fitness or license clearance.

Before a new decision, revalidate exact upstream revision, source paths, tests, license files, dependency graph and security advisories.

## 2. Component evaluation matrix

| Concern | NautilusTrader | LEAN | Freqtrade | Hummingbot | Airbase assessment |
|---|---|---|---|---|---|
| Market-data path | Rust/Python data engine, event/time abstractions | Data subscriptions and feed pipeline | Exchange data/candle pipeline | Connector market data/order-book tracking | Ingress, normalization, ordering, gap detection, fan-out and tail latency |
| Event transport | Message bus, routing, clocks | Algorithm event loop/transaction manager | RPC callbacks and worker scheduling | Async PubSub/event/task patterns | Queue bounds, backpressure, fairness, replay and critical durability |
| Strategy runtime | Rust/Python strategy boundaries | C# algorithm runtime/scheduling | Python strategy/backtest lifecycle | Python asyncio controllers | Isolation, deterministic scheduling, resource limits and starvation |
| Risk/order lifecycle | Order state, execution engine/cache | Transaction/order/portfolio models | Trade/stop/protection lifecycle | Executor/connector order tracking | State fidelity, idempotency, unknown outcomes and reconciliation |
| Persistence/replay | Event/cache/portfolio persistence | Object/data stores and transaction history | Trade persistence/history | Recorder/event tracking | Crash consistency, replay determinism, recovery and storage cost |
| Runtime/concurrency | Rust async and Python interfaces | .NET task/runtime behavior | Python thread/async patterns | asyncio task/connector lifecycle | Tail latency, contention, cancellation, queue growth and leaks |
| Observability | Metrics/logging/event diagnostics | Logging/monitoring/result handlers | Logging/RPC diagnostics | Logging/recorder/connector status | Trace coverage, cardinality, alertability and overhead |
| Test evidence | Engine/data/execution tests | Engine/brokerage tests | Backtest/exchange/strategy tests | Connector/order-book/async tests | Tests actually executed, workload relevance and fault coverage |

## 3. Review protocol

For each bounded component:
1. Record repository, exact commit SHA, release/tag, review date and license files.
2. Inspect implementation and tests at the same pinned revision; record exact paths/symbols.
3. Identify state ownership, hot path, allocations/copies, locks, scheduling, queue policy and backpressure.
4. Map clocks and latency boundaries; identify whether upstream metrics include broker/network time.
5. Inspect overload, cancellation, reconnect, duplicate/out-of-order events, persistence failure and crash recovery.
6. Execute selected upstream tests and retain exact command, environment, exit status and raw output. Distinguish tests inspected from tests run.
7. Build reproducible Airbase-relevant workloads; do not compare published numbers across different hardware/workloads.
8. Review license/transitive obligations, advisories, dependency graph, trust boundaries and operating burden.
9. Classify ADOPT PATTERN, ADAPT, REJECT or DEFER and link an ADR. Code copying/linking requires separate legal approval.

## 4. Research work packages

| ID | Focus | Evidence |
|---|---|---|
| RE-PERF-01 | Market-data ingestion/fan-out | Event-rate/size benchmark, gap behavior, p99/p99.9, CPU/memory and backpressure |
| RE-PERF-02 | Event bus/scheduler | Queue policy, ordering/replay tests, contention, saturation and recovery |
| RE-PERF-03 | Strategy workers | Concurrent benchmark, deterministic scheduling, isolation and starvation tests |
| RE-PERF-04 | Risk/order lifecycle | State transitions, idempotency, reservation contention and internal dispatch latency |
| RE-PERF-05 | Persistence/Black Box | Write amplification, durability/latency trade-off, crash recovery and replay throughput |
| RE-PERF-06 | Broker connector/reconciliation | Rate limits, stream-gap recovery, endpoint distributions and semantic mapping |
| RE-PERF-07 | Runtime/memory | Allocation, GC/allocator, lock contention, CPU and long soak |
| RE-PERF-08 | Observability overhead | Trace/metric coverage, cardinality, instrumentation overhead and outage behavior |
| RE-PERF-09 | Fault injection | Disconnect, crash, storage stall, saturation, duplicate/out-of-order and recovery dossier |
| RE-PERF-10 | License/security/operations | Exact license/SBOM, advisories, deployment/upgrade burden and legal/security disposition |

## 5. Benchmark fairness and safety

Use equivalent datasets, workload manifests, hardware class, runtime constraints and measurement boundaries. Include serialization, persistence, TLS, network and instrumentation overhead. Publish raw histograms, p50/p95/p99/p99.9/max, sample count, CPU, memory, queue depth/age and error/drop rates. Ensure the load generator does not saturate first or cause coordinated omission. Test steady-state, burst, mixed and degraded workloads.

Do not benchmark against LIVE or use destructive broker operations. Use offline replay/synthetic workloads and explicitly authorized non-destructive DEMO validation only. External broker latency remains separate from internal processing. No optimization bypasses IAM, Risk Authority, reservation, EMS revalidation, audit or account-preservation requirements.

## 6. Adoption and completion

Default disposition is DEFER / pattern reference only. Independent implementation requires an Airbase owner/interface, reproducible workload evidence, tests, current security/license review, operational-cost assessment and approved ADR. New dependencies or copied/linked code require the production technology dossier and legal/security approval.

A component review is complete only with exact source provenance, inspected and executed test evidence, comparative benchmark, failure/recovery analysis, current license/security assessment, operational owner and approved ADR. This research plan does not authorize broker account lifecycle changes, DEMO mutations or LIVE activation.
