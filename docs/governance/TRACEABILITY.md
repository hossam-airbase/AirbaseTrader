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
