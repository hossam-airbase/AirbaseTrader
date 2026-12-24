# Verification, Validation and Release Strategy

**Document ID:** AIR-QA-001  
**Version:** 1.3.0-proposed
**Status:** Proposed quality baseline.  
**Owner:** Quality Engineering / Risk Validation  
**Last reviewed:** 2026-12-24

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

## 4. Release gates\n\nOrder/attempt state-machine acceptance MUST use the canonical transition tables and test IDs in [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md); position/account-mode acceptance MUST use [AIR-TRD-POSITION-STATE-001](../trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md). Broker-specific mappings are verified against the official broker contract and DEMO evidence. For Capital.com, unsupported partial-close requests must be rejected without issuing a full close.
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


## 7. Critical failure-injection acceptance matrix

The order/attempt state expectations are owned by [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md). The following scenarios are mandatory release evidence, not merely test ideas.

| Test ID | Injected scenario | Required safe behavior | Minimum evidence |
|---|---|---|---|
| SYS-FAIL-001 | Broker disconnect during order submission | EMS enters `SUBMISSION_UNKNOWN`; OMS enters `EXECUTION_UNCERTAIN`; no resend before authoritative reconciliation | Broker request trace, attempt history, reconciliation proof, no duplicate order |
| SYS-FAIL-002 | Duplicate execution messages | One immutable broker execution fact and one accounting effect per broker execution identity | Duplicate delivery trace, inbox record, ledger tie-out |
| SYS-FAIL-003 | Delayed broker acknowledgement | Remain pending confirmation; do not claim working/fill without evidence | Delayed response schedule and UI/API state assertions |
| SYS-FAIL-004 | Partial fills and cancel/fill race | Cumulative fill derives from unique confirmed facts; remaining quantity reconciles before cancellation/reservation release | Fill/cancel event trace, broker snapshot, risk reservation history |
| SYS-FAIL-005 | Market-data interruption or stale quote | Block new exposure-increasing authorization; preserve existing position visibility | Feed fault, freshness metrics, negative authorization test |
| SYS-FAIL-006 | Incorrect/stale position state | Reconciliation discrepancy; do not claim flat or release exposure based on local projection | Broker snapshot, discrepancy record, projection rebuild |
| SYS-FAIL-007 | Concurrent strategy orders contend for capacity | Atomic Risk Authority reservations prevent aggregate limit breach | Deterministic concurrent schedule, reservation ledger and invariant proof |
| SYS-FAIL-008 | Risk limit breach during active operation | Deny new exposure; apply approved risk-reduction policy; preserve broker account | Risk decision, denied dispatch, account-preservation audit |
| SYS-FAIL-009 | Strategy process crash or quarantine | Revoke strategy grant, stop new intents, retain/reconcile outstanding orders and positions | Worker crash trace, grant revocation, OMS/EMS reconciliation |
| SYS-FAIL-010 | AI service unavailable or tool failure | Trading safety remains deterministic; no AI fallback grants execution authority | Tool denial/unavailable trace and risk decision |
| SYS-FAIL-011 | Emergency suspension path failure | Independent control path blocks new Airbase exposure; existing positions remain visible and reconciled; broker accounts remain intact | Failure injection, control-plane evidence, account-preservation check |
| SYS-FAIL-012 | Infrastructure outage and recovery | Restore durable state, verify checksums, rebuild projections and reconcile broker before new dispatch | Restore report, replay manifest, reconciliation report and gate sign-off |

## 8. Phase C implementation entry gate

**Current repository evidence (reviewed branch snapshot 2026-12-24):** 143 tracked files comprise 130 documentation files, 4 scripts and 5 GitHub configuration/template files. There are no tracked runtime source, test-suite, physical database migration, OpenAPI or event JSON Schema directories.

Accordingly, Phase C production validation is **BLOCKED**. Documentation and repository-policy CI can run, but unit/integration/contract/E2E runtime tests, deterministic simulation, broker DEMO execution, paper trading, failure recovery drills, security testing and performance qualification cannot be honestly claimed without the corresponding executable implementation and test harness.

Phase C may begin only when:
1. Runtime engine, service boundaries, adapter, persistence and UI implementation exist at a reviewable commit.
2. The canonical PostgreSQL migration root and migration runner are implemented with clean-install/upgrade/restore tests.
3. Approved OpenAPI and event JSON Schema/AsyncAPI contracts exist and are generated/validated in CI.
4. Deterministic simulator, fixed dataset manifests, virtual clock, seeded scheduler, cost/slippage model and reproducible runner exist.
5. Capital.com DEMO adapter tests use verified official specification revision and explicit DEMO account/instrument scope.
6. Paper-trading evidence binds exact code/config/schema/strategy digests, market-data manifest, seed/clock, cost model, broker environment, account reference, run IDs, order/fill/reconciliation records and reviewer.
7. Independent engineering, risk, security and operations reviewers approve the applicable gates.

No paper-trading or DEMO success may be represented as LIVE proof. No real-capital autonomous deployment is authorized by documentation or CI success.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.3.0-proposed | 2026-12-24 | Adds canonical position lifecycle acceptance and broker-specific partial-close rejection criteria. |
