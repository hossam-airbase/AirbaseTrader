# AI Integration Reference Review — Trading Engine Patterns

**Document ID:** AIRBASE-RESEARCH-AI-001  
**Version:** 1.1.0-proposed
**Status:** Architectural mapping; NautilusTrader source-level review completed at v2.0.0rc11; LEAN/Freqtrade/Hummingbot source/test audits remain open  
**Owner:** AI Architecture / Research Engineering  
**Last reviewed:** 2026-12-24  
**Decision:** Use as pattern references only. No engine dependency or source adoption approved.

## 1. Scope and interpretation

The detailed NautilusTrader component source audit is recorded in [AIR-NT-RE-002](AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md); this AI-specific mapping remains a pattern review, not a full audit of LEAN/Freqtrade/Hummingbot. NautilusTrader, LEAN, Freqtrade and Hummingbot are trading-system references, not complete enterprise multi-agent/LLM governance platforms. This review evaluates the seams where governed AI can integrate safely: strategy interfaces, event/context production, execution boundary, simulation parity, plugin isolation and testability. It does not claim that these projects natively implement Airbase's agent registry, model governance, tool permission gateway, context privacy controls or AI decision audit.

## 2. Component-level mapping

| AI integration concern | NautilusTrader | LEAN | Freqtrade | Hummingbot | Airbase design decision |
|---|---|---|---|---|---|
| Strategy-facing interface | Strategy/Actor APIs and typed data subscriptions | QCAlgorithm lifecycle and typed subscriptions | IStrategy callbacks | Strategy/controller/executor contracts | Stable Airbase Strategy SDK; AI strategy assistant emits TradeIntentCandidate only |
| Event/context source | MessageBus, clock, data/execution events | Time frontier, Slice/TimeSlice and order events | Bot loop, DataProvider, trade/order state | Clock/event loop, order book and user stream events | Build permission-filtered ContextSnapshot with source authority, timestamps and freshness |
| Agent orchestration | Trading runtime/event orchestration patterns, not general LLM multi-agent governance | Algorithm lifecycle scheduling, not general LLM agent governance | Single-bot strategy lifecycle, not general agent delegation | Strategy/controller orchestration, not full model governance | Separate Agent Orchestrator and explicit attenuated child grants |
| Tool authorization | Trading engine permissions are not Airbase AI tool grants | Brokerage/algorithm APIs are not model tool authorization | Exchange interface is not agent authorization | Connector API is not agent authorization | Independent deny-by-default Tool Gateway with dispatch-time revalidation |
| Model/provider integration | No assumption of native model registry/provider governance | No assumption of native model registry/provider governance | No assumption of native model registry/provider governance | No assumption of native model registry/provider governance | Provider-neutral ModelAdapter, Model Registry and inference router |
| Simulation parity | Backtest/live engine contexts and event replay | Backtest/live engine and reality/fill models | Backtesting, dry-run and lookahead tooling | Paper trade and connector simulation | Same versioned strategy/intent contracts, separate explicit simulation fidelity |
| Execution boundary | ExecutionClient and order state | Transaction manager and brokerage models | Exchange abstraction and order persistence | ConnectorBase and ClientOrderTracker | AI never accesses execution ports; OMS/EMS enforce risk and broker policy |
| Audit/evidence | Event/order history patterns | Order events and backtest results | Trade/order persistence and reports | Order/trade update tracking | Separate append-only AI audit correlating model, context, tool, human and broker evidence |

## 3. Project-specific assessment

### NautilusTrader
- **Inspect for AI integration:** strategy/actor lifecycle, MessageBus subscriptions, clock/timer, data and execution events, order cache, backtest/live context boundaries, plugin loading and relevant unit/integration tests.
- **Architectural fit:** strong reference for deterministic event consumption and replayable context production. It does not replace model/provider governance, agent identity, retrieval ACLs or tool authorization.
- **License:** root repository snapshot in the existing reference source review was recorded as LGPL-3.0. Revalidate exact revision, linking/distribution implications and all transitive/optional dependencies before any code use.
- **Security/operations:** inspect Rust/Python FFI, strategy/plugin isolation, serialization, event-bus trust, adapter credentials, native build supply chain, recovery and resource controls.
- **Required test evidence:** event ordering, duplicate delivery, clock determinism, actor lifecycle, restart/replay, order-state transitions and no strategy-to-broker credential path.
- **Airbase disposition:** use event/clock and strategy lifecycle as design references; keep LLM orchestration and tool policy external and independently enforced.

### QuantConnect LEAN
- **Inspect for AI integration:** AlgorithmManager, TimeSlice/frontier, typed data subscriptions, transaction/order event flow, model interfaces, backtest/live parity and test harness.
- **Architectural fit:** strong reference for typed context construction, model interfaces and deterministic simulation assumptions. It does not supply Airbase's multi-agent authorization or model-provider privacy boundary.
- **License:** root snapshot in existing source review was recorded as Apache-2.0. Revalidate exact commit, notices, patent terms and third-party dependencies.
- **Security/operations:** inspect Python.NET and algorithm isolation, user-code execution, data-provider credentials, package loading, network egress and process resource limits.
- **Required test evidence:** data-frontier ordering, algorithm lifecycle, order events, brokerage models, fill/fee/slippage models, backtest/live parity and sandbox negative tests.
- **Airbase disposition:** reference typed context and simulation model interfaces; do not expose LEAN brokerage/transaction APIs as AI tools.

### Freqtrade
- **Inspect for AI integration:** IStrategy callback contract, DataProvider, bot loop, protections, trade/order persistence, dry-run, lookahead analysis, strategy loading and tests.
- **Architectural fit:** useful reference for simple strategy plugin contracts, configuration validation, dry-run and research evaluation. It is not a multi-agent runtime or centralized enterprise tool authorization system.
- **License:** root snapshot in existing source review was recorded as GPL-3.0. Source reuse, linking and derivative distribution require legal review and are not approved by this document.
- **Security/operations:** inspect Python strategy execution, plugin import behavior, exchange credential storage, API/UI authentication, process isolation and dependency advisories.
- **Required test evidence:** callback order, persistence, protection behavior, lookahead detection, dry-run divergence, exchange failure and plugin sandbox tests.
- **Airbase disposition:** behavioral and test-method reference only; never expose exchange interfaces or unrestricted strategy callbacks to an LLM agent.

### Hummingbot
- **Inspect for AI integration:** Strategy/controller/executor contracts, Clock, ConnectorBase, OrderBookTracker, user-stream tracker, InFlightOrder, ClientOrderTracker and connector tests.
- **Architectural fit:** useful reference for asynchronous task lifecycle, connector events, order update normalization and stream recovery. It does not replace model governance, agent grants or privacy-aware memory.
- **License:** root snapshot in existing source review was recorded as Apache-2.0. Verify companion repositories, connectors and dependency licenses individually.
- **Security/operations:** inspect connector authentication/session refresh, websocket payload validation, API-key storage, plugin loading, async cancellation and dependency supply chain.
- **Required test evidence:** connector contract suite, duplicate/missing/out-of-order updates, reconnect, stream gaps, cancellation, executor lifecycle and credential isolation.
- **Airbase disposition:** connector/event lifecycle reference; AI tools must consume normalized read APIs and proposal APIs, never connector objects.

## 4. Integration architecture

AI integration is deliberately one-way at the trading authority boundary:

1. Domain services publish approved, versioned read events and projections.
2. Context Builder obtains scoped evidence through authenticated read APIs.
3. AI produces typed assessment or proposal.
4. Output Validator checks schema, evidence references, expiry and scope.
5. Proposal API accepts the candidate without granting execution.
6. Deterministic Risk Authority, human approval policy and OMS/EMS independently govern any later action.

No agent is given a NautilusTrader ExecutionClient, LEAN TransactionManager, Freqtrade Exchange object or Hummingbot ConnectorBase handle. No AI tool provides generic broker API access.

## 5. License, security and operational adoption gates

For every candidate component:
- Pin exact upstream repository, commit SHA, source paths and corresponding test paths.
- Verify root and nested SPDX identifiers, notices, optional extras, transitive SBOM and distribution model.
- Run dependency and container scans; review advisories and threat model.
- Run clean-checkout unit, integration and contract tests; retain logs and environment.
- Benchmark event throughput, latency percentiles, memory, CPU, startup and recovery under a documented workload.
- Inspect plugin/strategy sandbox, network egress, secret handling, data serialization, async cancellation and restart behavior.
- Record operational dependencies, upgrade cadence, failure modes and recovery runbooks.
- Map the component behind Airbase-owned ports; create an ADR before adopting any dependency or source.

Hard rejection conditions: incompatible license, critical unresolved vulnerability, inability to isolate untrusted strategy code, unsafe broker side-effect replay, ambiguous order/fill semantics, or missing evidence for recovery.

## 6. Open audit items

| Work item | Status |
|---|---|
| High-level component mapping | Documented |
| Existing root-license snapshots | Referenced; not a legal conclusion |
| Exact immutable commit pins for selected components | OPEN |
| Source/test path verification at those pins | OPEN |
| Clean upstream test execution | OPEN |
| Full SBOM and advisory review | OPEN |
| AI integration interface spike | OPEN |
| Performance/recovery benchmark | OPEN |
| Adoption decision | None |

## 7. Safety invariants

Capital.com DEMO and LIVE accounts must never be disabled, deleted, deactivated, closed or have their existence/configuration modified by Airbase. Emergency controls revoke Airbase grants and block new Airbase-originated exposure while preserving existing-position visibility and reconciliation. All unverified Capital.com behavior remains VERIFY_AGAINST_BROKER_SPEC.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Links completed NautilusTrader RC11 source audit and distinguishes other engine audits still open. |
