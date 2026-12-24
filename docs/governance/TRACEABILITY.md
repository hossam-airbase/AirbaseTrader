# Requirements Traceability Matrix

**Document ID:** AIRBASE-GOV-TRACE-001  
**Version:** 1.3.0-proposed  
**Status:** Proposed traceability baseline; complete atomic coverage and runtime evidence pending  
**Owner:** Engineering Governance / System Architecture  
**Last reviewed:** 2026-12-24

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
| REQ-EXE-008 | OMS Order and EMS ExecutionAttempt are separate aggregates and state machines | SAD execution boundary; OMS and EMS | `AIRBASE-TRD-STATE-001`; API `GET /api/v1/orders`, `GET /api/v1/orders/{id}`; schema `orders`, `execution_attempt` | Orders / Order Details; order lifecycle help | OMS-STATE-001; independent aggregate and illegal transition tests |
| REQ-EXE-009 | Attempts have immutable unique identity; ambiguous outcome blocks retry; proven absence requires new attempt and fresh risk authorization | EMS/Broker Adapter/Reconciler; Risk Authority | `execution_attempt`, `execution_attempt_transition`; `SUBMISSION_UNKNOWN`, `RECONCILED_ABSENT` | Orders shows “Submission outcome unknown”; retry disabled; reconciliation runbook | EMS-ATT-001..004; OMS-REC-001..003; restart/failure injection |
| REQ-EXE-010 | Only unique broker-confirmed fill facts update executed quantity; late facts are appended | EMS → OMS → Position/Accounting | `broker_execution_fact`; `broker.execution.confirmed` schema | Confirmed/partial fill labels and evidence timeline | OMS-FILL-001/002; duplicate/out-of-order/partial/late-fill tests |
| REQ-UX-019 | UI maps canonical OMS states and prevents unsafe actions or false confirmation | Frontend Platform; Orders screen | OMS state projection; privileged EMS attempt diagnostics | Orders / Live Terminal; state-specific help and operator runbook | UI state/action E2E; unresolved retry denied; ACK-not-fill and cancel-not-cancelled tests |

**Implementation status:** NOT_IMPLEMENTED / NOT_VERIFIED. These mappings supplement (do not redefine) REQ-EXE-001..007.

## DOC-003 — Canonical persistence and migration traceability

| Requirement ID | Requirement | Architecture / owner | Canonical schema | UI / operator documentation | Verification |
|---|---|---|---|---|---|
| REQ-DAT-005 | One canonical logical schema and one physical migration authority | Data Platform; bounded contexts own aggregates | `AIR-DATA-SCHEMA-001 / 2.4.0-proposed`; proposed `database/migrations/postgresql/`, not yet present | Schema/Release status and migration runbook | Unique schema owner, migration ordering/checksum, drift and authority tests |
| REQ-DAT-006 | Persist OMS Order and append-only transitions separately from EMS attempts and broker execution facts | OMS / EMS / Adapter / Reconciliation | `orders`, `order_transition`, `execution_attempt`, `execution_attempt_transition`, `broker_execution_fact` | Orders / Black Box timeline | Optimistic concurrency, append-only history, uniqueness, projection rebuild and recovery tests |
| REQ-DAT-007 | Migrations are immutable, ordered, checksummed and recoverable | Data Platform / Release Engineering | Proposed migration ledger and migration root | Release Status / migration runbook | Clean install, supported upgrade, checksum tamper, failure mid-migration, rollback/forward fix and restore tests |

**Implementation status:** NOT_IMPLEMENTED / NOT_VERIFIED. The migration root and production DDL are not present in the repository baseline; these mappings are proposed documentation contracts only.


## DOC-002 — Canonical event taxonomy traceability

| Requirement ID | Requirement | Architecture / owner | Contract and schema | UI / operator documentation | Verification |
|---|---|---|---|---|---|
| REQ-ENG-021 | All internal events use canonical registered transport types and envelope; commands/UI labels/broker raw names remain distinct | Event Platform / all domain producers | `AIR-IF-EVENT-001`; canonical `event_type` and envelope | Black Box, Notifications, System Health; presentation labels remain distinct | Event registry uniqueness, producer schema validation, unknown-type quarantine and source-authority tests |
| REQ-ENG-022 | Every event has independent SemVer schema, producer/consumer ownership and compatibility policy | Event Platform / producer and consumer owners | Per-event `schema_version`; JSON Schema/AsyncAPI pending | Event/version detail in Black Box and System Health | Backward/forward compatibility, replay, duplicate/out-of-order and breaking-change tests |

**Implementation status:** NOT_IMPLEMENTED / NOT_VERIFIED. Canonical names and proposed versions are documented; machine-readable schemas and runtime validation are pending.


## DOC-004 — Interface boundary traceability

| Requirement ID | Requirement | Architecture / owner | Contract | UI / operator documentation | Verification |
|---|---|---|---|---|---|
| REQ-ENG-023 | Every operation is classified by surface, caller/provider, owner, permission and side-effect boundary; no hidden/direct execution dependency | API Platform / Security / Broker Integration / Fleet | `AIRBASE-GOV-IFACE-001`; public `AIR-API-001`; internal protocol and BrokerPort contracts | API route docs, Broker Connections, Strategy Fleet, AI & Agents, Orders | Forbidden caller/route negative tests, network egress and workload identity tests |
| REQ-BRK-009 | Only EMS calls broker mutation methods with exact scoped authorization | EMS / Broker Adapter / Risk | BrokerPort and authorization envelope | Orders / privileged attempt diagnostics | Broker mutation caller allowlist and unauthorized operation denial |
| REQ-FLT-002 | Strategy workers have no broker credentials or direct execution endpoints | Strategy Fleet / Security | TradeIntent-only worker protocol | Strategy Fleet | Sandbox network-deny, secret access denial and direct OMS/EMS call tests |

**Implementation status:** NOT_IMPLEMENTED / NOT_VERIFIED. The registry documents intended boundaries; runtime IAM, network policies and executable negative tests remain pending.


## Phase C critical failure-test traceability

The test IDs are acceptance specifications defined in [VALIDATION-STRATEGY.md](../quality/VALIDATION-STRATEGY.md). They are **not executed** until runtime implementation and the test harness exist.

| Test ID | Requirement IDs | Architecture / owner | Contract / data | UI / runbook | Acceptance procedure |
|---|---|---|---|---|---|
| SYS-FAIL-001 Broker disconnect during submit | REQ-EXE-009, REQ-BRK-010 | EMS / Broker Adapter / Reconciler | ExecutionAttempt, broker reconciliation | Orders unknown-state warning; ambiguous-submit runbook | SUBMISSION_UNKNOWN; no retry; reconcile broker orders/transactions/positions |
| SYS-FAIL-002 Duplicate execution messages | REQ-EXE-006, REQ-EXE-010, REQ-DAT-006 | EMS / Event Platform / Accounting | broker_execution_fact, inbox, ledger | Fill timeline and audit evidence | Duplicate event produces one immutable execution fact and one ledger effect |
| SYS-FAIL-003 Delayed broker acknowledgement | REQ-EXE-004, REQ-EXE-009, REQ-UX-019 | EMS / OMS / Frontend | ACKNOWLEDGED_PENDING_CONFIRMATION; order.state.changed | “Broker acknowledged — confirmation pending”; retry disabled | No working/fill claim until confirmation/reconciliation |
| SYS-FAIL-004 Partial fill and cancel race | REQ-EXE-010, REQ-BRK-011, REQ-DAT-006 | EMS / OMS / Position / Accounting | broker_execution_fact, order/attempt transitions | Partial fill and cancel-pending timeline | Unique fills determine cumulative quantity; reconcile remaining quantity before cancel/reservation release |
| SYS-FAIL-005 Market-data interruption | REQ-MKT-002, REQ-RSK-005, REQ-BRK-007 | Market Data / Risk Authority | market.data.quality.changed, risk decision | Stale-data banner and risk status | Stale/gapped data blocks new exposure; existing positions remain visible |
| SYS-FAIL-006 Incorrect position state | REQ-EXE-007, REQ-BRK-011 | Reconciliation / Position | position.reconciled, reconciliation discrepancy | Reconciliation exception and manual-review workflow | Broker evidence overrides stale projection; no false flat state |
| SYS-FAIL-007 Concurrent strategy orders | REQ-RSK-002, REQ-RSK-004 | Risk Authority / Intent Gateway | RiskReservation and aggregate risk state | Risk capacity/denial reason | Concurrent schedule never reserves beyond portfolio/instrument limits |
| SYS-FAIL-008 Risk limit breach | REQ-RSK-004, REQ-RSK-005 | Risk Authority / Control | risk.authorization.denied, trading.suspension.activated | Risk breach and suspension status | Deny new exposure; apply approved reduction policy; preserve broker accounts |
| SYS-FAIL-009 Strategy process crash | REQ-FLT-004, REQ-BRK-013 | Strategy Fleet / OMS / Reconciler | strategy.lifecycle.changed, order/attempt states | Fleet quarantine and open-order monitoring | Revoke grant; stop new intents; reconcile outstanding orders/positions |
| SYS-FAIL-010 AI service unavailable | REQ-AI-002, REQ-AI-021 | AI Gateway / Risk / OMS | Tool grant and recommendation events | AI unavailable indicator; deterministic fallback | AI failure cannot bypass or weaken deterministic risk/execution controls |
| SYS-FAIL-011 Emergency suspension failure | REQ-RSK-005, REQ-BRK-016 | Control / Risk / Broker Adapter | trading.suspension.activated; account reference | Emergency control status and account visibility | Block new Airbase exposure; never disable/delete/deactivate/close broker accounts |
| SYS-FAIL-012 Infrastructure recovery | REQ-BRK-013, REQ-DAT-007, REQ-EXE-007 | Data Platform / Reconciler / OMS / EMS | Migration ledger, outbox/inbox, reconciliation runs | Recovery status and operator runbook | Restore/checksum/rebuild/reconcile before dispatch resumes |

**Implementation/evidence mapping:** All SYS-FAIL test cases are currently SPECIFIED / NOT_IMPLEMENTED / NOT_VERIFIED. The implementation package, executable test source, UI route IDs, operator manual references and evidence artifact links must be populated when Phase C begins.


## Position lifecycle and financial ledger traceability

| Test / requirement slice | Canonical state / contract | Schema entities | Owner | Acceptance |
|---|---|---|---|---|
| POS-001..005 | NETTING position state transitions | `position_projection`, `broker_execution_fact`, `ledger_transaction`, `ledger_entry` | Position / Reconciliation / Portfolio Accounting | Repeated same-side fills, partial close, exact close and cross-zero reversal reconcile against unique broker facts; ledger balances per currency |
| POS-006..008 | HEDGING independent position identities | `position_projection`, `position_allocation` | Position / Reconciliation | Opposing same-instrument positions remain separate; closing one cannot mutate the other |
| POS-009..011 | Protection lifecycle | `protection_order`, `orders`, `execution_attempt` | OMS / EMS / Position | Desired protection is distinct from broker-confirmed state; partial close adjusts protection only after broker confirmation |
| POS-012..014 | Duplicate, correction and stale-source handling | `broker_execution_fact`, `reconciliation_discrepancy`, `audit_event` | Broker Adapter / Reconciliation / Accounting | Idempotent facts; compensating correction; stale snapshots cannot overwrite newer source watermark |
| POS-015..018 | Unknown mode, environment isolation and reconciliation | `broker_account_ref`, `position_projection`, `reconciliation_run`, `reconciliation_discrepancy` | Account Boundary / Reconciliation / Risk | UNKNOWN mode is not coerced; DEMO/LIVE scopes cannot mix; unresolved discrepancies block affected exposure increase |
| REQ-POS-001 | Position identity is scoped by broker/account/environment/instrument and broker reference | `position_projection` | Position / Data | Unique constraints and negative cross-environment tests |
| REQ-POS-002 | Account mode is NETTING, HEDGING or UNKNOWN and only verified broker evidence can resolve UNKNOWN | `position_projection`, `instrument_capability_snapshot` | Broker Integration / Position | Capability evidence and account-mode fixture required |
| REQ-POS-003 | Broker execution facts are immutable/idempotent and are the source for position projection changes | `broker_execution_fact`, `position_projection` | EMS / Reconciliation | Duplicate and out-of-order execution replay |
| REQ-POS-004 | Position closing and protection status require broker-confirmed evidence | `orders`, `execution_attempt`, `protection_order` | OMS / EMS / Position | No local request or timeout can produce CLOSED/ACTIVE_CONFIRMED |
| REQ-POS-005 | Financial corrections append compensating facts and preserve original history | `ledger_transaction`, `ledger_entry`, `audit_event` | Portfolio Accounting | Correction lineage and per-currency double-entry invariant |
 
**Status:** SPECIFIED / NOT_IMPLEMENTED / NOT_VERIFIED. The 18 POS tests in AIR-TRD-POSITION-STATE-001 are acceptance specifications only; no runtime tests were executed. Requirement IDs REQ-POS-001..005 are proposed and require Requirements owner approval before becoming accepted baselines.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.2.0-proposed | 2026-12-24 | Adds position lifecycle and financial ledger traceability; aligns schema contract version to 2.3.0. |
| 1.3.0-proposed | 2026-12-24 | Updates schema references to version 2.4.0 following canonical field-level alignment. |
