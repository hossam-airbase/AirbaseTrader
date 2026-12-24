# Broker Adapter Reverse-Engineering Review — Trading Engine References

**Document ID:** AIRBASE-RESEARCH-BRK-001  
**Version:** 1.1.0-proposed
**Status:** Component map; NautilusTrader source pin/component inspection completed at v2.0.0rc11; other engine source/test audits and adoption decisions remain OPEN  
**Owner:** Broker Integration / Research Engineering  
**Last reviewed:** 2026-12-24  
**Decision:** Reference patterns only. No upstream dependency or source reuse approved.

## 1. Evaluation method

For NautilusTrader, see [AIR-NT-RE-002](AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md) for the pinned RC11 source review. For every other candidate, record immutable repository URL, commit SHA, source path, test path, SPDX/license notices, dependency/SBOM, security advisories, mutation idempotency, unknown-outcome handling, stream recovery, reconciliation, test execution and representative operational benchmarks. A root license label is not a legal conclusion for every optional connector or transitive dependency.

## 2. Component map

| Project | Components to inspect | Architectural fit | Risks / operational questions | Evidence to collect |
|---|---|---|---|---|
| NautilusTrader | ExecutionClient, ExecutionEngine, ExecutionReport/Order events, MessageBus, Cache, reconciliation and venue adapter tests | Strong reference for normalized execution events, adapter boundary and event-driven order state | Rust/Python boundary, connector-specific semantics, async recovery, order cache vs venue truth, strategy isolation | exact adapter tests, duplicate/out-of-order reports, reconnect, partial fills, unknown submit, cache rebuild |
| LEAN | IBrokerage, BrokerageTransactionHandler, OrderTicket, OrderEvent, BrokerageMessageEvent, brokerage model interfaces and regression tests | Strong reference for brokerage abstraction, transaction processing and normalized order events | Brokerage-specific behavior, transaction thread/retry semantics, brokerage models, Python.NET/user-code boundary | brokerage integration tests, order ticket races, cancel/replace, partial fills, reconnect and backtest/live parity |
| Freqtrade | Exchange abstraction, Exchange subclasses, throttling, order handling, trade/order persistence, dry-run and exchange tests | Useful reference for exchange client separation, throttling and persisted trade lifecycle | CCXT behavior/versions, Python plugin/config risks, dry-run divergence, exchange-specific order semantics | exchange contract tests, precision/limits, rate-limit handling, timeout/unknown submit, partial fill and restart recovery |
| Hummingbot | ConnectorBase, RESTAssistant/WSAssistant, WebAssistantsFactory, OrderTracker, InFlightOrder, UserStreamTracker, throttler and connector tests | Strong reference for async connector lifecycle, client-order tracking, throttling and user-stream recovery | connector implementation variance, event ordering, cancellation, credential scope and connector-specific state | connector test harness, event duplication/gaps, reconnect, throttling, order tracker restoration, cancellation races |

## 3. License and supply-chain baseline

The existing repository source review records the following root-project license snapshots: NautilusTrader LGPL-3.0; LEAN Apache-2.0; Freqtrade GPL-3.0; Hummingbot Apache-2.0. These snapshots must be rechecked at the exact selected commit, including nested modules, connectors, optional dependencies, copied snippets, generated artifacts and transitive packages. Freqtrade GPL implications require specific legal review before source reuse or derivative distribution. No component is approved solely because its root license appears permissive.

## 4. Airbase adaptation rules

- Implement Airbase-owned `BrokerPort` and canonical order/position/event schemas.
- Keep credentials and network egress in the adapter process only.
- Use broker-specific capability snapshots; unsupported features are rejected, not simulated silently.
- Treat broker ack, deal reference, execution report, fill and reconciled position as distinct.
- Persist dispatch attempts before I/O; unknown outcome reconciles before retry.
- Preserve raw evidence and source timestamps; projections are rebuildable.
- Keep read-only discovery mode independent from broker API-key privilege class.
- Never expose upstream connector/client objects to strategies or AI.
- No broker account lifecycle, account-preference, leverage, active-account switching or API-key administration operations.

## 5. Required source audit checklist

For each component selected for deeper review:
1. Pin exact commit SHA and record source/test paths.
2. Verify license files and SPDX for root, nested modules and dependencies.
3. Generate SBOM; scan CVEs, advisories, secrets and unsafe deserialization.
4. Read mutation, retry, idempotency and reconnect implementations.
5. Run clean-checkout focused tests; retain command, runtime, environment and logs.
6. Add fault tests for ambiguous submission, duplicate reports, stream loss, partial fills and process restart.
7. Benchmark latency p50/p95/p99, throughput, CPU, memory, recovery time and operator toil under a versioned workload.
8. Record adaptation decision in ADR; do not copy code before license/security review.

## 6. Current disposition

| Item | Status |
|---|---|
| Component families identified | Documented |
| Root-license snapshots | Existing source review; revalidation required |
| Exact immutable commit pins | OPEN |
| Focused upstream tests executed | OPEN |
| Full SBOM/advisory audit | OPEN |
| Connector fault benchmark | OPEN |
| Adoption ADR | None |
| Airbase implementation | Not implied |

Capital.com wire facts remain governed by the official documentation and the `VERIFY_AGAINST_BROKER_SPEC` rule. Reverse-engineering outputs are engineering evidence, not authority to bypass Airbase's risk, execution or account-preservation invariants.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Links pinned NautilusTrader RC11 source review and keeps other engine audits open. |
