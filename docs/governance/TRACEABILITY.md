# Requirements Traceability Matrix

| Requirement | Owning component | Contract/data | UI | Verification |
|---|---|---|---|---|
| REQ-GOV-001 | Account boundary / IAM | TradingAccountRef | Broker Connections | Account-preservation invariant and API-surface tests |
| REQ-GOV-002, REQ-RSK-001/002 | Risk Authority | RiskDecision, RiskReservation | Risk & Defense | Concurrent reservation and bypass tests |
| REQ-GOV-003 | Broker adapter / Config | Environment-scoped credentials | Broker Connections | Demo/live isolation tests |
| REQ-GOV-004..006 | OMS / Reconciler / Audit | OrderEvent, ExecutionReport, AuditEvent | Orders / Black Box | State, reconciliation, correlation and durability tests |
| REQ-GOV-007 | Security / Platform | SecretReference, SanitizedTelemetry | Settings / System Health | Secret scanning and log-redaction tests |
| REQ-GOV-008 | Command & Control / Risk | OperatorApproval, PolicyDecision | Command Center | Authorization and hard-limit bypass tests |
| REQ-CMD-001..004 | Command & Control / IAM | AccountContext, Identity, ConfigVersion, ModeTransition | Command Center / Settings | Account/environment display, RBAC, config audit and mode-transition tests |
| REQ-MKT-001..004 | Market Data / Instrument Catalog | MarketEvent, DataQuality, InstrumentSpec, FeatureSnapshot | Intelligence / Charts | Provenance, stale/gap/order, precision and snapshot-version tests |
| REQ-FLT-001..004 | Strategy Fleet | StrategyVersion, TradeIntent, WorkerGrant | Fleet | Artifact immutability, sandbox, network-deny and lifecycle tests |
| REQ-RSK-001..006 | Risk Authority | RiskDecision, RiskReservation, RiskPolicyVersion | Risk & Defense | Concurrent capacity, sizing bounds, stale-input fail-closed and policy replay tests |
| REQ-EXE-001..007 | OMS / EMS / Broker Adapter / Reconciler | Order, Fill, BrokerCapability, ReconciliationRun | Orders / Terminal | Adapter contract, timeout, duplicate, partial-fill, cancel-race and recovery tests |
| REQ-ITM-001..006 | ITME / Risk / OMS | ManagementProposal, ProtectionState | ITME / Positions | Replay, expiry, stop constraint and authorization tests |
| REQ-AUD-001..004 | Black Box / Audit | AuditEvent, EvidenceRef, HashCheckpoint | Black Box | Tamper detection, reconstruction and evidence-gap tests |
| REQ-AI-001..003 | AI Gateway | ToolGrant, Recommendation, ModelVersion | AI & Agents | Permission denial, credential isolation and provenance tests |
| REQ-NOT-001/002 | Notification | NotificationEvent, Preference | Notifications | Distinct alert, deduplication and escalation tests |
| REQ-ENG-001..007 | Rust Engine / Python Boundary | Model types, clock, event sequence, FFI | Engine Health | Type, clock, FFI, recovery and benchmark tests |
| REQ-REP-001..006 | Replay / Simulation / Catalog | RunManifest, DatasetRevision | Research / Black Box | Seeded digest parity, immutable correction and no-live-route tests |
| REQ-MDL-001..005 | Instrument Catalog / Broker Adapter | InstrumentSpec, CapabilityEvidence | Broker / Charts | Payoff, precision and unsupported-capability tests |
| REQ-DAT-001..004 | Market Data Catalog | DatasetManifest, QualityReport | Intelligence / Research | Golden fixtures, checksum, gap and unit tests |
| REQ-SEC-010..012 | Build / Release Engineering | SBOM, Provenance, Signature | Release Status | Pinned build, signature, provenance and immutability tests |
| REQ-QA-010..012 | Quality Engineering | SeedArtifact, BenchmarkReport | CI / System Health | Reproducible failures, fault matrix and benchmark metadata |
| NFR-LAT-001..003 | Risk / OMS / Market Data | Service timing spans and BenchmarkReport | System Health | Boundary-specific p50/p95/p99/max benchmarks with workload manifest |
| NFR-UX-001 | Frontend Platform | InteractionTiming | Workstation | Browser/device interaction performance tests |
| NFR-AVAIL-001 | SRE / Platform | AvailabilitySli, IncidentRecord | System Health | Monthly SLI calculation and dependency exclusion tests |
| NFR-DUR-001 | Outbox / Audit | AuditEvent, CommitReceipt | Black Box | Crash-window, durable-commit and restore tests |
| NFR-REC-001 | Broker Adapter / Reconciler | BrokerSnapshot, ReconciliationRun | Broker / Positions | Stream-gap, reconnect, convergence and fail-closed tests |

## Change impact procedure

For every change: identify requirement and owner; list producers/consumers and persisted schemas; identify UI and permissions; update ADR/diagrams; update contract/migration tests; update manuals only when deployed behavior changes; record compatibility and rollback; link PR and CI evidence. A requirement without owner and verification path is not implementation-ready.

## Reverse-engineering work package traceability

| Work package | Owner | Contract / artifact | Verification |
|---|---|---|---|
| RE-01 Kernel and event loop | Engine Core | EngineEvent, EngineCommand | Deterministic ordering, illegal transition and backpressure tests |
| RE-02 Clock and replay | Engine Core / Research | Clock, ReplayManifest | Fixed-input digest parity and restore-mode isolation |
| RE-03 Cache and outbox | Persistence / Engine Core | OutboxRecord, StateEvent | Crash-window, duplicate delivery and restore tests |
| RE-04 Portfolio accounting | Portfolio | Fill, Fee, Financing, FXSnapshot | Golden accounting fixtures and reconciliation tests |
| RE-05 Risk reservations | Risk Authority | RiskDecision, RiskReservation | Concurrent reservation property tests; atomic capacity invariant and stale-input fail-closed |
| RE-06 Strategy SDK boundary | Fleet / Engine | TradeIntent, StrategyManifest | FFI parity, sandbox and credential-isolation tests |
| RE-07 Connector lifecycle | Broker Adapter / OMS | BrokerCapability, ExecutionReport | Reconnect, stream-gap, ambiguous-submit and reconciliation-required recovery |
| RE-08 Simulation models | Simulation | FillModel, CostModel, RunManifest | Seed reproducibility and cost sensitivity |
| RE-09 Reference assurance | Security / Legal | SPDX inventory, SBOM, pinned source refs | Written license/security disposition |
| RE-10 Performance comparison | SRE / Engine | BenchmarkReport | Reproducible p50/p95/p99/max and workload evidence |


## Required end-to-end traceability record

The summary matrix above remains the index view. For each individual requirement (not merely a grouped range), maintain a detailed record using this minimum schema. The detailed record may be maintained in a structured CSV/YAML/JSON artifact as implementation scales, but this Markdown matrix remains the discoverable index.

| Field | Required content |
|---|---|
| Requirement ID / version | Stable unique ID, source document and revision |
| Requirement statement | Atomic, testable normative behavior and rationale |
| Owner | Accountable domain, bounded context, service/module and named role |
| Architecture | SAD section, C4 view/diagram ID, component and dependency |
| API contract | Contract ID/version, operation/path, request/response or explicit N/A rationale |
| Event contract | Event type/schema version, producer/consumers or explicit N/A rationale |
| Data contract | Schema/table/aggregate/migration version and data owner or explicit N/A rationale |
| State machine | Owning aggregate, allowed transitions and guards or explicit N/A rationale |
| Implementation | Repository package/path, target release and commit; mark NOT_IMPLEMENTED until code exists |
| UI | Route/screen ID, action/state/permission and help topic or explicit N/A rationale |
| Verification | Test IDs by unit/property/contract/integration/E2E/security/failure/performance/UI/AI category |
| Operational docs | Runbook, alert/dashboard, recovery procedure and user/operator documentation |
| Acceptance evidence | CI run, immutable artifact, environment, test result, reviewer and date |
| Assumptions / decisions | Explicit assumptions, unresolved ADR/decision IDs, risk and impact |

### Traceability quality rules

1. Requirement IDs MUST be unique and stable; never recycle retired IDs.
2. Each requirement MUST be atomic or explicitly decomposed into child requirements.
3. A range such as REQ-001..005 is an index convenience, not proof that each child requirement is covered.
4. Every mapping must resolve to an existing artifact or carry an explicit NOT_YET_DEFINED / NOT_IMPLEMENTED status and accountable owner.
5. Tests must identify the requirement IDs they verify. A passing test without a requirement mapping is orphaned evidence.
6. UI and user documentation are required where a requirement affects operator-visible behavior; N/A requires rationale.
7. Evidence must bind to exact commit, contract/schema version, environment and CI/test run. Never infer current evidence from a historical run.
8. Changes update the record and every impacted artifact in the same change set or linked blocking changes.

See [Documentation Governance](../engineering/DOCUMENTATION-GOVERNANCE.md), [Canonical Glossary](GLOSSARY.md) and [Contract Registry](CONTRACT-REGISTRY.md) for ownership and compatibility rules.


## DOC-001 — Atomic OMS/EMS lifecycle traceability

| Requirement ID | Requirement | Architecture / owner | Contract and data | UI / operator documentation | Verification |
|---|---|---|---|---|---|
| REQ-EXE-001 | OMS owns logical order identity, terms, authorization linkage and monotonic lifecycle | SAD execution boundary; OMS | `AIRBASE-TRD-STATE-001`; API `GET /api/v1/orders`, `GET /api/v1/orders/{id}`; canonical order schema pending migration authority | Orders / Order Details; order lifecycle help | OMS-STATE-001, optimistic version and illegal transition tests |
| REQ-EXE-002 | EMS owns each immutable dispatch attempt and broker mutation access | SAD broker trust boundary; EMS/Broker Adapter | `execution_attempt_id`, attempt sequence, broker refs and evidence; adapter-private contract | Privileged execution diagnostics only | EMS-ATT-001..004; broker adapter contract tests |
| REQ-EXE-003 | No dispatch without exact-digest risk authorization and atomic reservation | Risk Authority → OMS → EMS | RiskDecision/RiskReservation; digest binds all material order terms | Risk & Defense; authorization reason display | OMS-STATE-002/003; concurrent reservation and bypass tests |
| REQ-EXE-004 | Ambiguous submission blocks resend until authoritative reconciliation | EMS/Reconciler; broker boundary | `SUBMISSION_UNKNOWN`, `RECONCILING`, `RECONCILED_ABSENT`; event payload versions pending freeze | Orders shows “Submission outcome unknown”; retry action disabled | EMS-ATT-002/003; OMS-REC-001..003; restart/failure injection |
| REQ-EXE-005 | Only unique broker-confirmed fill facts update executed quantity | EMS → OMS → Position/Accounting | Broker execution facts; immutable fill identity; event version pending DOC-002 | Filled/partially filled labels with confirmed quantity | OMS-FILL-001/002; duplicate/out-of-order/partial-fill tests |
| REQ-EXE-006 | Cancel request remains distinct from broker-confirmed cancellation | OMS/EMS/Reconciler | Cancel command and broker cancellation fact; schema mapping pending | “Cancel requested” until confirmed; show fill race | OMS-CANCEL-001/002 |
| REQ-EXE-007 | State recovery/reconciliation preserves facts and blocks unsafe exposure | Reconciler, Risk, Audit | ReconciliationRun, BrokerSnapshot, append-only transitions | Reconciliation status, manual review and operator runbook | OMS-REC-002/003; recovery, audit and fail-closed tests |

**Implementation status:** NOT_IMPLEMENTED / NOT_VERIFIED by this documentation change. Exact implementation paths, machine-readable schemas, test IDs in code, UI route IDs and evidence commits must be populated when the corresponding work packages are implemented. The rows above extend the existing REQ-EXE range and do not claim tests have passed.


## DOC-003 — Canonical persistence and migration traceability

| Requirement ID | Requirement | Architecture / owner | Canonical schema | UI / operator documentation | Verification |
|---|---|---|---|---|---|
| REQ-DAT-005 | One canonical logical schema and one physical migration authority | Data Platform; bounded contexts own their aggregates | `AIR-DATA-SCHEMA-001`; `database/migrations/postgresql/` proposed, not yet present | Schema/Release status and migration runbook | Unique schema owner, migration ordering/checksum, drift and authority tests |
| REQ-EXE-008 | Persist OMS Order and append-only transition history separately from EMS attempts | OMS | `orders`, `order_transition` | Orders / Black Box timeline | Optimistic concurrency, append-only history and recovery tests |
| REQ-EXE-009 | Persist immutable EMS attempt identity and attempt transitions | EMS | `execution_attempt`, `execution_attempt_transition` | Privileged attempt diagnostics | Unique order/attempt, no resend under same attempt ID, crash/recovery tests |
| REQ-EXE-010 | Preserve broker execution facts independently of mutable projections | Adapter/Reconciliation | `broker_execution_fact`, `position_projection` | Confirmed fills and reconciliation evidence | Duplicate broker fact, late fill, projection rebuild and audit integrity tests |

**Implementation status:** NOT_IMPLEMENTED / NOT_VERIFIED. The migration root and production DDL are not present in the repository baseline; these mappings are proposed documentation contracts only.
