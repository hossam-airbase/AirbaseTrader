# Seven-Domain Requirement Traceability Matrix

**Document ID:** AIRBASE-GOV-TRACE-7DOM-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed seven-domain crosswalk; atomic requirement traceability is owned by TRACEABILITY.md.
**Owner:** Engineering Governance / Domain Architecture  
**Last reviewed:** 2026-12-24

## 1. Traceability rules

Every requirement must map to: domain owner → bounded context/component → API/event/schema → implementation package → test evidence → operational metric/runbook → release gate. A document link alone does not prove implementation. A test name alone does not prove a test ran. Record exact commit, CI run, environment and artifact where evidence exists.

## 2. Domain traceability

| Domain | Requirement group | Components | Primary contracts / aggregates | Minimum verification |
|---|---|---|---|---|
| I Command & Control | Mission authority, fleet coordination, capital allocation, identity, policy, config | Command Center, Mission Control, Fleet Orchestrator, Capital Allocator, Policy Engine, IAM, Config Registry | Mission, Allocation, Approval, PolicyVersion, Identity; Create/Approve/Pause Mission | Authorization matrix, invalid mission transitions, allocation hierarchy, operator approval audit |
| II Intelligence & Surveillance | Market observation, regime, volatility, liquidity, correlation, events, opportunity and features | Market Data, Intelligence, Regime, Feature, Opportunity | MarketEvent, MarketSnapshot, FeatureSet, Opportunity; MarketDataUpdated | Source lineage, freshness, gap/out-of-order handling, feature determinism, no lookahead |
| III Fleet & Strategy Operations | Versioned strategy runtime, deployment, lifecycle, typed intent | Registry, Runtime, Agent Supervisor, Deployment, Intent Gateway | StrategyVersion, Deployment, AgentRun, TradeIntent; SubmitTradeIntent | Sandbox escape tests, artifact provenance, intent schema/scope, runaway worker quarantine |
| IV Execution & Engagement | OMS/EMS, broker adapter, order lifecycle, position management and reconciliation | OMS, EMS, Broker Adapter, Position Projector, Reconciler | Order, Fill, Position, BrokerSnapshot; Submit/Cancel/Amend Order | Ambiguous submit, duplicate/out-of-order fill, partial fill, cancel race, reconnect reconciliation |
| V Defense & Risk | Pre-trade authorization, sizing, portfolio risk, drawdown, exposure, profit protection, emergency controls | Risk Authority, Sizer, Portfolio Risk, ITME, Emergency Controller | RiskDecision, Reservation, LimitBreach, ManagementProposal; AuthorizeExposure | Atomic concurrency, boundary/property tests, stale fail-closed, no AI override, account preservation |
| VI Base Operations & Infrastructure | Runtime, event transport, observability, IAM, secrets, backup/DR | Platform Runtime, Event Bus, Telemetry, Secret Vault, Backup/Restore | ServiceHealth, AuditEvent, ConfigRevision, Incident | Secret isolation, delivery/replay, restore drills, alert tests, SBOM/provenance |
| VII Mission Analysis & Learning | Attribution, backtest, simulation, walk-forward, AI evaluation, strategy governance | Analytics, Simulator, Backtest, Model Evaluation, Promotion Governance | Experiment, DatasetManifest, EvaluationRun, PromotionRecord | Reproducibility, cost models, leakage tests, drift evaluation, approval/rollback evidence |

## 3. Cross-domain critical flows

| Flow | Domain sequence | Safety property | Required evidence |
|---|---|---|---|
| Opportunity to order | II → III → V → IV | Strategy intent is not execution authority | intent, risk decision, reservation, OMS command and broker response linked by correlation ID |
| Position protection | IV → II/V → V → IV | ITME proposes; Risk authorizes; OMS executes | position snapshot, feature snapshot, proposal, authorization, broker confirmation |
| Mission activation | I → III → V → VI | Only approved, scoped artifacts run | mission approval, artifact digest, grants, risk budget, deployment health |
| Broker recovery | IV → VI → V | Unknown outcomes reconcile before retry | stream gap, snapshot, transaction/fill evidence, reconciliation classification |
| Strategy promotion | VII → I → III | Evaluation recommends; command authority approves | dataset, code/config digest, evaluation, approver and rollout record |
| Emergency restriction | V → I/III/IV/VI | Stop new exposure; preserve account existence and position visibility | control event, blocked intent evidence, existing position disposition and broker state |

## 4. Requirement ID scheme

Use stable IDs:
- `AIR-I-###` through `AIR-VII-###` for domain requirements.
- `AIR-X-###` for cross-domain invariants.
- `AIR-ITME-###` for position management.
- `AIR-OPS-###` for operations and release gates.

Do not renumber IDs after they are cited by code/tests/ADRs. Deprecated requirements retain a tombstone and superseding ID.

The AIR-domain identifiers are a supplementary grouping scheme, not replacements for the canonical `REQ-*` identifiers in `docs/requirements/SRS.md` and `docs/governance/TRACEABILITY.md`. Every AIR ID cited by code, tests or ADRs must have an explicit mapping to one or more canonical REQ IDs. New workstation and deployment requirements use `REQ-UX-*` and `REQ-DEP-*` directly.

## 5. Minimum cross-domain invariants

- `AIR-X-001`: No exposure increase without central risk authorization and atomic reservation.
- `AIR-X-002`: No blind retry after ambiguous broker submission.
- `AIR-X-003`: Only broker-confirmed evidence establishes fills and flatness.
- `AIR-X-004`: DEMO/LIVE identity, credentials, state and deployment are isolated.
- `AIR-X-005`: AI/strategy agents cannot access broker secrets or bypass risk.
- `AIR-X-006`: Audit facts are append-only; corrections are compensating records.
- `AIR-X-007`: Stale/unknown critical state fails closed for new exposure.
- `AIR-X-008`: Emergency controls never disable, delete, deactivate or close broker accounts.
- `AIR-X-009`: Every live capability is gated by verified broker capability evidence.
- `AIR-X-010`: Specified, implemented, tested, integrated, operational and production-approved are distinct claims.

## 6. Review cadence

Review this matrix at every architecture-changing PR, epic boundary, broker capability change and release gate. Missing mappings block acceptance for financial-authority, execution, risk, identity and reconciliation changes.


## Workstation and broker deployment traceability addendum

| Requirement group | Domain | Components | Contracts/evidence | Minimum verification |
|---|---|---|---|---|
| REQ-UX-001–009 | I, VI, VII | UI shell, workspace service, charting, notifications, BFF | Workspace schema, query/command APIs, audit events | permission-negative tests, layout restore/import tests, accessibility and E2E evidence |
| REQ-DEP-001–010 | IV, V, VI | Broker adapter, OMS/EMS, Risk Authority, release controller | Broker wire/canonical schemas, state machines, activation record | contract, paper, DEMO, reconciliation, fault-injection, environment-isolation and release dossier evidence |

These requirement IDs are defined in the SRS addendum and must be retained when implementation issues and tests are created.


## 7. Canonical requirement crosswalk

| AIR grouping | Canonical SRS requirement groups |
|---|---|
| AIR-I-### | REQ-CMD-*, REQ-FLT-004, REQ-UX-* |
| AIR-II-### | REQ-MKT-* |
| AIR-III-### | REQ-FLT-* |
| AIR-IV-### | REQ-EXE-*, REQ-DEP-* |
| AIR-V-### | REQ-RSK-*, REQ-ITM-* |
| AIR-VI-### | REQ-GOV-003, REQ-GOV-006, REQ-GOV-007, REQ-DEP-* |
| AIR-VII-### | REQ-AUD-*, REQ-AI-*, REQ-UX-* |
| AIR-X-001–010 | REQ-GOV-001–008, REQ-RSK-*, REQ-EXE-* |
| AIR-ITME-### | REQ-ITM-* |
| AIR-OPS-### | REQ-DEP-*, REQ-GOV-*, release-gate requirements |

Where an AIR ID covers multiple REQ IDs, implementation traceability must identify the specific REQ IDs relevant to that code/test. No new AIR identifier may be treated as an independent unlinked requirement.

## Trading modes and charting traceability addendum

| Requirement group | Domain | Components | Contracts/evidence | Minimum verification |
|---|---|---|---|---|
| REQ-MOD-001–010 | I, III, IV, V, VI | Mode Policy, IAM, Strategy Runtime, Risk Authority, OMS/EMS, Intervention Controller | ModeAssignment, AutonomyGrant, ExecutionApproval, transition/intervention events | transition/property tests, scope-negative tests, suspension/dispatch race tests, approval-hash tests, replay and DEMO soak |
| REQ-CHT-001–012 | II, IV, V, VI, VII | Market Data, Bar/Aggregation, Indicator Engine, Chart Query/Fanout, Overlay Projector, Replay, Analytics | Bar/Feature snapshots, TradeOverlay, AnalyticsSnapshot, DataGap/Resync events | golden vectors, no-lookahead, deterministic replay, reconciliation, sandbox/security, load and accessibility evidence |

Each REQ must map to the exact component, contract, test and evidence artifact; the specification document alone is not implementation proof.


## Black Box and notification traceability addendum

| Requirement group | Domain | Components | Contracts/evidence | Minimum verification |
|---|---|---|---|---|
| REQ-BBX-001–014 | I–VII | Event adapters, outbox, evidence store, integrity service, trade/mission projector, replay, reporting | Canonical event envelope, EvidenceManifest, TradeCase, MissionCase | schema/contract, ordering/idempotency, tamper verification, fault injection, reconciliation, replay determinism, backup restore |
| REQ-NOT-001–012 | I, III–VII | Domain event adapters, notification policy, inbox, fanout, audio renderer, preferences, deep-link resolver | NotificationEvent, DeliveryAttempt, NotificationPreference | semantic mapping, dedupe, P0 routing, channel failure, access-control, accessibility, load/recovery |

Every requirement must map to implementation component, API/event contract, automated test and retained evidence. A specification or notification delivery is not proof that an underlying trade event occurred.


## Architecture NFR traceability addendum

| Requirement group | Domain | Components | Contracts/evidence | Minimum verification |
|---|---|---|---|---|
| NFR-ARCH-001–005 | I, IV, V, VI | IAM, Risk Authority, reservation store, OMS/EMS, broker adapter, emergency controller, Black Box | AuthorizationEnvelope, RiskReservation, OrderCommand, BrokerExecutionReport, EmergencyRestriction | authorization binding/property tests, no-account-lifecycle static scan, cross-environment negative tests, crash/outbox tests, unknown-submit tests |
| NFR-ARCH-006–010 | II, IV, V, VI, VII | Event Kernel, clock, replay, event transport, UI/BFF, Risk Authority, telemetry | EventEnvelope, ReplayManifest, SLI/SLO definitions | golden replay, load/3x burst, latency histogram, queue/backpressure and recovery tests |
| NFR-ARCH-011–015 | I, III, IV, V, VI | IAM, secret vault, worker sandbox, API gateway, build/release pipeline | Grant, SecretReference, WorkerPolicy, SBOM, provenance attestation | MFA/authorization matrix, sandbox escape, secret scan, clean build and provenance verification |
| NFR-ARCH-016–018 | I, VI | Workstation, accessibility layer, service ownership registry, telemetry and runbooks | UI accessibility evidence, ServiceHealth, RunbookIndex | manual/automated accessibility, alert routing, runbook drill and component recovery test |

Each NFR must link to a named implementation owner, exact test(s), CI run, artifact/commit and operational evidence. Provisional targets do not become accepted SLOs until workload definitions and measurements are approved.


## Backend/infrastructure requirement traceability

| Requirement | Domains | Components | Contract/evidence | Minimum verification |
|---|---|---|---|---|
| REQ-BE-001–002 | I, VI | service registry, bounded contexts, module architecture tests | service manifest, module dependency graph | ownership review, no cycles/cross-schema writes |
| REQ-BE-003–007 | IV, V, VI | PostgreSQL, Risk Authority, OMS, outbox/inbox, accounting | schema/migrations, idempotency record, event envelope | decimal precision, concurrent reservation, crash/outbox, dedupe and key-conflict tests |
| REQ-BE-008–010 | I, VI, VII | API gateway, BFF, gRPC, WebSocket gateway | OpenAPI, protobuf, stream envelope | auth matrix, compatibility, sequence/replay, overflow and no-side-effect disconnect |
| REQ-BE-011–013 | IV, VI | EMS, broker adapter, capability registry, reconciler | BrokerPort, AuthorizationEnvelope, CapabilitySnapshot | adapter contract tests, environment mismatch, unknown-submit, no blind retry |
| REQ-BE-014–016 | I, III, VI | IAM, secret manager, config registry, release policy | OIDC claims, Grant, SecretReference, ConfigDigest | MFA, ABAC, secret scans, config tamper and environment isolation |
| REQ-BE-017–019 | I, IV, VI | telemetry, Black Box, backup platform, recovery controller | trace context, audit checkpoint, restore manifest | redaction, correlation, restore drill, event replay dedupe, broker reconciliation |

Every requirement maps to named owner, implementation PR, exact tests, CI run and operational evidence. No proposed contract is evidence of deployment.


## Trading and quantitative requirement traceability

| Requirement | Domain | Owning components | Contracts/evidence | Minimum verification |
|---|---|---|---|---|
| REQ-QUANT-001–005 | II, III, V, VI | Strategy SDK, Runtime, Signal Pipeline, Intent Gateway | SDK interfaces, FeatureSnapshot, TradeIntent, artifact digest | deterministic vectors, sandbox/resource tests, schema/expiry/scope, no-lookahead and lineage |
| REQ-QUANT-006–008 | IV, V, VI | OMS, EMS, Broker Adapter, Reconciler | Order aggregate, AuthorizationEnvelope, DispatchAttempt, BrokerExecutionReport | state machine, idempotency, ambiguous submit, cancel race, capability/no-blind-retry |
| REQ-QUANT-009–010 | IV, V, VI | Position Projector, Reconciler, Protection Planner | PositionSnapshot, Execution, ProtectionState | partial close, external activity, flat confirmation, requested-vs-confirmed protection |
| REQ-QUANT-011–014 | I, III, V | Risk Authority, Allocation Service, ITM | RiskDecision, RiskReservation, CapitalBudget, ManagementProposal | concurrent budget invariant, stale fail-closed, conservative rounding, proposal expiry |
| REQ-QUANT-015–017 | II, III, V, VII | Backtest Engine, Simulator, Validation Pipeline | DatasetManifest, ExperimentRun, FidelityProfile, ValidationPlan | deterministic rerun, leakage/survivorship, cost stress, isolation, walk-forward |
| REQ-QUANT-018–019 | IV, V, VII | Portfolio Accounting, Attribution, Execution Analytics | LedgerSnapshot, AttributionReport, ExecutionObservation | ledger tie-out, cash-flow/FX, cost double-count, timestamp quality, metric vectors |

The 15 documents under docs/quant are normative design specifications, not proof of implementation. Acceptance requires exact commit, CI, fixtures and environment evidence.

## AI engineering requirement traceability

| Requirement | Domain | Owning components | Contract/evidence | Minimum verification |
|---|---|---|---|---|
| REQ-AI-010–013 | I, III, VI | AI Gateway, Orchestrator, Agent Registry, Sandbox, IAM | AgentManifest, TaskEnvelope, WorkloadIdentity | no broker egress/secret read, resource exhaustion, delegation attenuation, lifecycle/digest tests |
| REQ-AI-014 | I, VI | Agent Message Bus, Schema Registry | AgentMessageEnvelope, schema digest | spoofing, duplicate/replay, expiry, ordering, environment mismatch, dead-letter ACL |
| REQ-AI-015–016 | VI, VII | Model Registry, Provider Adapter, Inference Router/API | ModelRevision, ModelRequest/Response, OpenAPI | provider contract, revision drift, classification routing, IDOR, deadline, budget and fallback tests |
| REQ-AI-017–018 | I, III, IV, V, VI | Tool Gateway, Policy Engine, Domain APIs | ToolGrant, AuthorizationDecision, ToolCall | privilege escalation, prompt injection, revocation race, no raw broker/LIVE/account lifecycle tools |
| REQ-AI-019–020 | II, VI, VII | Context Builder, Retrieval, Memory Store | ContextSnapshot, MemoryRecord, source provenance | ACL-before-retrieval, cross-tenant/environment, stale data, deletion, retention and injection tests |
| REQ-AI-021 | I, IV, V, VI | Safety Controller, IAM, Risk, Reconciliation, Audit | SafetyIncident, DegradationState | provider/audit/policy outage, emergency quarantine, position visibility and reconciliation continuity |
| REQ-AI-022, 024–025 | VI, VII | Evaluation Service, Model Registry, Provider Governance | EvaluationReport, DatasetManifest, ReproducibilityClass | holdout leakage, red-team, drift, privacy terms, rollback and replay classification |
| REQ-AI-023 | VI, VII | AI Audit Recorder, Black Box integration | AIAuditEvent, ContextDigest, ToolDecision | outbox durability, integrity, reconstruction, redaction, access/export and no ledger mutation |

The AI package under docs/ai is normative. Model/agent approval does not grant trading authority or LIVE activation.


## Capital.com broker integration traceability

| Requirement | Domains | Components | Contract/evidence | Minimum verification |
|---|---|---|---|---|
| REQ-BRK-001–004 | I, IV, VI | IAM, secret provider, environment-bound adapter, read-only command policy | SessionConfig, CredentialRef, AccountIdentityEvidence | cross-env negative tests, token redaction, refresh single-flight, zero-write read-only tests |
| REQ-BRK-005–006 | II, IV, VI | Wire Schema Registry, Instrument Catalog, Capability Registry | BrokerWireFixture, InstrumentMappingRevision, CapabilitySnapshot | schema compatibility, epic mapping, precision/size/contract tests, provenance checks |
| REQ-BRK-007–008 | II, IV, VI | Market Data Adapter, WS Session, REST Backfill | QuoteEvent, BarEvent, StreamGap, SubscriptionManifest | freshness, duplicate/order, reconnect, 40-instrument boundary, slow consumer and gap recovery |
| REQ-BRK-009–010 | IV, V, VI | Risk Authority, reservation store, OMS, EMS, adapter, reconciler | AuthorizationEnvelope, DispatchAttempt, DealConfirmation, ReconciliationResult | digest binding, expiry/revocation race, ambiguous submit, no blind retry, partial-fill/cancel race |
| REQ-BRK-011–013 | IV, V, VI | Position Projector, Protection Manager, Reconciler, Throttler, Recovery Controller | BrokerPositionSnapshot, ProtectionEvidence, Discrepancy, RecoveryManifest | external/manual activity, close-not-flat, stop reject/gap, 429 handling and restart recovery |
| REQ-BRK-014–016 | I, IV, V, VI, VII | CI, security, release controller, operator authorization | TestDossier, SBOM, LiveActivationRecord, AccountPreservationEvidence | full test pyramid, independent approvals, no account-lifecycle API, emergency drill preserving account and positions |

Every requirement must map to an implementation PR, exact test, CI run, broker spec revision and evidence artifact. A documentation-derived endpoint table is not proof of runtime compatibility.


## Frontend and UX requirement traceability

| Requirement | Domains | Components | Contract/evidence | Minimum verification |
|---|---|---|---|---|
| REQ-UX-001–003 | I, IV, V, VI | App Shell, Account Boundary projections, Risk/OMS read models | EnvironmentRail, DataState, ProvenanceViewModel | always-visible status, source/time, unknown/stale and broker-vs-internal tests |
| REQ-UX-004–005 | I, IV, V, VI | Command Client, BFF, IAM, Risk, OMS/EMS | CommandEnvelope, PayloadDigest, CommandStatus | idempotency, approval invalidation, timeout unknown, ack/fill/position separation |
| REQ-UX-006, 008 | I, VI | Workspace Service, Cache/Stream Manager | WorkspaceSchema, ScopedCacheKey | import fuzzing, privilege-field rejection, cross-environment cache isolation |
| REQ-UX-007, 017 | I, VI | BFF, IAM, CSP/session layer, Audit | API contracts, AccessDecision, OperatorActionEvent | IDOR, CSRF/XSS, secret scans, cross-account authorization and audit redaction |
| REQ-UX-009 | II, IV, VI | Event Gateway, Stream Client, Query Snapshot API | StreamEnvelope, SequenceCursor, ReplayRequest | duplicate/out-of-order/gap/reconnect/replay and bounded backpressure tests |
| REQ-UX-010–012 | I, VI | Design System, Token Registry, Responsive Shell | TokenSchema, AccessibilityReport, VisualSnapshots | WCAG 2.2 AA audit, keyboard/screen reader, contrast, zoom and visual regression |
| REQ-UX-013–014 | I, II, IV, V, VI | Screen modules, generated clients, Decimal formatter | ScreenContract, DecimalString, Currency/Unit | route-state matrix, schema compatibility, decimal precision and localization tests |
| REQ-UX-015–016 | I, III, IV, V, VI | Risk Console, AI Console, Suspension Workflow | SuspensionCommand, AIRecommendationView | no account lifecycle call, position visibility continuity, AI non-authority tests |
| REQ-UX-018 | I, VI, VII | Frontend Platform, Observability, Error Boundaries | PerformanceBudget, FrontendTelemetry | named workload benchmarks, panel fault isolation and alert visibility tests |

Requirements map to the frontend package under docs/frontend. Screen completion requires exact implementation PR, API/event schema version, accessibility and security evidence, E2E run and source commit.


## Notification engineering traceability addendum

| Requirement group | Domains | Components | Contracts/evidence | Minimum verification |
|---|---|---|---|---|
| REQ-NOT-001–008 | I, III–VII | Event adapters, classification, notification store, fanout, audio renderer, inbox, escalation | NotificationEvent, Notification, DeliveryAttempt, NotificationPolicyDecision | semantic mapping, source authority, durable persistence, dedupe, P0 route, channel failure, accessibility |
| REQ-NOT-009–012 | I, VI, VII | Deep-link resolver, preference service, replay controller, policy engine, observability | DeepLinkResolution, NotificationPreference, ReplayMarker, DeliveryStatus | authorization-at-navigation, preference safety, replay silence, failure isolation |
| REQ-NOT-013–020 | I, III–VII | Outbox consumers, provenance validator, taxonomy registry, recipient resolver, grouping, acknowledgement and incident projection | CanonicalNotificationEvent, NotificationGroup, Acknowledgement, ResolutionEvent | schema/provenance, stage-state, idempotency, scope-negative tests, fill preservation, ack-vs-resolution |
| REQ-NOT-021–026 | I, VI, VII | Preference API, audio catalogue, visual inbox, notification API/stream, retry/DLQ, replay policy | PreferenceDocument, SoundCatalogEntry, OpenAPI/JSON Schema, StreamCursor, DeliveryAttempt | optimistic concurrency, critical override, asset license, WCAG, cursor resume, backpressure, replay isolation |

Every requirement maps to an owning component, API/event schema, automated test and retained evidence artifact. Notification records are not proof that the underlying trade event occurred; source-domain and broker/accounting evidence remains authoritative.


## Interactive tool guidance and contextual help traceability

| Requirement | Owning domains | Implementation responsibilities | Verification evidence |
|---|---|---|---|
| HELP-001–006 | II, VI | Help identity registry, tooltip/panel surfaces, onboarding state, safe tutorial runner | Coverage inventory, interaction tests, sandbox isolation tests |
| HELP-007–008 | I, II, III, VI | Server authorization, risk revalidation, immutable review snapshot, digest-bound confirmation | Authorization-negative tests, digest mutation tests, audit evidence |
| HELP-009–011 | II, VI | Version/locale/role-aware search, shortcut registry, canonical documentation resolver | Search ACL tests, shortcut collision tests, link validation |
| HELP-012–018 | I, II, VI, VII | Content ownership/review, sanitization, AI retrieval boundaries, privacy telemetry, fallback and lifecycle | Security tests, content approvals, outage/fallback and rollback tests |
| HELP-019–020 | II, VI, VII | WCAG conformance, coverage/freshness/usability metrics | Accessibility audit, usability report, quality dashboards |

Each requirement must link to a named owner, content/component contract, automated test and retained evidence artifact. Help content never grants permissions or substitutes for risk and execution authority.


## Production software engineering traceability

| Requirement group | Domains | Components / owners | Contract / evidence | Minimum verification |
|---|---|---|---|---|
| ENG-001–002 | I–VII | Domain modules, architecture governance, service owners | Component manifest, dependency graph, ADR | ownership completeness, dependency-direction and architecture-conformance tests |
| ENG-003–005 | II–V | Financial value types, domain model, API/event/schema owners | DecimalString, Money/Price/Quantity, versioned schemas | precision/rounding properties, invalid-state tests, schema compatibility |
| ENG-006–007 | I–V | Event gateway, workers, outbox/inbox, OMS/EMS, broker adapter | QueuePolicy, Deadline, IdempotencyKey, DispatchAttempt | saturation/cancellation tests, duplicate delivery, ambiguous submit and reconciliation |
| ENG-008–009 | I, III–VI | IAM, API gateway, broker adapter, secret manager | AccessDecision, EnvironmentScope, SecretRef, EgressPolicy | object/account/environment negative tests, secret scan, network-policy verification |
| ENG-010–011 | I, VII | Build/release pipeline, dependency owners, security | SBOM, provenance attestation, CI dossier | license/vulnerability disposition, exact-commit required checks, reproducible artifact verification |
| ENG-012–013 | II–VII | Domain test owners, benchmark harness, simulation and execution | TestDossier, WorkloadManifest, BenchmarkReport | deterministic/property/fault tests and reproducible p50/p95/p99/max/resource evidence |
| ENG-014–015 | I, IV–VII | Service owners, observability, SRE/operations | TelemetrySchema, HealthState, Runbook, RecoveryManifest | alert/trace coverage, failure injection, restore/replay and reconciliation drills |
| ENG-016 | I–VII | PR owner, reviewers, release governance | PR checklist, TraceabilityLink, RollbackPlan | required evidence review and exact commit/CI binding |
| ENG-017–018 | I–VII | Architecture, technology owners, legal/security reviewers | ADR, SourceReviewRecord, LicenseReport, SBOM, BenchmarkReport | alternative comparison, pinned-source review, executed tests and approval evidence |
| ENG-019 | I–VII | AI governance, security, code owners | ProvenanceRecord, ReviewApproval, TestDossier | generated-code review, license/security scans and full standard test gates |
| ENG-020 | I, III–VII | Account boundary, broker adapter, release and operations | AccountPreservationInvariant, SuspensionCommand, RecoveryEvidence | static/API surface scan and fault-injected emergency/rollback tests proving account existence/configuration preserved |

Each ENG requirement must link to its owning implementation PR, exact test identifiers, CI run and retained evidence. A technology evaluation or reference-engine source inspection alone does not satisfy implementation traceability.


## Performance and reliability traceability

| Requirement group | Domains | Components / owners | Contracts and evidence | Minimum verification |
|---|---|---|---|---|
| PERF-001–004 | II, IV, V, VI, VII | Market-data adapter, event kernel, signal/strategy runtime, Risk Authority, OMS/EMS, broker adapter, reconciliation, frontend | LatencyBoundary, StageSpan, SLI/SLODefinition, WorkloadManifest | monotonic clock tests, boundary/correlation tests, stage histograms and SLO denominator validation |
| PERF-005–008 | I, II, IV, VI, VII | Performance engineering, benchmark harness, event transport, service owners | BenchmarkManifest, BenchmarkReport, CapacityModel | reproducible baseline/3×/degraded profiles, load-generator validation, no critical event loss |
| PERF-009–011 | I, II, IV, V, VI | Queue owners, scheduler, worker sandbox, OMS/EMS, reconciliation | QueuePolicy, AdmissionDecision, WorkerQuota | saturation, backpressure, fairness, starvation and worker isolation tests |
| PERF-012–014 | I, IV, V, VI | IAM, Risk Authority, reservation store, OMS/EMS, broker adapter | AuthorizationEnvelope, RiskReservation, DispatchRecord, BrokerCapabilityRecord | concurrency/expiry tests, dispatch-boundary validation, broker quota/timeout/unknown-outcome tests |
| PERF-015–018 | II, IV, V, VI, VII | Reconciliation, event store, Black Box, SRE | ProjectionWatermark, ReconciliationReport, ReplayManifest, AvailabilitySLI | stream-gap recovery, crash/replay, safe-trading availability and evidence reconstruction |
| PERF-019–023 | I, II, VI, VII | Frontend, observability, architecture governance, release engineering | UIInteractionSpan, DegradationPolicy, PerformanceADR, AccountPreservationInvariant | UI stale-state tests, dependency fault injection, before/after benchmark review, no-HFT-claim review and account-preservation tests |

Every performance report links to the exact code/artifact SHA, workload and dataset digest, environment, raw histograms, test IDs, owner/reviewer and ADR. A target without a reproducible workload and retained evidence is not an accepted SLO.
