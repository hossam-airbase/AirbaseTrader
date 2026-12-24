# Architecture Implementation Baseline

**Document ID:** AIRBASE-ARCH-BASE-002  
**Version:** 1.0.0-proposed  
**Status:** Proposed engineering baseline; architecture-owner and security review required  
**Owner:** System Architecture / Security Engineering  
**Last reviewed:** 2026-12-24  
**Authority:** Master Engineering Mandate, SRS, SAD, C4, Component Specs, Deployment and Environments, Threat Model, Event Contracts, Data Architecture and ADRs  
**Scope:** Consolidated implementation guidance for the architecture documentation package.

## 1. Purpose and precedence

This document turns the architecture views into implementation constraints and verification obligations. It complements rather than replaces:

- SAD.md — system-level rationale, planes and invariants.
- C4.md — system context, containers, runtime sequences and deployment boundary.
- DOMAIN-MODEL.md — bounded contexts and aggregate ownership.
- COMPONENT-SPECS.md — component authority, interfaces and forbidden responsibilities.
- DEPLOYMENT-AND-ENVIRONMENTS.md — environment isolation, promotion and runtime deployment.
- TECHNOLOGY.md — candidate stack and benchmark gates.
- ADRs.md — accepted/proposed architectural decisions.
- THREAT-MODEL.md — assets, trust boundaries, threats and security controls.
- EVENT-CONTRACTS.md and DATA-ARCHITECTURE.md — durable integration and storage semantics.

If documents conflict, the invariant with the stronger financial-safety property governs temporarily; record the conflict, block affected implementation and resolve through an ADR. A proposed architecture is not evidence of deployed behavior.

## 2. System boundary and operating modes

Airbase is the authority for its own policies, strategy execution permissions, risk reservations, order orchestration, evidence and operator experience. Capital.com remains authoritative for broker-side account, order, fill, balance and position facts. Airbase must never disable, delete, deactivate, close or otherwise alter the existence/configuration of the operator's Capital.com DEMO or LIVE accounts.

System execution contexts are distinct:
1. Research/backtest: historical data, virtual time and simulated execution; no broker credentials or broker write route.
2. Replay/reconstruction: immutable recorded evidence; no strategy dispatch or broker write route by default.
3. Simulation/paper: real or recorded market data with virtual execution; no real account mutation.
4. DEMO: explicit DEMO credentials, endpoint, identity and storage scope; start with read-only discovery.
5. LIVE: isolated deployment identity and credentials; unavailable until independent release approval and explicit operator authorization.

The environment is a deployment/security boundary, not a user-selectable request parameter. Account selection is explicit, immutable for an active execution session, and independently verified. No fallback between DEMO and LIVE is permitted.

## 3. C4 view registry

The canonical diagrams in C4.md must be maintained as code-reviewed Mermaid sources and registered by stable AIR-DIAG IDs. Eight C4 views and four position lifecycle diagrams are registered in AIRBASE-ARCH-C4-001. The position aggregate states and netting/hedging semantics are owned by AIR-TRD-POSITION-STATE-001; this baseline must not duplicate or redefine them. The following views are mandatory and must remain consistent:

| View | Purpose | Required review trigger |
|---|---|---|
| System context | External actors, broker, data providers and governed AI | New external integration or trust boundary |
| Container | Runtime deployables and durable stores | Service extraction, persistence or transport change |
| Component | Module ownership inside core, OMS, Risk and adapter | Bounded-context/API change |
| Deployment | Runtime placement, network zones and replicas | Infrastructure or environment change |
| Sequence: intent-to-fill | Authorization, reservation, dispatch and broker confirmation | OMS/Risk/adapter change |
| Sequence: reconciliation | Unknown outcome, broker reports and projection repair | Broker state/recovery change |
| Data flow: market-to-decision | Provenance, features, strategy and risk inputs | Market data/feature change |
| Data flow: evidence-to-report | Audit event capture, ledger projections and analytics | Black Box/accounting change |
| Trust boundaries | Identity, egress, secrets and DEMO/LIVE separation | IAM/network/secret change |

A diagram must identify the authority for every state transition. Dashed arrows indicate informational or asynchronous flows, not authority to mutate the target aggregate.

## 4. Component architecture and ownership

### 4.1 Command and control plane

Owns principals, roles, policy versions, trading-mode assignments, missions, strategy deployment approvals and operator interventions. Commands require authenticated actor, authorization scope, expected aggregate version, reason code, correlation ID and idempotency key. Control-plane approval cannot override a Risk Authority denial.

### 4.2 Market intelligence plane

Owns source ingestion, normalization, instrument metadata snapshots, data-quality state, bars, features, regime and opportunity observations. Every datum carries source identity, source timestamp, receive timestamp, normalization version, instrument mapping version, sequence/gap state and quality. Stale or contradictory inputs are explicitly represented and cannot silently become valid.

### 4.3 Strategy and agent plane

Owns immutable strategy artifacts, runtime health and proposed TradeIntent records. Workers execute with bounded CPU, memory, wall-clock and event-rate budgets. Worker identity is scoped to one strategy version, mission, environment and allowed instrument set. Workers cannot access broker credentials, database write credentials, OMS/EMS APIs or risk-policy mutation APIs.

### 4.4 Risk authority

Owns risk policy versions, deterministic decisions, exposure reservations, account/portfolio limits and Airbase emergency restrictions. For exposure-increasing commands, evaluation and reservation must be atomic relative to concurrent requests. Authorization binds the canonical request digest, account reference, environment, instrument, side, quantity, order constraints, strategy/mission, policy version, reservation ID, expiry and approver context where required.

Risk denial, missing data, stale broker state, reservation-store failure or policy ambiguity blocks new exposure. A reduction may be allowed only under explicit reduction policy and verified broker capability; it is not an unbounded bypass.

### 4.5 OMS, EMS and broker adapter

OMS owns canonical order intent, internal order state, idempotency and authorization binding. EMS owns dispatch attempts and normalized execution reports. The broker adapter owns protocol mapping, authentication, rate limits, raw broker evidence and capability verification. Only the adapter has broker credentials and broker network egress.

An order acknowledgement is not a fill. A cancel request is not a cancellation. A close request is not a flat position. Unknown submission outcome enters SUBMISSION_UNKNOWN and must be reconciled before retry. No exactly-once guarantee is claimed across the broker boundary.

### 4.6 Position, accounting and evidence

Position projections derive from broker-confirmed executions and reconciled snapshots. Portfolio Accounting owns financial postings and P&L. Black Box correlates evidence and reconstructs missions but is not a second accounting ledger or execution authority. Analytics consumes versioned projections and must label estimates separately from broker-confirmed facts.

### 4.7 Operator interface, AI and notifications

UI/API/BFF may request commands but cannot bypass domain authorization. AI receives permission-filtered context and narrow recommendation tools; AI output is untrusted even when schema-valid. Notification delivery is asynchronous and never authorizes, dispatches, cancels or changes risk. UI and notification labels must distinguish signal, intent, approval, order request, broker acknowledgement, fill and reconciled position.

## 5. Canonical end-to-end data flows

### 5.1 Market observation to risk decision

~~~mermaid
flowchart LR
  SRC[Market source] --> ING[Ingress and adapter]
  ING --> NORM[Normalization and instrument mapping]
  NORM --> QUAL[Quality and freshness gate]
  QUAL --> BAR[Bars and feature pipeline]
  BAR --> SNAP[Immutable decision snapshot]
  SNAP --> STRAT[Isolated strategy worker]
  STRAT --> INTENT[TradeIntent Gateway]
  INTENT --> RISK[Risk Authority]
  RISK --> DECISION[Decision plus reservation]
  RISK --> AUDIT[Append-only evidence]
~~~

The decision snapshot must be immutable and addressable by digest. It contains all state-affecting market, account, instrument, feature and policy versions used by the decision. If required source data is missing, the decision is rejected or marked non-executable.

### 5.2 Authorized order to broker-confirmed position

~~~mermaid
sequenceDiagram
  participant R as Risk Authority
  participant O as OMS
  participant X as Outbox
  participant E as EMS/Adapter
  participant B as Broker
  participant C as Reconciler
  participant P as Position Projection
  R->>O: Authorization + reservation + request digest
  O->>O: Persist order intent and idempotency key
  O->>X: Commit dispatch event in same transaction
  X->>E: Deliver dispatch request
  E->>B: Submit once
  alt Definitive response
    B-->>E: Acknowledgement or rejection
  else Timeout or connection loss
    E->>O: Mark SUBMISSION_UNKNOWN
    E->>C: Reconcile before any retry
    C->>B: Query orders, executions and positions
    B-->>C: Broker evidence
    C->>O: Reconciled classification
  end
  B-->>E: Confirmed execution reports
  E->>P: Normalized broker facts
  P->>P: Rebuild/version position projection
~~~

No internal transaction spans the external broker. Outbox delivery is at-least-once; consumers deduplicate. Broker-side client-order-id semantics and idempotency guarantees are capability-specific and must be verified: VERIFY_AGAINST_BROKER_SPEC.

### 5.3 Emergency restriction

~~~mermaid
flowchart TD
  TRIG[Operator or policy trigger] --> AUTH[Authenticate and authorize scope]
  AUTH --> LOCK[Atomically restrict new Airbase exposure]
  LOCK --> DENY[Reject new intents and dispatch]
  LOCK --> EXIST[Preserve existing orders and positions]
  EXIST --> PLAN[Apply explicit existing-position disposition policy]
  PLAN --> RECON[Broker confirmation and reconciliation]
  DENY --> AUD[Audit, notify and monitor]
  RECON --> AUD
  AUD --> CLEAR[Separately authorized re-enable]
~~~

Emergency actions affect Airbase authorization only. They must not call broker account disable/close/deactivate APIs, delete account references, erase credentials or conceal open positions. Existing exposure remains visible and managed under the configured incident policy. Re-enable requires a distinct authenticated action, fresh reconciliation and explicit policy checks.

## 6. Event-driven architecture requirements

- Domain commands express requests; domain events express facts that have occurred.
- Events use a versioned envelope with event ID, type, schema version, aggregate ID/version, producer, occurred/recorded timestamps, environment, correlation/causation IDs and payload digest.
- Event ordering is guaranteed only within a documented aggregate/partition key. Consumers must tolerate duplicates, delayed delivery and replay.
- Use transactional outbox for state-change publication and inbox/deduplication for consumers.
- Dead-letter events retain original envelope, failure classification and replay authorization; they are not silently discarded.
- Schema evolution is additive by default. Breaking changes require explicit version migration, compatibility tests and consumer rollout plan.
- High-rate market data may be sampled only when the data contract/license permits it; sampling, gaps and source quality must remain observable.
- Execution, risk, permission and audit events are not lossy telemetry and cannot be dropped under backpressure.
- Notification, analytics and UI projections must not synchronously block the order dispatch path.
- Replay is read-only by default. Replayed events cannot cause broker side effects without a separate explicit replay-to-sandbox authorization.

## 7. Deployment and infrastructure architecture

### 7.1 Logical zones

~~~mermaid
flowchart TB
  subgraph Edge[Public edge zone]
    CLIENT[Browser and mobile clients]
    WAF[WAF / edge rate controls]
  end
  subgraph APP[Private application zone]
    API[API Gateway / BFF]
    CTRL[Control plane]
    CORE[Domain core and Risk Authority]
    OMS[OMS]
    ADAPTER[EMS and broker adapter]
    WORKERS[Strategy and AI sandboxes]
  end
  subgraph DATA[Restricted data zone]
    PG[(Transactional database)]
    BUS[(Outbox and durable event transport)]
    AUD[(Append-only audit/object store)]
    VAULT[Secrets and key management]
    OBS[Telemetry platform]
  end
  CLIENT --> WAF --> API
  API --> CTRL
  API --> CORE
  CTRL --> CORE
  WORKERS -->|Typed intent only| CORE
  CORE --> OMS --> ADAPTER
  CORE --> PG
  CORE --> BUS --> AUD
  ADAPTER --> VAULT
  CORE --> OBS
  ADAPTER --> OBS
~~~

This is a logical topology, not a selected cloud provider or a deployment claim. Hosting provider, region, availability zones, managed services, private connectivity and regulatory data residency remain open until threat analysis, cost model, broker connectivity tests and ADR approval are complete.

### 7.2 Runtime placement

| Workload | Placement | Scaling model | Isolation requirement |
|---|---|---|---|
| UI/API edge | Public edge plus private BFF | Horizontal, stateless | WAF, authentication, request limits |
| Control plane | Private application zone | Replicas with leader/optimistic concurrency as required | Human/service IAM and audit |
| Risk Authority | Private application zone | Scale only with atomic reservation design | Dedicated DB role and narrow OMS interface |
| OMS/EMS/adapter | Private egress-restricted zone | Partition by broker/account only after consistency review | Adapter-only credentials and broker allowlist |
| Strategy workers | Sandboxed worker pool | Per-worker quotas and bounded autoscaling | No broker route or secret access |
| Market data | Isolated ingress/stream workers | Partition by source/instrument | Read-only external access |
| Database/event transport | Restricted data zone | HA after measured need | Encryption, backup, restore, network ACL |
| Audit/object store | Separate restricted storage | Retention and ingest-based | Append-only writer, independent admin boundary |
| Observability | Separate telemetry boundary | Bounded cardinality and retention | Redaction and access audit |

### 7.3 Network policy

Default-deny ingress and egress. Public clients reach only the edge/API. Strategy and AI workers reach only approved read models and the typed intent gateway. Only the broker adapter can resolve broker endpoints and read the relevant secret reference. Risk and OMS communicate over authenticated internal interfaces. Databases, event transport, object stores and secrets are not internet-facing.

Required negative tests prove:
- strategy worker cannot reach broker endpoints, OMS, EMS, secret vault or database write ports;
- AI tools cannot obtain credentials or call execution APIs;
- research/replay cannot resolve LIVE secrets or routes;
- DEMO identity cannot use LIVE endpoint and vice versa;
- UI cannot directly mutate broker state;
- emergency restriction cannot invoke broker-account lifecycle operations.

### 7.4 Environment separation

Each environment has distinct deployment identity, secret namespace, network policy, data namespace, telemetry labels, signing policy and release gate. LIVE credentials are absent from local, CI, research, replay and DEMO workloads. No runtime environment variable or API field may silently switch an already-running adapter between DEMO and LIVE.

## 8. Service dependency map

~~~mermaid
flowchart TD
  IAM[IAM and Policy] --> CTRL[Command and Mission]
  IAM --> RISK[Risk Authority]
  MARKET[Market Data and Instrument Catalog] --> FEATURES[Feature and Intelligence]
  FEATURES --> STRATEGY[Strategy Runtime]
  CTRL --> STRATEGY
  STRATEGY --> GATE[Trade Intent Gateway]
  GATE --> RISK
  RISK --> OMS[OMS]
  OMS --> EMS[EMS]
  EMS --> BROKER[Broker Adapter]
  BROKER --> RECON[Reconciliation]
  RECON --> POS[Position Projection]
  POS --> ITME[ITME Proposal]
  ITME --> RISK
  OMS --> AUDIT[Black Box]
  BROKER --> AUDIT
  RISK --> AUDIT
  POS --> ACCOUNT[Portfolio Accounting]
  ACCOUNT --> ANALYTICS[Analytics]
  AUDIT --> ANALYTICS
  ALL[Domain events] --> NOTIFY[Notification Service]
~~~

Dependency rules:
- No circular synchronous service dependency.
- Strategy -> intent gateway is the only strategy write path.
- ITME -> management proposal -> Risk -> OMS is the only management execution path.
- OMS -> EMS -> adapter is the only broker order path.
- Broker reconciliation is the only authority that resolves broker/internal discrepancies.
- Analytics and Black Box are downstream consumers, not command authorities.
- UI/API is never a source of financial truth.
- Cross-context database writes are prohibited; use owner APIs/events.

## 9. Non-functional requirements and provisional SLOs

Targets below are initial engineering budgets, not measured production claims. Benchmark them on the declared reference workload and revise through ADR before production acceptance.

| ID | Attribute | Initial target / requirement | Measurement and failure behavior |
|---|---|---|---|
| NFR-ARCH-001 | Risk safety | 100% of exposure-increasing dispatches carry valid, unexpired authorization and reservation | OMS/EMS reject missing, mismatched, expired or reused authorization; property and negative tests |
| NFR-ARCH-002 | Account preservation | Zero Airbase code paths that disable, delete, deactivate or close broker accounts | Static/API surface scan, integration tests and incident tabletop |
| NFR-ARCH-003 | Environment isolation | Zero successful cross-environment secret or broker-route access | Network and IAM negative tests in CI and deployment validation |
| NFR-ARCH-004 | Audit durability | No acknowledged critical decision/order/risk event lost after process crash | Transactional outbox fault injection, restore and replay verification |
| NFR-ARCH-005 | Execution correctness | No blind retry after ambiguous broker submit; no fill inferred from acknowledgement | State-machine and broker contract tests |
| NFR-ARCH-006 | Determinism | Identical versioned replay input produces identical deterministic domain outputs | Golden replay fixture and event digest comparison |
| NFR-ARCH-007 | Availability | Control-plane monthly availability target 99.9%, excluding external broker/network | SLI from successful authenticated requests; publish dependency outages separately |
| NFR-ARCH-008 | Recovery | RPO/RTO set only after hosting and data-tier selection; broker reconciliation gates new exposure | Restore drill and post-reconnect convergence measurement |
| NFR-ARCH-009 | Latency | Local UI feedback p95 <=200 ms; internal risk-decision p99 <=20 ms under a declared baseline workload | Stage-specific benchmark; broker round-trip and execution confirmation excluded; see PERF-001–023 |
| NFR-ARCH-010 | Throughput | Sustain 3x measured expected peak event rate without losing critical events | Replay benchmark; bounded queues and backpressure |
| NFR-ARCH-011 | Security | MFA/step-up for account selection, policy mutation and LIVE release; least-privilege service identities | Authorization matrix, penetration test and audit evidence |
| NFR-ARCH-012 | Observability | 100% of material order/risk transitions correlated across intent, reservation, order, broker and position | Trace/log correlation tests; secrets and full account identifiers redacted |
| NFR-ARCH-013 | Modifiability | Versioned API/event schemas with compatibility tests and documented deprecation window | Consumer contract CI |
| NFR-ARCH-014 | Portability | Build and test reproducibly from a clean checkout using pinned toolchains | Reproducible build CI and artifact provenance |
| NFR-ARCH-015 | Resource isolation | Per-worker CPU, memory, file, process and event-rate limits; runaway worker quarantined | Chaos/resource exhaustion tests |
| NFR-ARCH-016 | Accessibility | Core operator workflows keyboard accessible and meet WCAG 2.2 AA target | Automated plus manual accessibility review |
| NFR-ARCH-017 | Data quality | Missing, stale, out-of-order and contradictory data explicitly represented | Fault fixtures; no new exposure from invalid critical snapshots |
| NFR-ARCH-018 | Maintainability | Every critical component has owner, runbook, health contract and recovery test | Release readiness checklist |

### 9.1 SLO measurement rules

Detailed stage boundaries, provisional budgets, benchmark profiles, broker-aware latency separation, overload behavior and recovery acceptance are specified in [Performance, Latency, Throughput and Reliability](../quality/PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md).

- SLO clocks use monotonic time for durations and UTC for event correlation.
- Define numerator, denominator, exclusions, aggregation window and alert threshold before claiming compliance.
- Broker availability, external market-data availability and internet reachability are separate dependency SLIs.
- A service may be available while trading is safely blocked; do not count a fail-closed trading restriction as successful execution availability.
- Latency must distinguish ingress, queue wait, compute, persistence, broker round-trip and confirmation.
- p99 targets require a workload profile: active strategies, symbols, event rates, concurrent intents, order rates and data payload size.
- RPO/RTO cannot be declared until database, event transport, object storage, region and backup design are selected.

## 10. Failure containment and degradation policy

| Failure | Required degraded behavior | Recovery proof |
|---|---|---|
| Market feed gap/stale snapshot | Mark affected scope stale; block new exposure; resubscribe and backfill | Sequence continuity and fresh snapshot |
| Risk store unavailable | Deny new exposure; preserve read access and open-position monitoring where safe | Reservation consistency and concurrency test |
| Outbox/event transport unavailable | Persist critical state/outbox transaction; stop new exposure if durable audit guarantee cannot be met | Redelivery, deduplication and replay |
| Broker timeout after submit | SUBMISSION_UNKNOWN; no blind retry; reconcile | Broker evidence resolves accepted/rejected/unknown |
| Broker stream disconnected | Preserve last-known state as stale; REST reconciliation under quota policy | Open orders, fills and positions converge |
| Database primary loss | Fail closed for new exposure; recover from tested backup/replica | PITR and integrity verification |
| Strategy worker crash | Quarantine worker; keep central position management alive | Restart from approved immutable artifact |
| AI provider outage | Disable AI recommendations; deterministic controls continue | No safety dependency on model availability |
| Notification outage | Persist inbox/outbox; execution/risk unaffected; expose delivery failure | Delivery recovery and dedupe |
| Audit integrity failure | Block new exposure; preserve broker account and positions; incident response | Independent checkpoint and backup verification |
| Operator identity compromise | Revoke Airbase grants and suspend new exposure; do not alter broker account lifecycle | Identity recovery, key rotation and review |

## 11. Architecture decision governance

Every material architecture decision must include:
- Context and business/financial risk.
- Decision drivers and alternatives.
- Decision, status and accountable owner.
- Security, privacy, licensing and operational consequences.
- Failure modes and rollback/compensation.
- Benchmark/test evidence required.
- Affected requirements, components, contracts, deployment views and runbooks.
- Review date and supersession link.

No technology choice is accepted solely because it appears in a reference engine. New service extraction requires measured need, independent failure boundary, explicit data ownership, operational owner, SLO and deployment/runbook cost.

## 12. Architecture verification gates

Before an architecture epic is accepted:
1. All C4 views reflect the proposed implementation and trust boundaries.
2. Every component has one authoritative write owner and forbidden-responsibility list.
3. Every cross-component command/event has a versioned contract and compatibility test.
4. Every money/exposure state transition has deterministic tests and broker-evidence semantics.
5. Every environment boundary has positive and negative identity/network tests.
6. Critical paths have metrics, traces, alerts and runbooks.
7. Recovery, replay, backup and reconciliation have fault-injection evidence.
8. NFR targets have reproducible workload definitions and measurement reports.
9. ADRs are accepted or explicitly remain proposed with a blocked decision recorded.
10. Exact commit, CI run, artifact digest and review evidence are recorded.

## 13. Implementation sequencing

1. E0/E1: repository governance, domain model, clock, event envelope and deterministic state machines.
2. E2: transactional persistence, outbox/inbox, append-only audit and replay.
3. E3: IAM, policy, secret isolation and environment identity.
4. E4: deterministic Risk Authority and atomic reservation.
5. E5: read-only Capital.com discovery and capability evidence.
6. E6: OMS/EMS, broker adapter write path and reconciliation.
7. E7: position projection, accounting and ITME.
8. E8/E9: strategy SDK, sandbox, fleet and mission control.
9. E10/E11: simulation, analytics, workstation and AI governance.
10. E12: DEMO soak, security, recovery and operational evidence.
11. E13: independent LIVE release gate; no automation may self-authorize.

The existing roadmap remains the delivery authority; this sequence does not authorize live trading.

## 14. Open decisions and verification markers

- Cloud provider, region, availability zones, network topology and data residency: OPEN; ADR required.
- PostgreSQL HA, event transport, object storage, KMS/HSM and telemetry vendors: OPEN; benchmark and threat review required.
- Rust/Python boundary and control-plane language: proposed direction only; benchmark and FFI safety spike required.
- Capital.com rate-limit principal, order idempotency, order types, stop/guaranteed-stop behavior, netting/hedging and reconciliation semantics: VERIFY_AGAINST_BROKER_SPEC.
- Legal/regulatory, tax, data licensing and retention requirements: jurisdiction-specific professional review required.
- All numeric SLOs are provisional until benchmarked; no HFT or guaranteed execution latency is claimed.

## 15. Definition of done

This baseline is implementation-ready only when each referenced contract, diagram and requirement has a named owner; the NFRs are registered in the SRS; traceability maps each requirement to tests and operational evidence; architecture reviews approve the trust boundaries; and implementation PRs demonstrate the gates above. This document alone does not establish that any component is implemented, tested, integrated, operational or production-approved.
