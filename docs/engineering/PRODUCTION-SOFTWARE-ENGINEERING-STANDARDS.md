# Production Software Engineering Standards

**Document ID:** AIRBASE-ENG-STD-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed engineering standard; adoption and implementation evidence pending  
**Owner:** Platform Architecture / Engineering Governance  
**Last reviewed:** 2026-12-24  **Applies to:** All Airbase services, libraries, workers, adapters, clients, infrastructure code, tests, build pipelines and AI-generated contributions

## 1. Purpose and authority

This standard converts the production software engineering mandate into verifiable requirements and work-item acceptance criteria. It applies to new code, modifications, migrations, generated code, infrastructure and third-party components.

This document is subordinate to the system safety invariants, approved architecture, domain ownership, API/event/schema contracts, security policy and release gates. A local implementation convenience cannot override a higher-level contract. Conflicts require documented impact analysis and an Architecture Decision Record (ADR) before implementation.

A specification is not implementation evidence. Claims must distinguish **Specified**, **Implemented**, **Tested**, **Integrated**, **Operational** and **Production-approved**, and must reference exact commits, artifacts and test evidence.

## 2. Non-negotiable engineering invariants

1. **Capital.com account preservation:** Airbase must never disable, delete, deactivate, close or modify the existence/configuration of the operator's Capital.com DEMO or LIVE accounts. Platform suspension may restrict Airbase-originated trading authorization only; it must preserve broker account existence/configuration, visibility of existing positions and reconciliation.
2. **Financial authority:** Strategies, UI clients, AI agents, caches and analytics are not execution or risk authorities. Exposure-increasing commands pass server-side IAM, deterministic Risk Authority, atomic reservation and EMS revalidation.
3. **Execution truth:** Local acceptance, broker acknowledgement, partial fill, fill, rejection, cancellation and unknown outcome are distinct states. A timeout or ambiguous response is not evidence of failure or success; reconcile before retry.
4. **Environment isolation:** DEMO and LIVE credentials, configuration, data, caches, queues, telemetry scopes, permissions and execution paths must be isolated and visibly identified.
5. **No hidden coupling:** Each stateful aggregate and data set has one authoritative owner. Cross-domain access uses versioned contracts or explicitly approved read models, not unauthorized database writes.
6. **Evidence preservation:** Material financial and privileged transitions are attributable, correlated and durably evidenced. Rollback must not erase audit evidence or mutate broker account lifecycle.
7. **Least privilege:** Only the broker adapter receives broker credentials and required broker network egress. Strategy/AI workers and frontend clients do not receive them.
8. **Fail safely:** Stale or unknown account, market, risk, authorization or execution state blocks new exposure. Existing-position monitoring, protection visibility and reconciliation remain available where technically possible.

## 3. Required codebase qualities

Every production-bound component shall be:

- **Modular:** cohesive bounded contexts, explicit interfaces, low coupling and controlled dependency direction.
- **Maintainable:** readable code, consistent conventions, small reviewable changes, ownership and actionable documentation.
- **Strongly typed where applicable:** explicit domain types, validated boundaries, exhaustive state handling and no unbounded use of dynamic or untyped payloads in critical paths.
- **Secure by design:** threat-modelled trust boundaries, least privilege, safe defaults, validated inputs, secret hygiene and supply-chain controls.
- **Testable:** deterministic seams, injected clocks/randomness/I/O, isolated dependencies and testable failure states.
- **Observable:** structured logs, metrics, traces, health/readiness, correlation and actionable alerts without leaking secrets.
- **Version-controlled:** reviewed commits, immutable release artifacts, reproducible builds and traceable configuration/schema versions.
- **Documented:** purpose, ownership, contracts, invariants, failure modes, runbooks and ADRs kept aligned with code.
- **Performance-conscious:** measured against named workloads and budgets; no unsupported latency or throughput claims.
- **Fault-tolerant:** bounded queues, timeouts, cancellation, retries with idempotency, backpressure, recovery and explicit unknown states.
- **Architecture-conformant:** consistent with approved domain boundaries, state ownership, security policy and API/event/schema contracts.

A quality is not satisfied by a framework, language or design pattern alone; acceptance requires tests or operational evidence appropriate to its risk.

## 4. Architecture and implementation rules

### 4.1 Modular design and domain boundaries

- Model domain concepts explicitly; use value objects for money, price, quantity, currency, instrument identity, account scope, authorization and lifecycle state.
- Keep domain logic independent of transport, persistence, UI frameworks and broker SDKs.
- Use dependency inversion at external boundaries. Broker-specific semantics terminate in the adapter and map to versioned canonical contracts.
- Separate command authority from query/read models. CQRS or event sourcing may be used where they solve measured requirements; they are not mandatory by fashion.
- Use a modular monolith or a small number of well-bounded deployables until independent scaling, fault isolation, security or team ownership justifies service extraction.
- Avoid shared mutable state across workers. Define ownership, consistency, lifecycle and recovery for every cache and projection.
- Do not introduce distributed transactions across broker I/O. Persist intent/dispatch evidence transactionally, perform external I/O outside database transactions, then reconcile outcomes.

### 4.2 Types and data correctness

- Use exact decimal/fixed-point or integer-scaled representations for financial values; binary floating point is not authoritative for money, price, quantity, P&L, margin or risk limits.
- Validate and normalize all untrusted input at boundaries. Internal types must encode units, currency, precision, environment and relevant lifecycle states.
- Represent state machines as explicit tagged/enum states; reject impossible transitions and make unknown/pending states first-class.
- Use schema validation and compatibility policy for REST, WebSocket, event, persistence and inter-service messages.
- Avoid unsafe casts, silent coercion, nullable ambiguity and generic dictionaries in critical financial contracts.
- Generated clients and code must be reproducible from versioned source schemas; generated output is not a substitute for schema review.

### 4.3 Concurrency and asynchronous work

- Define cancellation, deadlines, queue capacity, backpressure, ordering, deduplication and shutdown behavior for every asynchronous boundary.
- Use bounded queues and bounded retry budgets. Retry only operations proven idempotent or protected by a stable idempotency key and payload digest.
- Protect portfolio/risk reservations with atomic concurrency control and explicit invariant tests.
- Do not hold database locks/transactions while waiting for broker, model-provider or user interaction.
- Treat task cancellation, process crash, network partition and partial completion as normal fault cases with recovery contracts.

## 5. Security and software supply chain

Every change shall undergo risk-proportionate review covering authentication, authorization, object/account/environment scoping, input validation, output encoding, secrets, data minimization, logging, network egress and abuse cases.

Minimum controls:
- deny-by-default IAM; server-side authorization on every command, query, stream and object reference;
- secrets from an approved secret manager or protected runtime injection; never commit or log credentials, tokens, signing material or sensitive account data;
- dependency pinning/lockfiles, provenance, SBOM generation, license inventory and vulnerability disposition;
- static analysis, secret scanning, dependency scanning and supported memory/undefined-behavior checks;
- signed, immutable build artifacts and promotion of the same artifact across environments with separately scoped configuration;
- review of deserialization, plugin loading, FFI/unsafe code, subprocesses, filesystem access and outbound network access;
- documented threat-model changes for new trust boundaries, privileges, data classes or external integrations.

Critical/high findings must be resolved or have a formally approved, time-bounded exception with compensating controls before release. An exception cannot waive account-preservation or financial-authority invariants.

## 6. Testing and verification standard

Testing depth must reflect financial and security impact. The minimum test portfolio is:

| Test level | Required evidence |
|---|---|
| Unit | Domain rules, calculations, validation, transition guards, error mapping and deterministic behavior |
| Property/fuzz | Decimal/rounding invariants, state-machine transitions, parser boundaries, idempotency and malformed inputs |
| Contract | API/event/schema compatibility, generated clients, broker adapter fixtures and consumer/provider agreement |
| Integration | Persistence, outbox/inbox, IAM, risk reservation, adapter, cache and stream interactions |
| End-to-end | Operator journeys, environment/account isolation, permission denial and critical state visibility |
| Fault injection | Timeout, crash, duplicate/out-of-order event, stale data, broker ambiguity, rate limit, queue saturation and recovery |
| Performance | Versioned workload, dataset, hardware/runtime, concurrency, warm/cold state and p50/p95/p99/max measurements |
| Security | SAST, dependency/secret scans, authorization-negative tests, threat-model validation and penetration testing where risk warrants |

Tests must be deterministic where feasible and retain seed, fixtures, tool versions and environment metadata. Financial workflows require replayable evidence and explicit invariants. A green unit-test suite alone is insufficient for production approval.

No test may perform unintended broker mutations. Read-only discovery tests must assert zero mutation requests. DEMO and LIVE tests must be isolated, explicitly authorized and use approved test fixtures/accounts. No test, migration, cleanup or rollback may disable, delete, deactivate, close or reconfigure the existence of broker accounts.

## 7. Observability, reliability and operations

- Emit structured, redacted logs with correlation/causation IDs and authoritative source attribution.
- Instrument service and workflow boundaries with OpenTelemetry-compatible traces, metrics and logs where appropriate.
- Define service-level indicators and objectives only after workload and business-impact analysis; do not invent latency targets.
- Measure queue depth/age, retry rates, timeout/unknown outcomes, event lag, reconciliation drift, resource saturation and dependency health.
- Separate liveness, readiness and degraded capability. A process being alive does not mean it is safe to accept financial commands.
- Provide bounded retries, circuit breaking where appropriate, bulkheads, rate limits, graceful degradation and tested shutdown/restart behavior.
- Maintain runbooks for deployment, rollback, incident response, credential rotation, data restore and broker reconciliation.
- Define RPO/RTO through business-impact analysis and demonstrate them in restore/DR exercises.
- Degrade optional analytics, help, charts and AI without hiding critical account, risk, order, position or incident status.

## 8. Version control, review and delivery

Every implementation PR must include:
- owning domain/component and accountable reviewer;
- epic and requirement IDs with traceability;
- linked issue and exact scope/non-goals;
- architecture, threat, IAM, data and API/event/schema impact;
- migration, compatibility, rollback and recovery plan;
- tests added/changed and exact CI run/evidence;
- telemetry, alerts, dashboard and runbook impact;
- dependency/license/SBOM impact;
- documentation and ADR updates where decisions change.

Use small, reviewable commits and protected branch policies. CI must validate formatting, lint, type checks, build, tests, security scans, schema compatibility and artifact provenance appropriate to the repository. Failed, skipped, missing or stale checks are not passing evidence. Merge/release gates must evaluate the exact candidate commit, not a nearby branch head.

Semantic versioning and explicit compatibility policy apply to published contracts and libraries. Database migrations must be forward-safe, reviewed, tested against representative data and have a recovery strategy. Destructive migrations require explicit approval and verified backups.

## 9. Technology selection policy

Technology candidates are hypotheses, not commitments. Select the simplest technology that satisfies measured workload, safety, security, maintainability and operational constraints.

Candidate directions currently under evaluation:

| Workload | Candidate directions | Decision evidence required |
|---|---|---|
| Performance-sensitive execution/kernel | Rust; C++ only where a demonstrated ecosystem or hardware need justifies it | p50/p95/p99/max latency, throughput, determinism, memory safety, concurrency, FFI cost and operational skill |
| Quant research, strategy authoring, ML | Python | Research ergonomics, numerical correctness, reproducibility, sandboxing, worker isolation and runtime cost |
| Backend/control plane | Go or Rust; Python may serve bounded prototypes/workers | Throughput, tail latency, concurrency, memory, developer productivity, deployment and observability |
| Frontend workstation | TypeScript and React | Accessibility, rendering, bundle/runtime performance, state correctness, ecosystem and maintainability |
| Transactional persistence | PostgreSQL or equivalent relational store | Isolation, constraints, contention, durability, backup/restore and operational burden |
| Hot state/cache | Redis or bounded in-process/specialized storage | Staleness, invalidation, availability, memory behavior and recovery |
| Event streaming | Transactional outbox plus a suitable broker; Kafka-compatible systems or lighter alternatives | Ordering, replay, delivery guarantees, throughput, retention, backpressure and operational complexity |
| Analytics | ClickHouse or equivalent analytical store; PostgreSQL may suffice initially | Query profile, ingestion, retention, freshness, cost and consistency |
| Internal contracts | gRPC/Protocol Buffers where useful; REST/OpenAPI for external/client APIs | Schema evolution, code generation, debuggability, latency and compatibility |
| UI realtime | WebSockets or an equivalent push channel | Fanout, reconnect/replay, auth scope, backpressure and browser constraints |
| Observability | OpenTelemetry-compatible instrumentation | Signal coverage, cardinality, retention, cost, privacy and vendor portability |

### 9.1 Mandatory decision dossier

Before a technology becomes a production dependency, its proposal must document:
1. workload profile and non-functional requirements;
2. alternatives, including the option to retain the current/simple implementation;
3. prototype design and reproducible benchmark method;
4. correctness, concurrency, failure and recovery tests;
5. security posture, maintenance cadence, ecosystem and operational skills;
6. license, transitive dependency and supply-chain assessment;
7. migration/interoperability, lock-in and exit strategy;
8. total cost of ownership and operational burden;
9. decision, rejected alternatives, risks, owner and review date in an ADR.

A technology may be adopted incrementally behind an interface after the dossier is approved. Popularity, benchmark claims without reproducible workload, or a reference project's use are not sufficient reasons. No candidate listed above is approved solely by appearing in this document.

## 10. Reference-engine reverse engineering protocol

NautilusTrader, LEAN, Freqtrade and Hummingbot remain research references. Reverse engineering is component-scoped and evidence-led; do not adopt a repository wholesale or treat its architecture as a compliance/security guarantee.

For each candidate component:
- pin exact repository commit and release/tag; record review date and canonical source paths;
- inspect implementation and corresponding tests, not README claims alone;
- map responsibility, state ownership, data model, concurrency model, failure semantics and extension points;
- assess architectural fit against Airbase domain boundaries and CFD/broker semantics;
- record exact license and transitive dependency obligations; legal review is mandatory before code reuse/linking where obligations are uncertain;
- inspect advisories, security policy, dependency graph, secrets, serialization, plugin/FFI, network and privilege boundaries;
- record test commands and actual results; distinguish source inspection from tests executed;
- benchmark only with reproducible workload, hardware, configuration and raw results;
- classify each finding **ADOPT PATTERN**, **ADAPT**, **REJECT** or **DEFER** and link an ADR;
- re-review on version changes; do not rely on stale source snapshots.

Default posture is zero copied code and zero new dependency until a written ADR and legal/security approvals authorize otherwise. Pattern inspiration may be implemented independently against Airbase contracts. GPL/LGPL obligations must be reviewed before linking, copying or distributing affected code. No reverse-engineering result can weaken Airbase account preservation, risk authority, environment isolation, auditability or broker reconciliation.

## 11. AI-assisted and generated implementation

AI-generated code, tests, schemas, documentation and infrastructure are untrusted contributions. They must:
- cite requirements/contracts and source provenance;
- pass the same human review, static analysis, tests, security and license checks as human-authored work;
- contain no credentials, private data or copied source of uncertain license;
- be checked for hallucinated APIs, unsafe defaults, missing failure paths and unbounded resource behavior;
- never self-approve permissions, risk policy, broker actions, LIVE activation or production release.

AI tools may draft changes and analyze evidence but cannot convert generated output into authorization or proof of correctness.

## 12. Acceptance and exception policy

A component is eligible for production consideration only when applicable ENG requirements are traced to code, tests, CI evidence, telemetry, runbooks, security review and an approved architecture decision. Missing evidence is a failed gate, not an assumed pass.

Exceptions must identify the exact requirement, scope, rationale, risk owner, compensating controls, expiry and remediation issue. No exception may waive the non-negotiable invariants in Section 2.

## 13. Requirement catalogue

- **ENG-001** All production code SHALL have a named domain/component owner and explicit module/API boundaries.
- **ENG-002** Critical domain logic SHALL be independent of transport, UI and vendor-specific SDKs.
- **ENG-003** Financial values SHALL use exact decimal/fixed-point representations and explicit currency/unit semantics.
- **ENG-004** Critical state machines SHALL model pending, rejected, confirmed and unknown states explicitly and reject illegal transitions.
- **ENG-005** Every external and inter-service contract SHALL be versioned, validated and governed by a compatibility policy.
- **ENG-006** Asynchronous boundaries SHALL define bounded queues, deadlines, cancellation, backpressure, ordering and shutdown behavior.
- **ENG-007** Retries SHALL be bounded and require idempotency or a stable idempotency key/payload digest; ambiguous broker outcomes SHALL reconcile before retry.
- **ENG-008** Every command, query, stream and object access SHALL enforce server-side least-privilege and account/environment scope.
- **ENG-009** Broker credentials and broker network egress SHALL be restricted to the broker adapter; secrets SHALL never enter source, logs or client bundles.
- **ENG-010** Production dependencies SHALL be pinned and covered by SBOM, license, vulnerability and provenance review.
- **ENG-011** CI SHALL run risk-appropriate format, lint, type, build, test, security and contract checks against the exact candidate commit.
- **ENG-012** Critical financial workflows SHALL have unit, property/state-machine, contract, integration, fault-injection and replay evidence as applicable.
- **ENG-013** Performance claims SHALL cite reproducible workload, environment, dataset, configuration and percentile/resource measurements.
- **ENG-014** Services SHALL expose actionable health/readiness, structured redacted logs, metrics, traces and correlation identifiers.
- **ENG-015** Critical components SHALL have documented failure modes, recovery procedures, runbooks and tested backup/restore or replay paths.
- **ENG-016** Every implementation PR SHALL include requirements traceability, architecture/security impact, tests, telemetry, docs and rollback/recovery notes.
- **ENG-017** Technology adoption SHALL require a comparative decision dossier and approved ADR; popularity alone SHALL NOT justify adoption.
- **ENG-018** Reference-engine components SHALL undergo pinned-source, license, security, test-evidence, workload and architecture-fit review before adoption.
- **ENG-019** AI-generated or third-party-derived code SHALL receive the same provenance, legal, security, testing and human review as other code.
- **ENG-020** No implementation, test, migration, rollback or emergency workflow SHALL disable, delete, deactivate, close or alter the existence/configuration of Capital.com DEMO or LIVE accounts.

## 14. Related authority

- [Technology evaluation](../architecture/TECHNOLOGY.md)
- [Architecture Decision Records](../architecture/ADRs.md)
- [Architecture implementation baseline](../architecture/ARCHITECTURE-IMPLEMENTATION-BASELINE.md)
- [Reverse-engineering implementation plan](../research/REVERSE-ENGINEERING-IMPLEMENTATION-PLAN.md)
- [Reference-engine evaluation](../research/REFERENCE-ENGINE-EVALUATION.md)
- [Supply-chain release assurance](../security/SUPPLY-CHAIN-RELEASE.md)
- [Seven-domain traceability](../governance/SEVEN-DOMAIN-TRACEABILITY.md)
- [Engineering epics and acceptance](../roadmap/ENGINEERING-EPICS-AND-ACCEPTANCE.md)
