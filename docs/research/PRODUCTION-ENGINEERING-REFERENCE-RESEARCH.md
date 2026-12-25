# Production Engineering Standards — Reference-Engine Research Addendum

**Document ID:** AIRBASE-RE-ENG-001  
**Version:** 1.0.0-proposed  
**Status:** Research protocol and evidence map; NautilusTrader RC11 source review recorded; not an adoption approval  
**Owner:** Production Engineering / Research  
**Last reviewed:** 2026-12-24  
**Related standard:** [Production Software Engineering Standards](../engineering/PRODUCTION-SOFTWARE-ENGINEERING-STANDARDS.md)

## 1. Research objective

NautilusTrader v2.0.0rc11 source findings are recorded in [AIR-NT-RE-002](AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md). Continue component-level reverse engineering of QuantConnect LEAN, Freqtrade and Hummingbot to test whether their engineering patterns can inform Airbase implementation. The goal is not to select a fashionable stack or import a complete platform. Every candidate must be assessed against Airbase's bounded contexts, CFD semantics, account-safety invariants, execution authority, reliability needs and operating model.

Existing repository reviews remain the historical evidence baseline:
- [Reference-engine evaluation](REFERENCE-ENGINE-EVALUATION.md)
- [Reference-engine source review 2026-12-24](REFERENCE-ENGINE-SOURCE-REVIEW-2026-12-24.md)
- [Broker adapter component review](BROKER-ADAPTER-REFERENCE-COMPONENT-REVIEW.md)
- [Notification component review](NOTIFICATION-REFERENCE-ENGINE-COMPONENT-REVIEW.md)
- [Quantitative component mapping](QUANT-REFERENCE-COMPONENT-MAPPING.md)

These records include prior pinned revisions and selected source/test inspection. They do not establish that upstream test suites were executed, that current releases remain equivalent, or that any code/dependency is approved for Airbase.

## 2. Component evaluation matrix

| Engineering concern | NautilusTrader | LEAN | Freqtrade | Hummingbot | Airbase evaluation question |
|---|---|---|---|---|---|
| Modularity / domain separation | Rust/Python engine, data, execution and adapter boundaries | Algorithm, transaction, brokerage and data abstractions | Strategy, exchange, RPC and persistence boundaries | Connector, strategy/controller and executor boundaries | Can the responsibility be mapped to one Airbase owner without importing incompatible domain assumptions? |
| Strong typing / contracts | Rust domain types and Python interfaces | C# typed models and brokerage interfaces | Python models/configuration and exchange interfaces | Python models, connector and event interfaces | Are invalid states unrepresentable or reliably rejected at the boundary? |
| Eventing / state lifecycle | Message/event routing, clocks and order lifecycle | Algorithm events, transactions and order/portfolio models | Trade lifecycle, callbacks and RPC events | Pub/sub, connector events and order tracking | Are ordering, replay, idempotency and unknown outcomes explicit and durable? |
| Performance / concurrency | Rust hot paths and async/event infrastructure | .NET runtime and event-driven algorithm loop | Python worker/async patterns | Python asyncio and connector task model | Does the pattern meet Airbase's measured workload without unacceptable complexity? |
| Testing / determinism | Backtest/live parity, clock and event tests | Brokerage/fill model and algorithm tests | Strategy/backtest/protection tests | Connector/order-book/async tests | Are failure paths and real broker semantics tested, not merely happy paths? |
| Security / supply chain | Rust unsafe/FFI, Python packages, adapters and credentials | .NET dependencies, plugins and brokerage credentials | Python dependencies, RPC and exchange secrets | Python dependencies, connector credentials and network access | What are the trust boundaries, known advisories, dependency risks and privilege assumptions? |
| License / reuse | Verify exact repository/component and dependency licenses; LGPL/GPL implications require legal review | Verify exact Apache-2.0 notices and transitive dependency obligations | GPL-3.0 obligations require explicit legal review before reuse/linking | Verify exact Apache-2.0 notices and transitive dependency obligations | Is independent reimplementation safer than copying or linking? |
| Operational complexity | Rust/Python packaging, runtime, persistence and adapter operations | .NET runtime, data/brokerage configuration and deployment | Python process, exchange connectivity and operational controls | Async connector fleet, exchange rate limits and recovery | What is the on-call burden, observability coverage, upgrade and recovery cost? |

## 3. Required source-review record

For each component, maintain a record containing:
- upstream repository, exact commit SHA, release/tag and review date;
- exact implementation files and associated tests inspected;
- behavior and state ownership, inputs/outputs, concurrency and failure semantics;
- license file, per-file notices where relevant, transitive dependency inventory and SPDX/SBOM;
- security policy, advisories, vulnerability status and supported runtime versions;
- commands executed, environment, exit status and retained test output;
- workload definition, hardware/runtime/configuration and raw benchmark results;
- Airbase owner, proposed interface/contract and domain fit;
- CFD/broker semantic mismatches, rejected assumptions and operational burden;
- disposition (**ADOPT PATTERN**, **ADAPT**, **REJECT** or **DEFER**) and linked ADR.

A source file viewed is not a test run. A test file inspected is not a passing test. A repository badge or upstream claim is not a security assessment. A benchmark without reproducible workload and environment is not decision evidence.

## 4. Airbase-specific rejection criteria

Reject or isolate a pattern if it:
- allows strategy, AI or UI code to bypass Risk Authority, reservation or EMS;
- conflates local acknowledgement with broker execution truth;
- retries ambiguous order submissions without reconciliation;
- assumes spot/crypto/exchange semantics that do not map to Capital.com CFD products;
- permits cross-account or DEMO/LIVE state contamination;
- depends on unbounded queues, uncontrolled retries or hidden shared mutable state;
- makes audit evidence mutable or loses causal provenance;
- introduces an unacceptable license obligation, vulnerable dependency or opaque supply chain;
- cannot be operated, monitored, restored or upgraded by the available team;
- requires broker account lifecycle operations or conflicts with the account-preservation invariant.

## 5. Adoption workflow

1. Select one bounded component and define the Airbase problem and workload.
2. Pin exact upstream commit and release; capture source and test paths.
3. Inspect implementation, tests, issue/advisory history, license and dependency graph.
4. Write a short design comparison against the current Airbase contract and at least one simpler alternative.
5. Implement an isolated spike or independently authored pattern behind an interface; do not connect it to broker credentials or LIVE paths.
6. Run correctness, property, contract, fault-injection, security and benchmark tests appropriate to the component.
7. Produce an ADR with disposition, evidence, risks, legal/security approvals, maintenance owner and rollback/exit plan.
8. Add regression tests and update traceability before any production integration.
9. Reassess on upstream upgrade or material security/license change.

No code reuse, dependency adoption or LIVE connectivity is approved by this research plan. Legal/security review is mandatory before any copying, linking or distribution where license obligations may apply.

## 6. Prior evidence limitations to carry forward

Prior source reviews in this repository record selected pinned commits and paths for the four engines, including useful event routing, brokerage/transaction models, strategy lifecycle, connector and asynchronous patterns. They also explicitly record limitations such as source inspection without full upstream test execution, no complete SBOM/CVE scan, no penetration test, no reproducible comparative benchmark and no legal opinion. Those limitations remain open until new evidence is attached to a specific candidate and exact revision.

The review team must not silently promote an old source snapshot into a current security, license or compatibility claim. Revalidate the upstream default branch/release, exact commit, license and advisories before a new adoption decision.

## 7. Initial research work packages

| ID | Focus | Expected artifact |
|---|---|---|
| RE-ENG-01 | Typed domain models and state machines | Component map, invalid-state tests, Airbase type contract and ADR |
| RE-ENG-02 | Event bus, sequencing, replay and clocks | Ordering/replay analysis, fault tests and measured event workload |
| RE-ENG-03 | Order lifecycle, broker adapter and reconciliation | State-transition matrix, ambiguity tests and broker-neutral adapter mapping |
| RE-ENG-04 | Strategy runtime and sandbox boundary | Worker isolation threat model, resource tests and SDK contract |
| RE-ENG-05 | Persistence, event recorder and recovery | Durability/replay comparison, crash recovery tests and storage cost profile |
| RE-ENG-06 | Configuration, secrets and plugin boundaries | License/security analysis, secret handling tests and privilege map |
| RE-ENG-07 | Backtest/simulation fidelity and determinism | Golden datasets, reproducibility tests and fidelity gap report |
| RE-ENG-08 | Build, packaging, observability and operations | SBOM/provenance, deployment topology, runbooks and upgrade-cost analysis |
| RE-ENG-09 | Comparative performance | Reproducible benchmark dossier with p50/p95/p99/max, throughput, CPU, memory and queue lag |
| RE-ENG-10 | Legal and dependency disposition | Exact license inventory, notices/obligations, legal review and adoption constraints |

## 8. Completion criteria

This research stream is complete only when every adopted component has exact source provenance, mapped Airbase ownership/contracts, executed tests, reproducible workload evidence, current license/security disposition, an approved ADR and maintained regression coverage. Components not meeting that bar remain pattern references only.
