# Engineering Documentation Index

**Document ID:** AIRBASE-DOC-INDEX-001  
**Version:** 1.5.3-proposed  
**Status:** Canonical documentation index; review and link validation continuous  
**Owner:** Engineering Governance / Documentation Maintainers  
**Last reviewed:** 2026-12-25

**Baseline:** 1.4.0-proposed | **Status:** comprehensive engineering specification baseline; implementation and independent architecture acceptance remain pending.

| Area | Document | Authority |
|---|---|---|
| AI/governance | [Agent operating contract](../agent.md) | Repository-wide AI/human engineering rules and definition of done |
| Governance | [Master engineering mandate](MASTER-ENGINEERING-MANDATE.md) | Mission, domain ownership, invariants and lifecycle |
| Governance | [Completeness review](PROJECT-COMPLETENESS-REVIEW.md) | Whole-project coverage, gaps and implementation work packages |
| Documentation audit | [Complete Documentation Audit](governance/AIR-DOC-AUDIT-001-COMPLETE-DOCUMENTATION-AUDIT.md) | Baseline snapshot: 139 Markdown + 3 YAML = 142 candidates; current canonical integration snapshot: 145 Markdown + 3 YAML = 148 candidates (see AIR-DOC-AUDIT-005). The 142 baseline candidates have first-pass records; full substantive review and discrepancy closure remain in progress (62 records; 8 limited-scope resolved, 1 partial, 53 open). |
| NautilusTrader compatibility | [Source-Level Reverse Engineering](research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md) · [Engineering Compatibility Specification](engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md) · [Historical architecture review](research/NAUTILUSTRADER-ARCHITECTURE-REVIEW.md) | Pinned source revision, component mappings, licensing boundary, adaptations and differential conformance requirements |
| Documentation governance | [Governance standard](engineering/DOCUMENTATION-GOVERNANCE.md) · [Canonical glossary](governance/GLOSSARY.md) · [Contract registry](governance/CONTRACT-REGISTRY.md) · [Interface boundary registry](governance/INTERFACE-BOUNDARY-REGISTRY.md) · [Consistency review 2026-12-24](governance/DOCUMENTATION-CONSISTENCY-REVIEW-2026-12-24.md) | Authority, naming, independent versioning, compatibility, impact analysis, diagrams and prioritized cross-document findings |
| Product/requirements | [Product charter](product/PRODUCT-CHARTER.md) · [SRS](requirements/SRS.md) · [Engine requirements](requirements/ENGINE-REQUIREMENTS.md) | Scope, functional and non-functional requirements |
| Architecture | [SAD](architecture/SAD.md) · [C4](architecture/C4.md) · [Architecture implementation baseline](architecture/ARCHITECTURE-IMPLEMENTATION-BASELINE.md) · [Domain model](architecture/DOMAIN-MODEL.md) · [Components](architecture/COMPONENT-SPECS.md) · [Autonomous operations](architecture/AUTONOMOUS-OPERATIONS-SPEC.md) · [ADRs](architecture/ADRs.md) | System boundaries, implementation constraints, C4 views, NFRs, authority and decisions |
| Deployment | [Deployment and environments](architecture/DEPLOYMENT-AND-ENVIRONMENTS.md) | Runtime topology, trust domains, promotion and recovery |
| Engineering standards | [Production Software Engineering Standards](engineering/PRODUCTION-SOFTWARE-ENGINEERING-STANDARDS.md) | Mandatory implementation, testing, security, observability, delivery and technology-selection requirements |
| Technology | [Technology evaluation](architecture/TECHNOLOGY.md) · [Repository structure](architecture/REPOSITORY-STRUCTURE.md) | Candidate stack, package layout and dependencies |
| Engine | [Engine architecture](engine/ENGINE-ARCHITECTURE.md) · [NautilusTrader compatibility](engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md) · [Clock/replay](engine/CLOCK-EVENT-REPLAY.md) · [Strategy SDK parity](engine/STRATEGY-SDK-PARITY.md) | Engine, time and strategy runtime |
| Instrument research | [US Crude Oil Spot — OIL_CRUDE](instruments/crude-oil/README.md) · [Pricing/data reconstruction](instruments/crude-oil/PRICING-MODEL-AND-DATA-RECONSTRUCTION.md) · [Intraday strategies](instruments/crude-oil/INTRADAY-STRATEGY-SPECIFICATION.md) · [Engine contracts](instruments/crude-oil/ENGINE-ARCHITECTURE-AND-CONTRACTS.md) · [Validation/rollout](instruments/crude-oil/VALIDATION-AND-ROLLOUT.md) | Instrument-specific Capital.com price research, session-aware strategy design, data reconstruction and acceptance gates |
| Markets/data | [Advanced charting and analytics](markets/ADVANCED-CHARTING-ANALYTICS-SPEC.md) · [Instrument model](markets/INSTRUMENT-MODEL.md) · [Data catalog](markets/DATA-CATALOG.md) · [Data architecture](data/DATA-ARCHITECTURE.md) · [Schema](data/SCHEMA-SPECIFICATION.md) | Instrument, lineage, persistence and data quality |
| Interfaces | [API contracts](interfaces/API-CONTRACTS.md) · [Event contracts](interfaces/EVENT-CONTRACTS.md) | Commands, queries, events and compatibility |
| Broker/execution | [Broker abstraction and Capital.com integration](broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md) · [Capital.com adapter baseline](broker/CAPITAL-COM.md) · [Capability matrix](broker/CAPITAL-COM-CAPABILITY-MATRIX.md) · [Canonical OMS/EMS state machines](trading/ORDER-LIFECYCLE-STATE-MACHINES.md) · [Position management and state semantics](trading/POSITION-MANAGEMENT-ITME-SPEC.md) · [OMS/EMS execution overview](trading/EXECUTION.md) | Broker-neutral port, Capital.com REST/WebSocket integration, capability verification and order lifecycle |
| Risk/portfolio | [Risk and ITME](trading/RISK-ITME.md) · [Active position management](trading/POSITION-MANAGEMENT-ITME-SPEC.md) · [ITME pre-trade, exits and reallocation](trading/ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md) · [Portfolio accounting](trading/PORTFOLIO-ACCOUNTING.md) | Risk authority, pre-trade intelligence, thesis-aware position management, multi-factor exits, opportunity reallocation, protection and financial records |
| Fleet/governance | [Seven-domain traceability](governance/SEVEN-DOMAIN-TRACEABILITY.md) | Requirement-to-domain/component/contract/test/evidence mapping |
| Frontend | [UI architecture](frontend/UI-ARCHITECTURE.md) · [Design system](frontend/DESIGN-SYSTEM.md) · [Command Center and workspace specification](frontend/COMMAND-CENTER-AND-WORKSPACE-SPEC.md) | 20-module trading workstation, customizable layouts, safety semantics and accessibility |
| AI | [AI governance](ai/AI-GOVERNANCE.md) | Agent runtime, model lifecycle and tool authorization |
| AI engineering | [AI engineering package](ai/README.md) · [System architecture](ai/AI-SYSTEM-ARCHITECTURE.md) · [Agent specifications](ai/AI-AGENT-SPECIFICATIONS.md) · [Agent communication](ai/AGENT-COMMUNICATION-CONTRACTS.md) · [Model integration](ai/MODEL-INTEGRATION-SPECIFICATION.md) · [Inference APIs](ai/INFERENCE-API-CONTRACTS.md) · [Tool permissions](ai/AI-TOOL-PERMISSION-MATRIX.md) · [Context and memory](ai/CONTEXT-AND-MEMORY-ARCHITECTURE.md) · [Safety controls](ai/AI-SAFETY-CONTROLS.md) · [Model evaluation](ai/MODEL-EVALUATION-PROCEDURES.md) · [Decision audit](ai/AI-DECISION-AUDIT-SPECIFICATION.md) · [AI governance](ai/AI-GOVERNANCE.md) | Agent runtime, model/provider lifecycle, tool authorization, context isolation, evaluation and audit |
| Research | [AI integration reference review](research/AI-INTEGRATION-REFERENCE-REVIEW.md) · [Frontend trading workstation reference review](research/FRONTEND-TRADING-WORKSTATION-REFERENCE-REVIEW.md) · [Reverse-engineering plan](research/REVERSE-ENGINEERING-IMPLEMENTATION-PLAN.md) · [Reference analysis](research/REFERENCE-ENGINE-ANALYSIS.md) · [Component evaluation](research/REFERENCE-ENGINE-EVALUATION.md) · [Source review 2026-12-24](research/REFERENCE-ENGINE-SOURCE-REVIEW-2026-12-24.md) · [NautilusTrader review](research/NAUTILUSTRADER-ARCHITECTURE-REVIEW.md) · [Quantitative reference component mapping](research/QUANT-REFERENCE-COMPONENT-MAPPING.md) | Component mapping, source/license snapshots, security, test evidence and independent adaptation |
| Performance/reliability | [Performance, Latency, Throughput and Reliability](quality/PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md) | Stage-level SLOs, benchmark workloads, backpressure, broker-aware latency, degradation and recovery |
| Quality | [Validation](quality/VALIDATION-STRATEGY.md) · [Verification, validation and release strategy](quality/VALIDATION-STRATEGY.md) · [Broker testing and deployment](quality/BROKER-TESTING-DEPLOYMENT-SPEC.md) · [Deterministic simulation](quality/DETERMINISTIC-SIMULATION.md) | API contracts, paper trading, broker integration/reconciliation tests, fault simulation and controlled deployment |
| Security | [Threat model](security/THREAT-MODEL.md) · [Supply-chain assurance](security/SUPPLY-CHAIN-RELEASE.md) | Assets, threats, controls, SBOM and provenance |
| Operations/release | [Runbooks](operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md) · [Real-capital gates](operations/RELEASE-AND-REAL-CAPITAL-GATES.md) | Monitoring, incidents, recovery and LIVE authorization |
| Governance/delivery | [Claims and provenance](governance/CLAIMS-AND-PROVENANCE.md) · [Traceability](governance/TRACEABILITY.md) · [Roadmap](roadmap/ROADMAP.md) · [Engineering epics](roadmap/ENGINEERING-EPICS-AND-ACCEPTANCE.md) | Evidence, traceability, implementation dependencies and acceptance gates |

SRS defines requirements; SAD/C4/ADRs define architecture; component specs define ownership; API/event/schema docs define contracts; code/tests implement and verify; deployment/runbooks describe actual deployed behavior. A proposed document does not imply implementation. Conflicts require impact analysis and an ADR.

Status vocabulary is governed by [Documentation Governance](engineering/DOCUMENTATION-GOVERNANCE.md): Draft, Proposed, Approved, Implemented, Verified, Deprecated and Retired. These statuses are distinct; a green documentation CI run does not imply implementation, verification or production approval. Every implementation/verification claim must reference exact commit and evidence.

| Trading modes | [Trading Mode Orchestration](trading/TRADING-MODE-ORCHESTRATION-SPEC.md) | Manual/Assisted/Autonomous policy, authorization, single-action approval and human intervention |

| Audit and reconstruction | [Black Box Trade Recorder](audit/BLACK-BOX-TRADE-RECORDER-SPEC.md) | Tamper-evident trade lifecycle evidence, mission reconstruction, replay and reporting |
| Notifications and audio | [Intelligent Notifications and Audio](operations/INTELLIGENT-NOTIFICATION-AUDIO-SPEC.md) | Event semantics, audio profiles, critical routing, persistent inbox and escalation |

| Backend services | [Service and module specifications](backend/SERVICE-AND-MODULE-SPECIFICATIONS.md) | Service ownership, module boundaries, command contracts, lifecycle and extraction gates |
| Canonical trading database and ledger | [Canonical schema and persistence](data/SCHEMA-SPECIFICATION.md) | Integrated entity model, financial ledger invariants, transaction boundaries, reconciliation and recovery |
| Backend data | [Database and data models](backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md) | Storage authority, relational model, reference PostgreSQL DDL, consistency and migration controls |
| Backend APIs | [API and internal protocols](backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md) | REST endpoint inventory, idempotency, gRPC rules, errors and authorization tests |
| Streaming | [WebSocket and streaming](backend/WEBSOCKET-AND-STREAMING-SPECIFICATION.md) | Authenticated topics, event frames, sequence/replay, backpressure and semantic labels |
| Broker/messaging | [Broker adapter and internal messaging](backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md) | BrokerPort, authorization envelope, ambiguous submit, capabilities and event delivery |
| IAM/configuration | [Authentication, authorization and configuration](backend/IAM-AUTHORIZATION-AND-CONFIGURATION-SPECIFICATION.md) | OIDC, RBAC/ABAC, environment isolation, secret references and immutable config activation |
| Operations/recovery | [Observability, backup and recovery](backend/OBSERVABILITY-LOGGING-AND-RECOVERY-SPECIFICATION.md) | Logging, metrics, traces, backup tiers, restore procedures and recovery verification |


## Trading and quantitative engineering

The implementation specifications are indexed in [Trading & Quantitative Engineering](quant/README.md). The package defines the strategy SDK and lifecycle, signal pipeline, canonical trade intents, OMS/EMS, position management, deterministic risk and capital allocation, intelligent trade management, backtesting, simulation, validation, performance attribution and execution analytics. Strategies emit proposals; Risk Authority authorizes and reserves; OMS/EMS route; broker reconciliation establishes execution truth; accounting owns financial postings.


## Broker integration engineering

The Capital.com broker integration package is indexed in [Broker Integration Engineering](broker/README.md). Component-level reverse engineering is documented in [Broker Adapter Reference Component Review](research/BROKER-ADAPTER-REFERENCE-COMPONENT-REVIEW.md). It defines the adapter architecture, authentication/session lifecycle, endpoint and wire-schema mapping, instrument/market-data ingestion, execution and position synchronization, error/rate-limit/recovery policy, integration testing and independent LIVE activation gates. All unverified broker semantics remain `VERIFY_AGAINST_BROKER_SPEC`.


## Frontend and UX engineering

The [Frontend and UX Engineering Package](frontend/FRONTEND-UX-ENGINEERING-PACKAGE.md) defines frontend bounded contexts, trust boundaries, runtime topology and implementation standards. Supporting specifications cover [Information Architecture and User Journeys](frontend/INFORMATION-ARCHITECTURE-AND-USER-JOURNEYS.md), [Screen Specifications](frontend/SCREEN-SPECIFICATIONS.md), [Component Library](frontend/COMPONENT-LIBRARY-SPECIFICATION.md), [Design Tokens, Color, Typography and Iconography](frontend/DESIGN-TOKENS-COLOR-TYPOGRAPHY-ICONOGRAPHY.md), [Interaction, Responsive Layout and Accessibility](frontend/INTERACTION-RESPONSIVE-ACCESSIBILITY-SPEC.md), [State Management and UI-to-Backend Contracts](frontend/STATE-MANAGEMENT-AND-UI-BACKEND-CONTRACTS.md), and [Frontend Implementation and Acceptance](frontend/FRONTEND-IMPLEMENTATION-AND-ACCEPTANCE.md). Existing UI Architecture, Design System and Command Center specifications remain foundational and must be reconciled through ADRs where details differ.


## Notification engineering

The [Notification Architecture and Event Taxonomy](operations/NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md) defines bounded-context ownership, canonical event envelope, source authority, semantic stages, persistence and failure isolation. Supporting specifications define [Priority, Escalation and Delivery](operations/NOTIFICATION-PRIORITY-ESCALATION-AND-DELIVERY.md), [Audio Alert Catalog and Sound Mapping](operations/AUDIO-ALERT-CATALOG-AND-SOUND-MAPPING.md), [Visual Notification and Accessibility](operations/VISUAL-NOTIFICATION-AND-ACCESSIBILITY-SPEC.md), and [Notification API, Event and Preference Contracts](operations/NOTIFICATION-API-AND-PREFERENCE-CONTRACTS.md). The existing [Intelligent Notifications and Audio baseline](operations/INTELLIGENT-NOTIFICATION-AUDIO-SPEC.md) remains the parent overview. All documents are proposed specifications, not evidence of implementation or production operation.


The [Notification Reference-Engine Component Review](research/NOTIFICATION-REFERENCE-ENGINE-COMPONENT-REVIEW.md) records pinned source revisions, component-level architecture findings, inspected test paths, license screening, operational trade-offs and non-adoption decisions for NautilusTrader, LEAN, Freqtrade and Hummingbot.


## Complete visual design and architecture

The [Complete Visual Design and Architecture Package](visual/COMPLETE-VISUAL-DESIGN-AND-ARCHITECTURE.md) translates the platform architecture into system, domain, service, deployment, data-flow, event, broker, trading lifecycle, risk, AI and screen diagrams; workstation wireframes; all 20 screen contracts; component semantics; Light/Dark token grammar; notification/audio mapping; Black Box interface requirements; user journeys; and visual acceptance gates. Figma high-fidelity authoring remains pending access approval and is not claimed as complete.


## Interactive tool guidance and contextual help

The [Interactive Tool Guidance and Contextual Help Specification](frontend/INTERACTIVE-TOOL-GUIDANCE-AND-CONTEXTUAL-HELP-SPEC.md) defines stable help identities, tooltips, contextual descriptions, onboarding, tutorials, searchable versioned content, shortcuts, permission-aware documentation links, digest-bound action review, content governance, accessibility, security and acceptance criteria. Help is not authorization and cannot bypass command gates.


## Production software engineering standards

The [Production Software Engineering Standards](engineering/PRODUCTION-SOFTWARE-ENGINEERING-STANDARDS.md) define mandatory codebase qualities, architecture and typing rules, secure SDLC, testing evidence, observability, reliability, PR/release controls, technology decision dossiers and AI-generated code review. The [Production Engineering Reference Research](research/PRODUCTION-ENGINEERING-REFERENCE-RESEARCH.md) defines the continuing component-level review protocol for NautilusTrader, LEAN, Freqtrade and Hummingbot. Technology candidates remain unapproved until workload benchmarks, security/license review and an ADR justify selection. These specifications do not imply implementation or authorize broker account lifecycle changes, DEMO mutations or LIVE activation.


The [Performance and Reliability Reference-Engine Research Plan](research/PERFORMANCE-REFERENCE-ENGINE-RESEARCH.md) extends component-level reverse engineering across NautilusTrader, LEAN, Freqtrade and Hummingbot. It requires comparable workloads, pinned source, executed test evidence and license/security review; it does not authorize dependency adoption.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.5.0-proposed | 2026-12-24 | Updates current Markdown count, canonical position/event/database links and audit status. |
| 1.5.1-proposed | 2026-12-25 | Corrects four stale links to paths absent from the integration branch and routes readers to the current governance, position, validation and schema authorities. |
| 1.5.2-proposed | 2026-12-25 | Corrects snapshot-specific inventory counts and links the latest canonical branch inventory/discrepancy status; no claim of exhaustive audit completion. |
| 1.5.3-proposed | 2026-12-25 | Updates the discrepancy-register summary after pass 14: 62 records, 8 limited-scope resolved, 1 partial and 53 open. |


## Audit and governance records

- [Complete documentation audit](governance/AIR-DOC-AUDIT-001-COMPLETE-DOCUMENTATION-AUDIT.md)
- [Per-document review register](governance/AIR-DOC-AUDIT-002-PER-DOCUMENT-REVIEW-REGISTER.md)
- [Canonical inventory manifest](governance/AIR-DOC-AUDIT-003-CANONICAL-INVENTORY-MANIFEST.md)
- [Eight-document overlap reconciliation](governance/AIR-DOC-AUDIT-004-EIGHT-DOCUMENT-OVERLAP-RECONCILIATION.md)
- [Canonical integration-branch snapshot](governance/AIR-DOC-AUDIT-005-INTEGRATION-BRANCH-SNAPSHOT.md)
- [Core requirements and contract review](governance/AIR-DOC-AUDIT-006-CORE-REQUIREMENTS-AND-CONTRACT-REVIEW.md)
- [NautilusTrader v1.231.0 historical reverse-engineering record](research/AIR-NT-RE-003-NAUTILUSTRADER-V1-231-HISTORICAL-REVERSE-ENGINEERING.md)
