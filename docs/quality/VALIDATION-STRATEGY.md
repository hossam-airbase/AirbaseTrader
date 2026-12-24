# Verification, Validation and Release Strategy

**Document ID:** AIR-QA-001  
**Version:** 1.1.0-detailed-design  
**Status:** Proposed quality baseline.

## 1. Verification layers

| Layer | Scope | Required evidence |
|---|---|---|
| Static | type, lint, dependencies, secrets, SAST, licenses | reproducible CI artifacts |
| Unit | domain rules, state machines, sizing, indicators | deterministic tests and critical branch coverage |
| Contract | REST, gRPC, event, broker schemas | provider/consumer compatibility |
| Integration | DB, outbox/inbox, cache, event transport | ephemeral environment and migration tests |
| Broker DEMO | auth, discovery, quotes, orders, fills, reconciliation | sanitized evidence and run IDs |
| Simulation | deterministic replay and paper execution | fixed dataset, seed, clock and cost model |
| End-to-end | operator workflows | browser automation and evidence |
| Fault injection | timeout, disconnect, crash, duplicate, stale feed, partial outage | recovery proof and no duplicate exposure |
| Security | threat model, authorization, secrets, dependency, penetration | signed review and remediation |
| Performance | p50/p95/p99, throughput, queue lag, resources | benchmark hardware/config/workload |
| Quant validation | out-of-sample, walk-forward, costs, stress | immutable experiment record |
| Operations | restore, failover, incident and rollback drills | runbook execution evidence |

## 2. Mandatory financial safety tests
- Strategy/AI cannot call broker adapter or access credentials.
- No OMS dispatch without valid authorization and atomic reservation.
- Concurrent reservations never exceed capacity.
- Idempotency same payload returns same operation; different payload is rejected.
- Timeout after broker receives order becomes EMS `SUBMISSION_UNKNOWN` and OMS `EXECUTION_UNCERTAIN`; no blind duplicate. See [canonical OMS/EMS state machines](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md).
- Duplicate/out-of-order broker events do not duplicate immutable `broker_execution_fact` records or position quantity.
- Partial fill/cancel race converges to broker-confirmed state.
- Stale market/account state blocks exposure increase.
- Broker disconnect does not erase positions or account references.
- Emergency suspension blocks new Airbase exposure and does not disable broker account.
- Existing positions remain visible and enter defined monitoring/reconciliation.
- Stop/target changes remain pending until broker confirmation.
- Policy/model/strategy versions are reconstructable.
- Audit tampering is detected.

## 3. Quantitative validation
Backtests include point-in-time data, survivorship controls, bid/ask spread, fees, financing, slippage, latency, rejection, instrument contract multipliers/currencies, sessions, gaps, partial fills, stop gaps, liquidity constraints, train/validation/test separation, walk-forward, parameter sensitivity and multiple-testing controls. Never use tuning data as final performance evidence. A backtest is not proof of live performance.

## 4. Release gates\n\nOrder/attempt state-machine acceptance MUST use the canonical transition tables and test IDs in [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md); broker-specific mappings are verified against the official broker contract and DEMO evidence.
- G0 Architecture: owners, contracts, ADRs and traceability reviewed.
- G1 Foundation: reproducible build, identity, config, audit/outbox, migrations and security baseline.
- G2 Demo discovery: verified selected account, read-only market/account access, capability registry and stream health.
- G3 Demo execution: OMS/EMS, unknown outcome, fills, cancel and reconciliation pass controlled DEMO tests.
- G4 Risk: deterministic policy, atomic reservation, sizing, concurrency and suspension pass.
- G5 Strategy/research: isolation, deterministic replay, realistic costs and out-of-sample validation pass.
- G6 ITME: proposal expiry, reduce/increase authorization, stop semantics and reconstruction pass.
- G7 Operations: security, DR, monitoring, alerting, incident and rollback drills pass.
- G8 Live authorization: broker/regional eligibility, legal/regulatory review, operator approval, explicit live account selection, separate secrets, risk sign-off and all prior evidence approved.

A green documentation workflow is not a release gate. Each gate is an evidence bundle with named reviewer and timestamp.

## 5. SLO measurement
Measure with monotonic clocks at defined boundaries. SRS latency targets remain provisional until load tests. Report p50/p95/p99, error rate, saturation, freshness, queue lag and dropped events. Never label internal routing latency as broker execution latency.

## 6. Production readiness
Signed build provenance; pinned dependencies; secrets vault and rotation drill; least-privilege identities; backup/restore verification; event replay and reconciliation; dashboards and alert ownership; incident escalation; safe-mode and rollback tests; deployed-version runbooks; no unresolved critical/high security or financial correctness issue; all live evidence and approvals attached.


## Broker-specific verification addendum

Use [Broker Testing, Deployment and Operational Readiness Specification](BROKER-TESTING-DEPLOYMENT-SPEC.md) for canonical/broker wire contract layers, API schemas, instrument mapping, REST/WebSocket/order state machines, paper-trading fidelity, Capital.com DEMO integration, reconciliation, failure injection, deployment promotion and LIVE eligibility evidence.
