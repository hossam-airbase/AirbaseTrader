# Deployment Architecture and Environment Isolation

**Document ID:** AIRBASE-ARCH-DEPLOY-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed deployment architecture; provider and physical topology not selected  
**Owner:** Platform Architecture / Security  
**Last reviewed:** 2026-12-24

**Status:** Proposed; hosting provider and physical topology remain unselected.

## 1. Principles

Separate research, replay, simulation, DEMO and LIVE execution trust domains. Start with a modular backend and isolated adapter/worker processes. Extract services only when measured load, resilience or team boundaries justify it. A deployment environment is not a broker account; environment teardown must never alter broker-account existence. Deploy immutable, versioned artifacts with observable and reversible promotion.

## 2. Runtime topology

| Runtime unit | Responsibility | Network permissions | Failure boundary |
|---|---|---|---|
| Workstation/mobile | UI, charts and workspace | API/BFF only | No financial authority |
| API/BFF | Authentication, validation and UI composition | Core APIs | Stateless where practical |
| Command/control | Identity references, policy, missions, configuration | Database and internal APIs | Must not erase trading state |
| Engine core | Domain state machines, clock, event processing | Persistence and event interfaces | Deterministic restore/replay |
| Risk authority | Policy evaluation and atomic reservation | Transactional risk store, narrow OMS channel | Fail closed for new exposure |
| OMS/EMS | Order lifecycle and dispatch | Private broker adapter interface | Ambiguous outcome enters reconciliation |
| Broker adapter | Authentication, protocol and stream | Broker endpoints only | Per-account circuit breaker |
| Market-data ingress | Normalize, validate and distribute data | Approved data endpoints | Gap/stale propagation |
| Strategy workers | Generate typed TradeIntent | Market snapshots and intent gateway only | Sandboxed per worker |
| ITME | Evaluate positions and propose management | Read models and proposal API | Cannot dispatch |
| AI gateway | Model/context/tool governance | Approved internal APIs only | No direct execution |
| Persistence | Transactional state, outbox/inbox and audit | Private network | Backup/restore and integrity checks |
| Observability | Metrics, traces, logs and alerts | Read-only telemetry | Independent alert path where possible |

## 3. Environment matrix

| Environment | Credentials | Connectivity | Allowed | Forbidden |
|---|---|---|---|---|
| Local | Synthetic | Mock adapter | Development | Real broker secrets |
| CI | Ephemeral synthetic | Mock/recorded fixtures | Tests, scans, builds | Real account access |
| Research/backtest | Dataset-scoped | No broker execution route | Historical analysis | Broker mutations/live credentials |
| Replay/restore | Recorded snapshots | No broker execution route | Reconstruction | Strategy dispatch |
| DEMO | Explicit demo secret reference | Verified demo endpoint | Read-only discovery first; later mutations only by separate approval | LIVE fallback |
| LIVE | Explicit live secret reference | Verified live endpoint | Approved operations only after production gate | Default activation or AI-granted access |

DEMO and LIVE require separate secrets, service identities, endpoint allowlists, storage namespaces or equivalent hard isolation, encryption controls, telemetry labels and operator confirmation. A request field alone is not sufficient isolation.

## 4. Promotion pipeline

1. Build from protected commit with pinned toolchain and locked dependencies.
2. Run formatting, lint, static analysis, unit, property, contract and security checks.
3. Produce immutable artifact digest, SBOM and build provenance.
4. Deploy to isolated test environment.
5. Run integration, fault, restore and performance tests.
6. Apply backward-compatible migrations with tested rollback/compensation.
7. Promote the same artifact digest; do not rebuild different bits for higher environments.
8. DEMO promotion requires explicit account selection and capability evidence.
9. LIVE promotion requires independent approval and a separate operator action.

## 5. Network and identity

Default-deny between runtime units. Only broker adapter may reach broker endpoints. Strategy and AI workers cannot reach broker networks or secret stores. EMS validates authorization bound to order digest, account, environment, policy version, expiry and reservation. Human step-up authentication is required for account selection, permission changes and LIVE approvals. CI identities are short-lived and narrowly scoped. Break-glass access is time-limited, attributable and reviewed.

## 6. Availability and recovery

Scale stateless API/UI separately from stateful risk, OMS and adapters. Preserve single-writer or serializable invariants for reservations and aggregate transitions. Broker recovery requires session restoration, resubscription, stream-gap detection, fresh snapshots and reconciliation before new exposure resumes. Backpressure must be explicit; never silently drop order, fill, risk or audit events. Define RPO/RTO from impact analysis and verify by restore drills; do not invent targets before hosting/workload selection. Cache is disposable and never the only financial record.

## 7. Acceptance

- [ ] Actual deployment diagram matches running topology.
- [ ] Health/readiness, graceful shutdown and dependency failure semantics exist.
- [ ] Network tests prove strategy/AI-to-broker denial.
- [ ] DEMO/LIVE isolation has negative tests.
- [ ] Artifacts are reproducible, immutable and traceable.
- [ ] Migration rollback/compensation is tested.
- [ ] Backup restore and audit verification are demonstrated.
- [ ] Broker outage and stream-gap recovery are exercised.
- [ ] Runbooks match deployed release.


## Capital.com adapter configuration contract

The normative `CAP_ENV` and `CAP_ALLOW_TRADING` semantics, safe defaults, environment-specific deployment profiles, LIVE activation record and effective-permission conjunction are specified in [Broker Testing, Deployment and Operational Readiness](../quality/BROKER-TESTING-DEPLOYMENT-SPEC.md). `CAP_ENV` is immutable per adapter deployment; DEMO and LIVE are never fallback targets. `CAP_ALLOW_TRADING=true` is necessary but insufficient and must never be committed as active production configuration. Environment teardown must not change broker-account existence or configuration.
