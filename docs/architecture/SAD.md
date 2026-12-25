# System Architecture Description

**Document ID:** AIRBASE-ARCH-SAD-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed system architecture; architecture-owner approval and implementation conformance pending  
**Owner:** System Architecture  
**Last reviewed:** 2026-12-24

**Baseline:** 1.1.0-detailed-design | **Status:** proposed

## Drivers
Preserve broker accounts while independently controlling Airbase trading permission; enforce independent deterministic risk; model broker execution as asynchronous/uncertain; reconstruct state after failures; support multiple strategies and brokers; isolate research from live execution; avoid premature distributed complexity.

## Architecture style
Use domain-driven design, bounded contexts, ports/adapters, event-driven integration and explicit transactional boundaries. Begin as a modular core with isolated strategy and market-data workers. Extract microservices only when measured scale, resilience or team boundaries justify the operational cost.

## Logical planes
- **Control:** identity, policy, configuration, mission and fleet.
- **Intelligence:** market data, normalization, features, regime and opportunity analysis.
- **Trading:** trade intent, risk, OMS, EMS, positions and ITME.
- **Evidence:** audit/Black Box, analytics, metrics, traces and replay.
- **Research:** history, backtest, simulation, walk-forward and model evaluation.

Research must not share live credentials or mutable live order state.

## Engine technology direction
The preferred engine direction is Rust-native for typed domain models, event sequencing, clock abstraction, cache, deterministic scheduler, order state machine and simulation primitives. Python provides strategy authoring, quant research, model experimentation and orchestration through a versioned API/FFI boundary. Pure Rust strategies are supported as an advanced path. The choice remains subject to a benchmark and FFI safety spike; the application control plane language is not yet locked.

## Command path
1. Strategy/operator submits canonical TradeIntent.
2. Gateway validates identity, strategy version, environment and instrument.
3. Risk authority checks limits and atomically reserves capacity.
4. OMS persists authorized order intent and idempotency key.
5. Transactional outbox publishes dispatch command.
6. EMS maps canonical command to broker request.
7. Adapter submits once and records broker reference.
8. Confirmation/streaming/reconciliation resolves acknowledgement and fills.
9. Position projection updates only from confirmed broker events.
10. ITME evaluates position and proposes policy-bounded changes.
11. Black Box records every material transition.

No UI, strategy or AI component calls broker adapter directly.

## Event engine and time
Commands express requests; events express facts. Canonical transport names and versions are defined in [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md). In-process event dispatch is distinct from durable inter-process transport. Strategies receive an injected clock and immutable events; direct system-clock reads are prohibited in deterministic strategy handlers. Event, receive, process, persist and monotonic time are separately represented. Stable per-run/partition sequence ordering supports replay. Nanosecond timestamp representation is not a promise of nanosecond timing accuracy or end-to-end execution.

## Research/live parity
Backtest, replay, simulation and live share strategy-facing domain contracts and lifecycle semantics. They use distinct data/execution adapters and isolated permission domains. Cache restore does not run strategies or connect to venues. Full simulation uses virtual time and seeded venue/fill models. Live fills are not expected to match simulation.

## Consistency and failure semantics
- PostgreSQL is transactional authority for Airbase-owned risk reservations, order intents, permissions and state transitions.
- Use transactional outbox and idempotent consumers.
- Do not assume exactly-once broker execution. Use at-least-once messaging and idempotent internal effects.
- Ambiguous submission moves the EMS ExecutionAttempt to `SUBMISSION_UNKNOWN` and the OMS Order to `EXECUTION_UNCERTAIN`; block duplicate dispatch until broker lookup/reconciliation resolves it. See [canonical OMS/EMS state machines](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md).
- Stale account/position state or unavailable risk authority fails closed for new exposure.
- Emergency suspension blocks new exposure first. Existing positions remain visible; close/reduce requires explicit emergency policy and broker confirmation.
- Kill switch never disables/deletes/deactivates broker accounts.

## Logical deployment target
Authenticated web client; API gateway; control/trading modules; isolated strategy workers; market-data ingestion; PostgreSQL; durable event transport/outbox; broker adapter with scoped secrets; audit/analytics stores; observability. Local development may use containers. Cloud, region, HA, RPO/RTO and hosting remain open ADRs.

## Security boundaries
Strategy workers receive projections and submit intents only. AI has scoped read/recommendation tools and no secrets or direct execution. Broker adapter alone receives credentials. Risk policy writes are tightly controlled. Operator and developer permissions are separate. Logs/traces redact credentials and sensitive identifiers. Python native bindings validate every input and isolate untrusted strategies.

## Quality tactics
| Attribute | Tactic |
|---|---|
| Safety | Central authorization, fail-closed exposure increase, explicit environment |
| Reliability | Outbox, idempotency, reconciliation, bounded retry |
| Auditability | Append-only events, correlation IDs, signed checkpoints |
| Modifiability | Ports/adapters, bounded contexts, versioned contracts |
| Performance | In-process dispatch in measured hot paths; async market fanout |
| Scalability | Horizontally scale ingestion and strategy workers |
| Security | Least privilege, isolated credentials, signed releases |
| Testability | Deterministic clock, seeded simulator, property tests and replay |

Capital.com endpoints, quotas, session behavior, instrument eligibility and order capabilities require current official documentation and demo verification: **VERIFY_AGAINST_BROKER_SPEC**. No SOR or HFT performance is assumed. Stack and hosting require benchmarks and ADR approval.