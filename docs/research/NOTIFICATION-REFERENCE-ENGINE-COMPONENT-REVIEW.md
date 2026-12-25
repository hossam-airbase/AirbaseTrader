# Notification Reference-Engine Component Review

**Document ID:** AIRBASE-RESEARCH-NOTIFY-001  
**Review date:** 2026-12-24  
**Status:** Historical preliminary source review; NautilusTrader source semantics are superseded by AIR-NT-RE-002 RC11 audit; other engine source pins remain historical  
**Owner:** Notifications / Engineering Research  
**Last reviewed:** 2026-12-24  
**Scope:** Notification/eventing components in NautilusTrader, LEAN, Freqtrade and Hummingbot.

## 1. Executive decision

Use these repositories as design references only. The inspected components provide useful event dispatch, adapter isolation, queueing and persistence patterns, but none is a complete Airbase notification subsystem. Airbase requires stronger canonical semantic stages, tenant/account/environment authorization, durable recipient inbox, idempotent delivery, P0 escalation, user preferences, accessibility and proof of source authority.

**Decision:** no code copy, package dependency or runtime integration is approved by this review. Build the notification bounded context against Airbase-owned contracts. Any future adoption requires a separate ADR, legal review, SBOM, vulnerability review, pinned dependency and focused compatibility/failure tests.

## 2. Source pins and license snapshot

The following immutable source revisions were selected from repository commit history on the review date. File blob IDs are recorded to make the inspected source reproducible.

| Project | Commit pin | Inspected component | Declared license at pin | Initial legal/architecture note |
|---|---|---|---|---|
| NautilusTrader | 3bc9d273aa472d18c5b5a9a5ddc0c604e56a234c | crates/common/src/msgbus/core.rs; LICENSE | LGPL-3.0 | Linking/modification and distribution obligations require counsel review before reuse or dependency adoption. |
| LEAN | 41a14bf0c535525f235b53c3b2677e5e0c04f31d | Common/Notifications/NotificationManager.cs; Tests/Common/Notifications/NotificationManagerTests.cs; LICENSE | Apache-2.0 | Permissive license; preserve notices and review NOTICE/third-party dependency obligations. |
| Freqtrade | 98b7264b67284b0d5b50d6886e88d46528e5be31 | freqtrade/rpc/rpc_manager.py; tests/rpc/test_rpc_manager.py; pyproject.toml; LICENSE | GPL-3.0-only | Strong copyleft; do not copy or link into proprietary Airbase components without formal legal architecture approval. |
| Hummingbot | 3351adad0a09f6a57a202219d3e52fe794672421 | hummingbot/core/pubsub.pyx; hummingbot/core/event/events.py; hummingbot/connector/markets_recorder.py; test/hummingbot/core/test_pubsub.py; test/hummingbot/connector/test_markets_recorder.py; LICENSE | Apache-2.0 | Permissive license; preserve notices and review transitive dependency/license inventory. |

The pins are repository commits, not release endorsements. License conclusions are based on the repository license files and, for Freqtrade, the package metadata declaring GPL-3.0-only. This is an engineering screening, not legal advice or a complete per-file SPDX/NOTICE audit.

## 3. NautilusTrader — typed message bus and actor eventing

**Source pin:** 3bc9d273aa472d18c5b5a9a5ddc0c604e56a234c  
**Source:** [MessageBus core](https://github.com/nautechsystems/nautilus_trader/blob/3bc9d273aa472d18c5b5a9a5ddc0c604e56a234c/crates/common/src/msgbus/core.rs)  
**Tests:** tests are included in the core module under Rust test configuration; the [testing guide](https://github.com/nautechsystems/nautilus_trader/blob/3bc9d273aa472d18c5b5a9a5ddc0c604e56a234c/docs/developer_guide/testing.md) describes cross-layer subscribe/publish coverage.

### Observed design

- Separates typed routing from Any-based dynamic routing.
- Typed topic routers and point-to-point endpoint maps use static dispatch and avoid per-handler runtime downcasts.
- Dynamic routing supports extension and Python interoperability at additional runtime type-checking cost.
- Source comments explicitly warn that typed and Any routing use separate paths; mismatching publisher/subscriber APIs can cause message loss.
- Tests exercise bus construction, encoding selection, subscription/routing and handler behavior. The developer guide advocates testing at Rust engine, actor, Python bridge and Python API layers.

### Fit for Airbase

**Adopt as a pattern:** typed internal domain events and compile-time contracts for hot-path risk/order/execution events; isolate dynamic extension points behind validated adapters; add contract tests at each language/process boundary.

**Do not adopt as-is:** an in-memory trading message bus is not a durable notification inbox or cross-device delivery service. Airbase still needs transactional outbox, event schema registry, recipient scope, durable notification rows, replay cursor, delivery attempts and escalation state.

### Risks and operational complexity

- In-process bus semantics and external transport/persistence semantics are different.
- Dynamic Any routing increases runtime type failure surface.
- Synchronous callbacks/re-entrancy and lifecycle ordering require explicit tests.
- LGPL-3.0 has obligations that must be reviewed before code reuse or distribution.
- Performance claims in source comments are not Airbase benchmarks; reproduce under Airbase workloads before using them as targets.

**Airbase recommendation:** model domain events with typed/versioned schemas, but send them through the existing Airbase outbox/event infrastructure. Notification consumers should be idempotent and isolated from the trading hot path.

## 4. LEAN — notification manager and live-only queue

**Source pin:** 41a14bf0c535525f235b53c3b2677e5e0c04f31d  
**Sources:** [NotificationManager.cs](https://github.com/QuantConnect/Lean/blob/41a14bf0c535525f235b53c3b2677e5e0c04f31d/Common/Notifications/NotificationManager.cs), [NotificationManagerTests.cs](https://github.com/QuantConnect/Lean/blob/41a14bf0c535525f235b53c3b2677e5e0c04f31d/Tests/Common/Notifications/NotificationManagerTests.cs).

### Observed design

- NotificationManager exposes email, SMS and web notification methods and stores notification objects in a ConcurrentQueue.
- The manager receives a liveMode flag; email and SMS calls return false and do not enqueue in non-live mode.
- SMS length is bounded; rejected input reports an error through an injected error callback.
- Tests instantiate the manager in both live and non-live modes and assert enqueue behavior and notification type.
- Product documentation says notifications are intended for live trading, can be slow through email providers, and are ignored during backtests.

### Fit for Airbase

**Adopt as a pattern:** explicit environment/mode policy at the notification boundary, bounded provider payload validation, injectable error reporting and tests for mode-dependent routing.

**Do not adopt as-is:** a concurrent in-memory queue is not a durable inbox; the manager itself does not establish end-user delivery, durable retry, idempotency, per-recipient authorization, escalation, acknowledgement or source-event provenance. Live-only suppression is also too coarse for Airbase, which needs distinct DEMO, LIVE, SIMULATION, BACKTEST and REPLAY policies.

### Risks and operational complexity

- External email/SMS latency and provider limits must not block execution.
- Queue ownership/consumer lifecycle and process restart behavior need separate verification.
- A bool return/enqueue result is not proof of provider acceptance or human receipt.
- Apache-2.0 is compatible in principle with many proprietary distributions subject to notice/attribution obligations; dependency and NOTICE review remains required.

**Airbase recommendation:** retain a durable canonical inbox for all environments with explicit channel policies. Do not suppress all non-LIVE events; simulation and replay should remain visible but marked and silent by default.

## 5. Freqtrade — RPC manager, per-handler workers and isolation

**Source pin:** 98b7264b67284b0d5b50d6886e88d46528e5be31  
**Sources:** [rpc_manager.py](https://github.com/freqtrade/freqtrade/blob/98b7264b67284b0d5b50d6886e88d46528e5be31/freqtrade/rpc/rpc_manager.py), [test_rpc_manager.py](https://github.com/freqtrade/freqtrade/blob/98b7264b67284b0d5b50d6886e88d46528e5be31/tests/rpc/test_rpc_manager.py), [pyproject.toml](https://github.com/freqtrade/freqtrade/blob/98b7264b67284b0d5b50d6886e88d46528e5be31/pyproject.toml).

### Observed design

- RPCManager registers enabled modules such as Telegram, Discord, webhook and API server.
- Queued handlers receive a dedicated worker thread so slow webhook/provider operations do not block the bot's main dispatch path.
- Each module has its own Queue and worker; dispatch shallow-copies messages before queueing.
- Delivery catches NotImplementedError and general exceptions, logs module-specific failures and continues.
- Queue depth warning is emitted at intervals; flush exists for tests; cleanup manages worker/module lifecycle.
- Tests cover disabled/enabled modules, provider exception isolation, queue processing, flush and cleanup behavior.
- The inspected Queue is constructed without a maxsize, so it is unbounded at this point in the code.

### Fit for Airbase

**Adopt as a pattern:** isolate each provider/adapter from the trading engine; give slow channels independent workers; protect producer payloads from mutation; make worker lifecycle and error handling explicit; test provider exceptions and cleanup.

**Do not adopt as-is:** an unbounded in-memory queue can grow without limit during provider outage or overload. Logging an exception does not provide durable retry or DLQ. The RPC payload model is not sufficient for tenant/account/environment scope, source authority, schema evolution or incident acknowledgement.

### Risks and operational complexity

- Per-module thread count grows with provider modules and bot instances.
- Unbounded queue risks memory exhaustion during prolonged outage.
- In-memory pending messages are lost on process crash.
- Shallow copy does not make nested payload immutable.
- GPL-3.0-only creates a material copyleft constraint for code reuse and potential linking; do not copy or adopt without formal legal approval.

**Airbase recommendation:** durable queue/outbox and delivery rows, bounded workers, provider-level concurrency caps, circuit breakers, bounded retry with jitter, DLQ, backpressure metrics and no dependency from provider completion to source trading event commit.

## 6. Hummingbot — PubSub, typed market events and MarketsRecorder

**Source pin:** 3351adad0a09f6a57a202219d3e52fe794672421  
**Sources:** [PubSub](https://github.com/hummingbot/hummingbot/blob/3351adad0a09f6a57a202219d3e52fe794672421/hummingbot/core/pubsub.pyx), [events.py](https://github.com/hummingbot/hummingbot/blob/3351adad0a09f6a57a202219d3e52fe794672421/hummingbot/core/event/events.py), [MarketsRecorder](https://github.com/hummingbot/hummingbot/blob/3351adad0a09f6a57a202219d3e52fe794672421/hummingbot/connector/markets_recorder.py), [PubSub tests](https://github.com/hummingbot/hummingbot/blob/3351adad0a09f6a57a202219d3e52fe794672421/test/hummingbot/core/test_pubsub.py), [MarketsRecorder tests](https://github.com/hummingbot/hummingbot/blob/3351adad0a09f6a57a202219d3e52fe794672421/test/hummingbot/connector/test_markets_recorder.py).

### Observed design

- Cython PubSub routes event tags to listeners and uses weak references to avoid retaining dead listener objects.
- Dead-listener cleanup is opportunistic on listener addition and performed during selected operations; listener enumeration/dispatch is linear in listeners for a tag.
- MarketEvent provides typed lifecycle events such as order-created, order-filled, cancelled, expired and failure, with dataclass/NamedTuple payloads.
- MarketsRecorder subscribes to connector events and persists orders, fills and related state through SQLAlchemy-backed storage.
- Tests cover listener registration, duplicate registration, removal and event routing; MarketsRecorder tests exercise recorder integration with trade/order/position data.

### Fit for Airbase

**Adopt as a pattern:** typed event tags and payloads; explicit lifecycle events; recorder as a separate subscriber; listener lifecycle tests; persist source trade/order events independently from user-facing notification delivery.

**Do not adopt as-is:** PubSub is an in-process dispatcher, not a cross-service durable event bus. Weak-reference cleanup is not a substitute for explicit subscription ownership. MarketsRecorder's trade persistence is not a recipient inbox, delivery-attempt ledger or escalation engine.

### Risks and operational complexity

- Cython/native build toolchain increases maintenance and debugging cost.
- Listener callback execution semantics and exceptions need exact tests; do not assume asynchronous isolation.
- Linear listener dispatch can become costly at high fanout.
- SQLite/local recorder behavior is not equivalent to HA durable delivery.
- Apache-2.0 is permissive subject to notices; verify all bundled subcomponents and transitive licenses.

**Airbase recommendation:** use explicit event types and recorder separation, but keep canonical event persistence and notification delivery in Airbase-owned backend contracts. Do not import Cython PubSub as a dependency solely for notifications.

## 7. Comparative decision matrix

| Criterion | NautilusTrader | LEAN | Freqtrade | Hummingbot |
|---|---|---|---|---|
| Event taxonomy | Strong typed/in-process event model | Notification object/channel model | RPC message-type model | Strong market lifecycle event tags |
| Provider isolation | Not the primary purpose of MessageBus | Queue boundary visible; downstream delivery separate | Per-provider worker thread | Listener callbacks; no generic notification worker evidenced in inspected files |
| Durable recipient inbox | No | No | No | MarketsRecorder persists trading records, not recipient inbox |
| Retry/DLQ evidence in inspected component | Not established | Not established in manager | Exceptions logged; durable retry/DLQ not established | Not established for PubSub |
| Backpressure | Not established as notification policy | Not established | Unbounded per-module queue observed | Fanout/listener cost linear; bounded async queue not established |
| Test evidence | Core routing tests and cross-layer testing guidance | Live/non-live enqueue and validation tests | Provider lifecycle/error/queue/cleanup tests | Listener lifecycle and recorder integration tests |
| License screening | LGPL-3.0 | Apache-2.0 | GPL-3.0-only | Apache-2.0 |
| Best Airbase use | Typed event contracts | Channel/mode validation | Provider isolation pattern | Event taxonomy and independent recorder pattern |

## 8. Airbase architecture decisions derived from review

1. **Canonical events:** adopt typed, versioned event contracts with explicit source authority and semantic stage.
2. **Durability:** use transactional outbox/inbox and persistent recipient notification rows; never rely on in-memory queues as the system of record.
3. **Isolation:** provider workers are separate from execution and cannot block order/risk processing.
4. **Bounded operations:** every queue, retry, concurrency limit and payload has a configured bound and observable overflow behavior.
5. **Idempotency:** source event, recipient notification, channel attempt, acknowledgement and escalation each have distinct idempotency keys.
6. **Semantic truth:** order submission, broker acknowledgement, partial/full fill, reconciled position and accounting finalization remain separate event stages.
7. **Access control:** tenant, user, workspace, environment and account scope are checked server-side for every operation.
8. **Replay:** replay is marked and silent by default; it never routes to live provider channels unless an explicit preview policy permits it.
9. **No execution coupling:** no notification provider can issue or mutate broker commands or risk/account permissions.
10. **No dependency adoption:** no candidate dependency is approved from this review.

## 9. Validation limitations and follow-up

This is a source-level architecture and test-code review at the pinned commits. **No upstream test suite was executed**; test files were inspected, not run. No SBOM generation, vulnerability scan, dependency tree audit, license compatibility opinion, performance benchmark or penetration test was performed. Hummingbot's inspected files establish event dispatch and trade recording, not a complete user-notification provider service.

Before any component adoption, the owner must:
- rerun source review at the exact candidate release/commit;
- produce SPDX/CycloneDX SBOM and transitive license inventory;
- inspect security advisories and dependency health;
- run the relevant upstream tests and Airbase adapter contract tests;
- benchmark throughput, queue growth, latency and failure recovery;
- test shutdown/restart, provider timeout, partial failure, duplicate delivery and replay;
- obtain architecture and legal approval through an ADR.

## 10. Traceability

Supports REQ-NOT-013–026, E19, E1/E2 event and persistence foundations, E21 backend contracts and E25 workstation delivery. This review is reference evidence only; it is not a dependency approval or implementation completion record.
