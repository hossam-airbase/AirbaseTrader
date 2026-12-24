# System Architecture Description

**Baseline:** 1.0.0-foundation | **Status:** proposed

## Drivers
Preserve broker accounts while independently controlling Airbase trading permission; enforce independent deterministic risk; model broker execution as asynchronous/uncertain; reconstruct state after failures; support multiple strategies and brokers; isolate research from live execution; avoid premature distributed complexity.

## Architecture style
Use domain-driven design, bounded contexts, ports/adapters, event-driven integration and explicit transactional boundaries. Begin as a modular core with isolated strategy and market-data workers. Extract microservices only when measured scale, resilience or team boundaries justify the operational cost.

### Logical planes
- **Control:** identity, policy, configuration, mission and fleet.
- **Intelligence:** market data, normalization, features, regime and opportunity analysis.
- **Trading:** trade intent, risk, OMS, EMS, positions and ITME.
- **Evidence:** audit/Black Box, analytics, metrics, traces and replay.
- **Research:** history, backtest, simulation, walk-forward and model evaluation.

Research must not share live credentials or mutable live order state.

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

## Consistency and failure semantics
- PostgreSQL is transactional authority for Airbase-owned risk reservations, order intents, permissions and state transitions.
- Use transactional outbox and idempotent consumers.
- Do not assume exactly-once broker execution. Use at-least-once messaging and idempotent internal effects.
- Ambiguous submission becomes SUBMISSION_UNKNOWN; block duplicate dispatch until broker lookup/reconciliation resolves it.
- Stale account/position state or unavailable risk authority fails closed for new exposure.
- Emergency suspension blocks new exposure first. Existing positions remain visible; close/reduce requires explicit emergency policy and broker confirmation.
- Kill switch never disables/deletes/deactivates broker accounts.

## Logical deployment target
Authenticated web client; API gateway; control/trading modules; isolated strategy workers; market-data ingestion; PostgreSQL; durable event transport/outbox; broker adapter with scoped secrets; audit/analytics stores; observability. Local development may use containers. Cloud, region, HA, RPO/RTO and hosting remain open ADRs.

## Security boundaries
Strategy workers receive projections and submit intents only. AI has scoped read/recommendation tools and no secrets or direct execution. Broker adapter alone receives credentials. Risk policy writes are tightly controlled. Operator and developer permissions are separate. Logs/traces redact credentials and sensitive identifiers.

## Quality tactics
| Attribute | Tactic |
|---|---|
| Safety | Central authorization, fail-closed exposure increase, explicit environment |
| Reliability | Outbox, idempotency, reconciliation, bounded retry |
| Auditability | Append-only events, correlation IDs, signed checkpoints |
| Modifiability | Ports/adapters, bounded contexts, versioned contracts |
| Performance | In-process calls in modular core; async market fanout |
| Scalability | Horizontally scale ingestion and strategy workers |
| Security | Least privilege, isolated credentials, signed releases |
| Testability | Deterministic clock, simulator, contract tests and replay |

Capital.com endpoints, quotas, session behavior, instrument eligibility and order capabilities require current official documentation and demo verification: **VERIFY_AGAINST_BROKER_SPEC**. No SOR or HFT performance is assumed. Stack and hosting require benchmarks and ADR approval.
