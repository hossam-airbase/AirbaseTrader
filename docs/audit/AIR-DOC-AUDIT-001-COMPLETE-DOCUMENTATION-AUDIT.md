# AIR-DOC-AUDIT-001 — Complete Documentation Audit and Discrepancy Register

**Document ID:** AIR-DOC-AUDIT-001  
**Version:** 0.23.0-audit-in-progress  
**Status:** Baseline inventory completed; per-document content verification and discrepancy closure in progress  
**Audit baseline:** `db7b5db9ba97fa6c8de99aeda71164d5af858e88` (`main`, 2026-12-24)  
**Scope:** Entire tracked repository tree; Markdown inventory plus repository governance, scripts and workflows  
**Authority:** Audit register only. Subject-matter authority remains with the canonical documents identified below.

## 1. Executive status

The recursive Git tree was retrieved at the exact baseline commit. It contains **170 tree entries**, comprising **143 tracked blobs**, including **136 Markdown files**, **4 repository scripts**, and **5 GitHub configuration/template/workflow files**. (The non-Markdown artifact table below contains seven paths because it also includes the four scripts and three workflow/template/configuration items separately; the tree count is the authoritative total.) No tree truncation was reported.

This is an inventory baseline, not a claim that all 136 Markdown files have already received line-by-line review. Document versions, statuses, owners, dependencies and specific defects are recorded as `NOT YET VERIFIED` where their full contents have not been inspected. Unknown metadata is not inferred from filenames. This distinction is mandatory to avoid fabricating audit evidence.

## 2. Baseline inventory

| Path | Artifact class | Canonical role / relationship | Priority | Version/status/owner/dependencies/content findings |
|---|---|---|---|---|
| `.github/PULL_REQUEST_TEMPLATE.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Metadata and line-level findings: **NOT YET VERIFIED**; inspect document header, revision history, links and normative references. |
| `.github/copilot-instructions.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Metadata and line-level findings: **NOT YET VERIFIED**; inspect document header, revision history, links and normative references. |
| `CONTRIBUTING.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Metadata and line-level findings: **NOT YET VERIFIED**; inspect document header, revision history, links and normative references. |
| `README.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Metadata and line-level findings: **NOT YET VERIFIED**; inspect document header, revision history, links and normative references. |
| `SECURITY.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Metadata and line-level findings: **NOT YET VERIFIED**; inspect document header, revision history, links and normative references. |
| `agent.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Metadata and line-level findings: **NOT YET VERIFIED**; inspect document header, revision history, links and normative references. |
| `docs/MASTER-ENGINEERING-MANDATE.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: links canonical position lifecycle and explicitly avoids alternate state names; Capital.com partial-close limitation recorded. |
| `docs/PROJECT-COMPLETENESS-REVIEW.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: records 136 baseline/142 current Markdown inventory and separates official Capital.com docs from selected-account DEMO evidence; not a production-readiness certificate. |
| `docs/README.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: current index reflects 142 Markdown files, new position/NT/DB/test specs and audit status. |
| `docs/ai/AGENT-COMMUNICATION-CONTRACTS.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: agent messages carry scoped proposal/context data only; position proposal binds canonical ID/version/watermark and cannot mutate state. |
| `docs/ai/AI-AGENT-SPECIFICATIONS.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: explicit agent/environment/tool scopes; LIVE_READ_ONLY is Airbase-side allowlist, not a broker read-only key; agents cannot execute or mutate positions. |
| `docs/ai/AI-DECISION-AUDIT-SPECIFICATION.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: immutable decision provenance includes model/prompt/tool/context digests and position identity/version/watermark for management proposals. |
| `docs/ai/AI-GOVERNANCE.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: deterministic Risk Authority, OMS/EMS and broker reconciliation retain authority; direct broker/position/account preference mutation forbidden. |
| `docs/ai/AI-SAFETY-CONTROLS.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: adds broker preference mutation and unconfirmed position/protection claims to forbidden agent behavior. |
| `docs/ai/AI-SYSTEM-ARCHITECTURE.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: model outputs remain untrusted; position state and broker identity remain canonical deterministic services. |
| `docs/ai/AI-TOOL-PERMISSION-MATRIX.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: direct broker, position mutation and account preference tools denied; ManagementProposal is proposal-only and Risk-gated. |
| `docs/ai/CONTEXT-AND-MEMORY-ARCHITECTURE.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: position/accounting evidence is fetched from scoped authoritative APIs, never inferred from conversation memory. |
| `docs/ai/INFERENCE-API-CONTRACTS.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: management proposal requires position ID/version/watermark/expiry and cannot create risk reservation or OMS/broker command. |
| `docs/ai/MODEL-EVALUATION-PROCEDURES.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: model promotion never grants broker access, position mutation, risk-policy privileges or LIVE authority. |
| `docs/ai/MODEL-INTEGRATION-SPECIFICATION.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: provider/model output is advisory; no model is broker truth, position state, risk authorization or execution permission. |
| `docs/ai/README.md` | AI governance | AI-GOVERNANCE + permission/communication contracts | P1 | Reviewed: AI package index preserves proposal-only intelligence plane and deterministic authority boundary; position analyst maps only to ManagementProposal. |
| `docs/architecture/ADRs.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Metadata assigned; ADR-020 re-pinned to NT RC11; other ADR content and supersession links require full review. |
| `docs/architecture/ARCHITECTURE-IMPLEMENTATION-BASELINE.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Reviewed: C4 stable IDs and canonical position lifecycle authority linked; environment/account immutability and broker-truth boundaries retained. |
| `docs/architecture/AUTONOMOUS-OPERATIONS-SPEC.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Reviewed: autonomous platform preserves Risk Authority, OMS/EMS and broker reconciliation boundaries; canonical position state link added. |
| `docs/architecture/C4.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Reviewed: eight C4 diagrams and four position state diagrams now have stable IDs, owners and canonical-source registry; full service-label parity review remains. |
| `docs/architecture/COMPONENT-SPECS.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Reviewed: Position Projection Service now owns AIR-EVT-POS-001..008 as read-model facts; OMS/EMS/Risk command ownership remains separate. |
| `docs/architecture/DEPLOYMENT-AND-ENVIRONMENTS.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Unique ID/version/status/owner metadata assigned; deployment provider/topology and environment isolation content review remains. |
| `docs/architecture/DOMAIN-MODEL.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Unique ID/version/status/owner metadata assigned; entity/event ownership reconciliation remains. |
| `docs/architecture/REPOSITORY-STRUCTURE.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Reviewed: clarifies Capital.com read-only discovery as Airbase client-side method/path allowlist; later DEMO/LIVE execution target is preserved. |
| `docs/architecture/SAD.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Unique ID/version/status/owner metadata assigned; full architecture content reconciliation remains. |
| `docs/architecture/TECHNOLOGY.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Unique ID/version/status/owner metadata assigned; RC11 evidence and Rust/Python decisions require full content review and owner approval. |
| `docs/audit/BLACK-BOX-TRADE-RECORDER-SPEC.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: canonical position events, broker dealId, affectedDeals fan-out and parent-intent lineage added. |
| `docs/backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md` | Data & backend | SCHEMA-SPECIFICATION + backend operational derivative | P0 | Reviewed at route/authority level: position management is proposal-only and broker routes remain private; complete payload schemas and auth negative tests pending. |
| `docs/backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md` | Data & backend | SCHEMA-SPECIFICATION + backend operational derivative | P0 | Reviewed: BrokerPort remains EMS-private; position close requires exact broker position identity, Risk authorization and dealReference confirmation; no undocumented partial close or account lifecycle mutation. |
| `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` | Data & backend | SCHEMA-SPECIFICATION + backend operational derivative | P0 | Partially reviewed: canonical entity naming reconciled to SCHEMA-SPECIFICATION v2.4; physical DDL, FK/index/retention and migration behavior remain pending. |
| `docs/backend/IAM-AUTHORIZATION-AND-CONFIGURATION-SPECIFICATION.md` | Data & backend | SCHEMA-SPECIFICATION + backend operational derivative | P0 | Reviewed: broker account lifecycle is not an Airbase permission; GET hedgingMode is read-only and PUT account preferences is prohibited; broker API key privilege limits recorded. |
| `docs/backend/OBSERVABILITY-LOGGING-AND-RECOVERY-SPECIFICATION.md` | Data & backend | SCHEMA-SPECIFICATION + backend operational derivative | P0 | Reviewed: replay is separated from live readiness; recovery requires broker snapshots, reconciliation and Risk Authority health; RPO/RTO/retention decisions remain. |
| `docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md` | Data & backend | SCHEMA-SPECIFICATION + backend operational derivative | P0 | Reviewed: Position Projection Service consumes canonical AIR-EVT-POS-001..008; remaining service contracts need full owner review. |
| `docs/backend/WEBSOCKET-AND-STREAMING-SPECIFICATION.md` | Data & backend | SCHEMA-SPECIFICATION + backend operational derivative | P0 | Reviewed: streaming position topics carry canonical fact IDs, source watermark and correction lineage; commands remain off the stream; payload schema tests pending. |
| `docs/broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md` | Broker integration | Broker capability registry / adapter spec | P0 | Reviewed: broker-neutral port and EMS ownership clarified; broker-specific position identity/capabilities remain evidence-gated. |
| `docs/broker/CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md` | Broker integration | Broker capability registry / adapter spec | P0 | Reviewed against official API docs 2026-12-24: GET/PUT/DELETE position routes, hedgingMode observation and asynchronous dealReference/affectedDeals mapping recorded; DEMO conformance pending. |
| `docs/broker/CAPITAL-COM-AUTHENTICATION-SESSION-SPEC.md` | Broker integration | Broker capability registry / adapter spec | P0 | Reviewed against official docs: REST session idle expiry, token lifecycle and no documented read-only API-key class; Airbase client-side allowlist and DEMO tests pending. |
| `docs/broker/CAPITAL-COM-CAPABILITY-MATRIX.md` | Broker integration | Broker capability registry / adapter spec | P0 | Reviewed: official route/session/account-mode/quota facts separated from selected-account DEMO behavior; partial close is not documented and is not assumed. |
| `docs/broker/CAPITAL-COM-ERROR-RATE-LIMIT-RECOVERY-SPEC.md` | Broker integration | Broker capability registry / adapter spec | P0 | Reviewed against official docs: per-endpoint 10 rps, documented POST quotas and WebSocket limits recorded; runtime throttle/reconnect tests pending. |
| `docs/broker/CAPITAL-COM-EXECUTION-AND-POSITION-SYNC-SPEC.md` | Broker integration | Broker capability registry / adapter spec | P0 | Reviewed: dealId/affectedDeals lineage and dealReference confirmation mapped; canonical CLOSED requires broker evidence; partial close unsupported by documented route set. |
| `docs/broker/CAPITAL-COM-INSTRUMENT-AND-MARKET-DATA-SPEC.md` | Broker integration | Broker capability registry / adapter spec | P0 | Reviewed: source/receive time, sequence, freshness and no-synthetic market-fact requirements clarified; official instrument schema and DEMO fixtures pending. |
| `docs/broker/CAPITAL-COM-INTEGRATION-PACKAGE.md` | Broker integration | Broker capability registry / adapter spec | P0 | Reviewed: official API source findings and dated verification record added; selected account/instrument and DEMO behavior remain pending. |
| `docs/broker/CAPITAL-COM-INTEGRATION-TEST-AND-LIVE-GATES.md` | Broker integration | Broker capability registry / adapter spec | P0 | Reviewed: partial-close test now requires rejection without full-close fallback; selected account/instrument and full DEMO/live gates remain. |
| `docs/broker/CAPITAL-COM.md` | Broker integration | Broker capability registry / adapter spec | P0 | Unique ID/version/status/owner metadata assigned; broker-specific claims remain unverified against official spec and DEMO evidence. |
| `docs/broker/README.md` | Broker integration | Broker capability registry / adapter spec | P0 | Reviewed: broker package index now separates official API facts from DEMO evidence; links to capability, auth, execution and LIVE gate specs. |
| `docs/data/DATA-ARCHITECTURE.md` | Data & backend | SCHEMA-SPECIFICATION + backend operational derivative | P0 | Unique ID/version/status/owner metadata assigned; full alignment with SCHEMA-SPECIFICATION and data flow remains. |
| `docs/data/SCHEMA-SPECIFICATION.md` | Data & backend | SCHEMA-SPECIFICATION + backend operational derivative | P0 | Field-level logical schema reviewed and reconciled to AIR-DB-001 v0.6; physical migrations, FK/index/retention proof remain pending. |
| `docs/engine/CLOCK-EVENT-REPLAY.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Reviewed: RC11 state-only replay semantics and independent broker reconciliation/Risk Authority startup barrier added; runtime fault-injection tests pending. |
| `docs/engine/ENGINE-ARCHITECTURE.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Reviewed and reconciled to NautilusTrader RC11 component mapping; final stable release review and implementation benchmark evidence pending. |
| `docs/engine/STRATEGY-SDK-PARITY.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Reviewed: on_position receives a read-only broker-reconciled projection with position identity/version/watermark/mode/freshness; strategies remain intent-only. |
| `docs/engineering/DOCUMENTATION-GOVERNANCE.md` | Documentation governance | DOCUMENTATION-GOVERNANCE + registries | P0 | Reviewed: artifact lifecycle, capability maturity and finding-ID namespace policy defined; all-doc metadata CI expansion remains pending. |
| `docs/engineering/PRODUCTION-SOFTWARE-ENGINEERING-STANDARDS.md` | Documentation governance | DOCUMENTATION-GOVERNANCE + registries | P0 | Reviewed: account preservation, financial authority, execution truth, environment isolation and evidence invariants align with canonical specifications. |
| `docs/frontend/COMMAND-CENTER-AND-WORKSPACE-SPEC.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: command center remains a read-model/command client; one-click actions are Risk-gated proposals, not direct broker calls. |
| `docs/frontend/COMPONENT-LIBRARY-SPECIFICATION.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: PositionSummary now renders canonical ID/mode/state/version/watermark/freshness; protection status remains broker-confirmed. |
| `docs/frontend/DESIGN-SYSTEM.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: canonical position and account-mode labels are text-bearing semantic states, never color-only. |
| `docs/frontend/DESIGN-TOKENS-COLOR-TYPOGRAPHY-ICONOGRAPHY.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: adds canonical position, account-mode and protection token families. |
| `docs/frontend/FRONTEND-IMPLEMENTATION-AND-ACCEPTANCE.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: E2E acceptance includes netting/hedging, protection, corrections and unsupported Capital.com partial-close rejection. |
| `docs/frontend/FRONTEND-UX-ENGINEERING-PACKAGE.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: frontend remains presentation/proposal client and renders canonical broker-reconciled position projections only. |
| `docs/frontend/INFORMATION-ARCHITECTURE-AND-USER-JOURNEYS.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: J6 binds to canonical position ID/version/watermark and gates partial close on explicit broker capability. |
| `docs/frontend/INTERACTION-RESPONSIVE-ACCESSIBILITY-SPEC.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: close request/dealReference never renders flat; CLOSED and ACTIVE_CONFIRMED require broker-reconciled facts. |
| `docs/frontend/INTERACTIVE-TOOL-GUIDANCE-AND-CONTEXTUAL-HELP-SPEC.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: help content cannot imply unsupported partial close, broker read-only keys or broker preference mutation. |
| `docs/frontend/SCREEN-SPECIFICATIONS.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: Positions screen includes broker identity, account mode, aggregate version/watermark, freshness and canonical CLOSED rules. |
| `docs/frontend/STATE-MANAGEMENT-AND-UI-BACKEND-CONTRACTS.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: canonical position/protection UI states, freshness, safe actions and accessibility rules added; E2E implementation/tests pending. |
| `docs/frontend/UI-ARCHITECTURE.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: position views consume AIR-EVT-POS-001..008 and canonical projections; UI cannot assert broker state. |
| `docs/governance/CLAIMS-AND-PROVENANCE.md` | Documentation governance | DOCUMENTATION-GOVERNANCE + registries | P0 | Reviewed: NautilusTrader source attribution now links to RC11 source report; no implementation/performance adoption claims inferred. |
| `docs/governance/CONTRACT-REGISTRY.md` | Documentation governance | DOCUMENTATION-GOVERNANCE + registries | P0 | Reviewed: API 1.3, event 2.2 and schema 2.4 canonical versions registered; owner approvals and machine-readable schemas pending. |
| `docs/governance/DOCUMENTATION-CONSISTENCY-REVIEW-2026-12-24.md` | Documentation governance | DOCUMENTATION-GOVERNANCE + registries | P0 | Reviewed: DOC-001..008 dispositions updated; multiple items remain partial pending owner approval, machine-readable contracts and implementation evidence. |
| `docs/governance/GLOSSARY.md` | Documentation governance | DOCUMENTATION-GOVERNANCE + registries | P0 | Reviewed: adds canonical NETTING/HEDGING/UNKNOWN, dealId/dealReference/affectedDeals, source watermark, CLOSED and protection vocabulary. |
| `docs/governance/INTERFACE-BOUNDARY-REGISTRY.md` | Documentation governance | DOCUMENTATION-GOVERNANCE + registries | P0 | Reviewed: position projection and proposal-only management boundaries added; IAM/route permission tests pending. |
| `docs/governance/SEVEN-DOMAIN-TRACEABILITY.md` | Documentation governance | DOCUMENTATION-GOVERNANCE + registries | P0 | Metadata/identity reviewed; duplicate Document ID corrected to AIRBASE-GOV-TRACE-7DOM-001; full content traceability review pending. |
| `docs/governance/TRACEABILITY.md` | Documentation governance | DOCUMENTATION-GOVERNANCE + registries | P0 | Reviewed: POS-001..018 mapped to events/schema/tests; REQ-POS-001..005 proposed; full atomic traceability remains incomplete. |
| `docs/interfaces/API-CONTRACTS.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Reviewed: position projection and proposal-only management semantics added; OpenAPI payload baseline and auth tests pending. |
| `docs/interfaces/EVENT-CONTRACTS.md` | Architecture & interfaces | SAD/ADRs + engine architecture + API/event contracts | P0 | Reviewed: AIR-EVT-POS-001..008 registered with canonical event-type grammar; machine-readable payload schemas and consumer contracts pending. |
| `docs/markets/ADVANCED-CHARTING-ANALYTICS-SPEC.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: trade overlays correlate chart coordinates to canonical broker-reconciled position events; chart is not execution truth. |
| `docs/markets/DATA-CATALOG.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: dataset provenance and source/receive timestamps retained; gaps/corrections remain explicit rather than synthetic. |
| `docs/markets/INSTRUMENT-MODEL.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: account/instrument capability is explicit; Capital.com partial close not enabled from current documented API. |
| `docs/operations/AUDIO-ALERT-CATALOG-AND-SOUND-MAPPING.md` | Operations & security | Runbooks, release gates, threat model and supply-chain controls | P1 | Reviewed: sound IDs are presentation-only; position close cue maps only to AIR-EVT-POS-005 after broker-confirmed zero and reconciliation. |
| `docs/operations/INTELLIGENT-NOTIFICATION-AUDIO-SPEC.md` | Operations & security | Runbooks, release gates, threat model and supply-chain controls | P1 | Reviewed: notification/audio semantics mapped to AIR-EVT-POS-001..008; replay silent by default and close sound requires confirmed closure. |
| `docs/operations/NOTIFICATION-API-AND-PREFERENCE-CONTRACTS.md` | Operations & security | Runbooks, release gates, threat model and supply-chain controls | P1 | Reviewed: notification APIs cannot mutate positions, broker preferences or account lifecycle; source event IDs must resolve through canonical event registry. |
| `docs/operations/NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md` | Operations & security | Runbooks, release gates, threat model and supply-chain controls | P1 | Reviewed: notification bounded context consumes but does not redefine canonical position events; maps all AIR-EVT-POS-001..008. |
| `docs/operations/NOTIFICATION-PRIORITY-ESCALATION-AND-DELIVERY.md` | Operations & security | Runbooks, release gates, threat model and supply-chain controls | P1 | Reviewed: position discrepancy, correction, protection and closed events map to deterministic severity/priority; no delivery path mutates trading. |
| `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md` | Operations & security | Runbooks, release gates, threat model and supply-chain controls | P1 | Unique ID/version/status/owner metadata assigned; full runbook operational validation and command binding remain. |
| `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md` | Operations & security | Runbooks, release gates, threat model and supply-chain controls | P1 | Unique ID/version/status/owner metadata assigned; final release evidence and owner approval remain. |
| `docs/operations/VISUAL-NOTIFICATION-AND-ACCESSIBILITY-SPEC.md` | Operations & security | Runbooks, release gates, threat model and supply-chain controls | P1 | Reviewed: truthful position labels require source authority/freshness; CLOSED is only AIR-EVT-POS-005 after broker-confirmed zero. |
| `docs/product/PRODUCT-CHARTER.md` | Product & requirements | SRS + product charter | P0 | Reviewed: product scope remains automated trading platform with verified initial Capital.com execution scope; corporate claims require owner/legal approval. |
| `docs/quality/BROKER-TESTING-DEPLOYMENT-SPEC.md` | Quality & testing | VALIDATION-STRATEGY + broker/performance specs | P1 | Reviewed: read-only DEMO discovery is an Airbase client-side allowlist, not a broker read-only API key; separate DEMO execution and LIVE gates retained. |
| `docs/quality/DETERMINISTIC-SIMULATION.md` | Quality & testing | VALIDATION-STRATEGY + broker/performance specs | P1 | Reviewed: adds canonical NETTING/HEDGING/UNKNOWN position scenarios and rejects Capital.com partial-close fallback; replay has no broker side effects. |
| `docs/quality/PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md` | Quality & testing | VALIDATION-STRATEGY + broker/performance specs | P1 | Reviewed: SLOs remain provisional hypotheses pending reproducible workload benchmarks; no measured performance claims accepted. |
| `docs/quality/VALIDATION-STRATEGY.md` | Quality & testing | VALIDATION-STRATEGY + broker/performance specs | P1 | Reviewed: canonical position state test authority added alongside OMS/EMS; unsupported Capital.com partial close must reject. |
| `docs/quant/BACKTESTING-ARCHITECTURE.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: backtest is a reproducible modelled experiment, not broker evidence or production approval; replay cannot emit external side effects. |
| `docs/quant/CAPITAL-ALLOCATION-SPECIFICATION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: allocation reservations remain distinct from risk authorization; revoked allocations do not close existing positions. |
| `docs/quant/EXECUTION-ANALYTICS-SPECIFICATION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: execution analytics distinguishes observed facts from slippage/market-impact estimates and cannot alter execution. |
| `docs/quant/EXECUTION-MANAGEMENT-SPECIFICATION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: position-scoped execution attempts and broker-confirmed projection update rules added; implementation and contract tests pending. |
| `docs/quant/INTELLIGENT-TRADE-MANAGEMENT-SPECIFICATION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: ITM is proposal/planning only; Risk Authority, OMS/EMS and broker reconciliation retain execution/state authority. |
| `docs/quant/ORDER-MANAGEMENT-SPECIFICATION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: OMS position-management boundary and broker-confirmed close semantics added; implementation and owner acceptance pending. |
| `docs/quant/PERFORMANCE-ATTRIBUTION-MODELS.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: attribution uses immutable ledger and broker-confirmed execution evidence; estimates and report restatements remain separate. |
| `docs/quant/POSITION-MANAGEMENT-SPECIFICATION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: duplicate position lifecycle states removed; canonical state authority delegated to AIR-TRD-POSITION-STATE-001; broker capability gates generic partial close. |
| `docs/quant/README.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: quant package authority map updated to link canonical position lifecycle separately from position management domain behavior. |
| `docs/quant/RISK-ENGINE-SPECIFICATION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: position-aware account-mode, residual quantity, protection, freshness and zero-crossing checks added; implementation/tests pending. |
| `docs/quant/SIGNAL-PROCESSING-ARCHITECTURE.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: event-time/source sequence, deterministic feature snapshots and no future-data leakage requirements align with replay and market data contracts. |
| `docs/quant/SIMULATION-SPECIFICATION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: simulation fills/positions are not broker facts; Capital.com DEMO integration is distinct from paper broker. |
| `docs/quant/STRATEGY-LIFECYCLE-SPECIFICATION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: strategy pause/quarantine revokes strategy grants only and never liquidates positions or mutates broker account lifecycle. |
| `docs/quant/STRATEGY-SDK-SPECIFICATION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: strategy position events are read-only canonical facts; no direct broker, OMS or position mutation authority. |
| `docs/quant/STRATEGY-VALIDATION-PROCEDURES.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: strategy promotion requires staged validation/DEMO soak and immutable artifact evidence; no single metric grants LIVE authority. |
| `docs/quant/TRADE-INTENT-CONTRACTS.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: TradeIntent is immutable proposal, not order/approval/reservation; direct broker path prohibited. |
| `docs/requirements/ENGINE-REQUIREMENTS.md` | Product & requirements | SRS + product charter | P0 | Reviewed: REQ-POS-001..005 added as proposed atomic position requirements; remaining requirement population/approval pending. |
| `docs/requirements/SRS.md` | Product & requirements | SRS + product charter | P0 | Unique ID and owner metadata assigned; links to detailed engine requirements and traceability added; full SRS content review remains. |
| `docs/research/AI-INTEGRATION-REFERENCE-REVIEW.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: links completed NautilusTrader RC11 source audit; LEAN/Freqtrade/Hummingbot and agent adoption audits remain open. |
| `docs/research/BROKER-ADAPTER-REFERENCE-COMPONENT-REVIEW.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: links pinned NautilusTrader RC11 source evidence; other reference engines and adapter adoption decisions remain open. |
| `docs/research/FRONTEND-TRADING-WORKSTATION-REFERENCE-REVIEW.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: reference patterns only; canonical UI state/freshness/safe-action contract governs position rendering. |
| `docs/research/NAUTILUSTRADER-ARCHITECTURE-REVIEW.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: historical high-level review explicitly superseded for source claims by pinned RC11 AIR-NT-RE-002 and AIR-NT-COMPAT-001. |
| `docs/research/NOTIFICATION-REFERENCE-ENGINE-COMPONENT-REVIEW.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: historical reference-engine source pins are not current adoption evidence; no code/dependency adoption approved. |
| `docs/research/PERFORMANCE-REFERENCE-ENGINE-RESEARCH.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: NT RC11 source review linked; comparative benchmark execution remains pending and no performance claims accepted. |
| `docs/research/PRODUCTION-ENGINEERING-REFERENCE-RESEARCH.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: NT RC11 source review linked; all other engine audits, security/license checks and benchmarks remain gated. |
| `docs/research/QUANT-REFERENCE-COMPONENT-MAPPING.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: NautilusTrader source status updated to RC11 inspected; other engine source/test audits remain pending. |
| `docs/research/REFERENCE-ENGINE-ANALYSIS.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: NautilusTrader license claim aligned to pinned RC11 LGPL-3.0-only; source-level report linked; other projects remain repository-level snapshots. |
| `docs/research/REFERENCE-ENGINE-EVALUATION.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: links RC11 NautilusTrader source report; LEAN/Freqtrade/Hummingbot source and reproducible spikes remain. |
| `docs/research/REFERENCE-ENGINE-SOURCE-REVIEW-2026-12-24.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: historical preliminary review marked superseded for NautilusTrader by AIR-NT-RE-002; other engine audits pending. |
| `docs/research/REVERSE-ENGINEERING-IMPLEMENTATION-PLAN.md` | Research | Evidence-backed reference evaluation; non-normative | P1 | Reviewed: NautilusTrader RC11 pinned source audit linked; final stable release and other-engine audits remain. |
| `docs/roadmap/ENGINEERING-EPICS-AND-ACCEPTANCE.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: broker discovery is client-side read-only allowlist, account preferences immutable, and partial-close capability gated. |
| `docs/roadmap/ROADMAP.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Unique ID/version/status/owner metadata assigned; D0 documentation gate and downstream schedule reconciliation remain. |
| `docs/security/SUPPLY-CHAIN-RELEASE.md` | Operations & security | Runbooks, release gates, threat model and supply-chain controls | P1 | Reviewed: signing, provenance, SBOM, dependency/license and release controls remain proposed; certification and executed evidence pending. |
| `docs/security/THREAT-MODEL.md` | Operations & security | Runbooks, release gates, threat model and supply-chain controls | P1 | Unique ID/version/status/owner metadata assigned; deployment-specific threat analysis and security approval remain. |
| `docs/trading/EXECUTION.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: historical execution overview defers order/attempt lifecycle to canonical OMS/EMS state machines and position lifecycle to AIR-TRD-POSITION-STATE-001. |
| `docs/trading/ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: pre-trade and exit decisions remain proposals; partial exits/stop changes require Risk Authority and broker confirmation. |
| `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: canonical OMS order and EMS attempt lifecycle remains separate from position lifecycle; position state authority linked. |
| `docs/trading/PORTFOLIO-ACCOUNTING.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: position state authority and double-entry immutable ledger invariants added; golden accounting fixtures and owner review pending. |
| `docs/trading/POSITION-MANAGEMENT-ITME-SPEC.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: ITME proposal behavior linked to canonical position state; strategy/AI cannot mutate broker position or bypass Risk Authority. |
| `docs/trading/RISK-ITME.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: generic PARTIAL_CLOSE is a proposal only; Capital.com partial close is unsupported by current documented API and cannot fall back to full close. |
| `docs/trading/TRADING-MODE-ORCHESTRATION-SPEC.md` | Trading & quantitative | Canonical OMS/EMS, Risk, Portfolio, ITME and Strategy contracts | P0 | Reviewed: mode controls decision origin/approval only; it does not change broker account identity or canonical position lifecycle. |
| `docs/visual/COMPLETE-VISUAL-DESIGN-AND-ARCHITECTURE.md` | Repository governance / supporting | Root/area index or workflow guidance | P2 | Reviewed: visual diagrams must match canonical position states and registered diagram authority. |

## 3. Non-Markdown repository artifacts

| Path | Type | Audit treatment |
|---|---|---|
| `.github/ISSUE_TEMPLATE/engineering-task.yml` | GitHub governance/template | Inspect as executable documentation governance; do not treat successful static checks as runtime conformance. |
| `.github/workflows/ci.yml` | CI workflow | Inspect as executable documentation governance; do not treat successful static checks as runtime conformance. |
| `.github/workflows/docs.yml` | CI workflow | Inspect as executable documentation governance; do not treat successful static checks as runtime conformance. |
| `scripts/check_contract_compatibility.py` | Repository validation script | Inspect as executable documentation governance; do not treat successful static checks as runtime conformance. |
| `scripts/check_doc_impact.py` | Repository validation script | Inspect as executable documentation governance; do not treat successful static checks as runtime conformance. |
| `scripts/check_docs.py` | Repository validation script | Inspect as executable documentation governance; do not treat successful static checks as runtime conformance. |
| `scripts/check_repo_policy.py` | Repository validation script | Inspect as executable documentation governance; do not treat successful static checks as runtime conformance. |

## 4. Canonical subject-matter authority map

| Subject | Canonical authority | Supporting / derivative artifacts |
|---|---|---|
| Product mission and requirements | `docs/product/PRODUCT-CHARTER.md`, `docs/requirements/SRS.md` | Master mandate, completeness review, roadmap |
| System architecture and decisions | `docs/architecture/SAD.md`, `docs/architecture/ADRs.md` | C4, domain model, component specs, deployment |
| Engine runtime | `docs/engine/ENGINE-ARCHITECTURE.md` (to be reconciled with new NT compatibility specification) | Clock/replay, Strategy SDK parity, research |
| Rust/Python technology selection | `docs/architecture/TECHNOLOGY.md` plus accepted ADRs | Production engineering standards, reference research |
| Public REST API | `docs/interfaces/API-CONTRACTS.md` | Backend API/internal protocol document (protocol and internal operations only) |
| Events | `docs/interfaces/EVENT-CONTRACTS.md` | Streaming and notification contracts |
| Logical database schema | `docs/data/SCHEMA-SPECIFICATION.md` | Backend database operational guide; portfolio ledger semantics |
| Broker adapter and Capital.com | `docs/broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md` | Capability, authentication, endpoint, market data, execution and test documents |
| OMS/EMS order lifecycle | `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md` (canonical lifecycle candidate; verify all derivatives) | Quant OMS/EMS specifications, broker execution sync |
| Risk Authority | `docs/trading/RISK-ITME.md` and `docs/quant/RISK-ENGINE-SPECIFICATION.md` require ownership reconciliation | Capital allocation, ITME and strategy intents |
| Position management / ITME | `docs/trading/POSITION-MANAGEMENT-ITME-SPEC.md` and `docs/trading/ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md` | Quant position management and ITME |
| AI permissions and governance | `docs/ai/AI-GOVERNANCE.md` | Tool matrix, safety, agent and communication contracts |
| Validation and release | `docs/quality/VALIDATION-STRATEGY.md` | Broker test, performance, deterministic simulation, live gates |
| Operations and security | `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md`, `docs/security/THREAT-MODEL.md` | Observability, supply chain, release gates |

Canonical roles above are provisional where two documents jointly define overlapping semantics. The audit must resolve this with explicit ownership tables and ADRs rather than silently deleting or demoting content.

## 5. Discrepancies established from the baseline review

**Finding-ID namespace correction:** The earlier audit draft reused `DOC-001` through `DOC-008`, which collide with the pre-existing `DOC-001` through `DOC-010` findings in `docs/governance/DOCUMENTATION-CONSISTENCY-REVIEW-2026-12-24.md`. The pre-existing consistency-review identifiers are retained unchanged as historical, stable finding IDs. Findings owned by this repository inventory/audit are renamed `AIR-AUD-001` through `AIR-AUD-008`. Do not cite an unqualified `DOC-00x` identifier across documents. This namespace correction is itself a governance finding and supersedes the ambiguous labels in earlier audit revisions.

| ID | Severity | Finding | Evidence / impact | Required action | Status |
|---|---|---|---|---|---|
| AIR-AUD-001 | High | Prior repository-wide review's file counts do not match the current audited tree description. | Existing consistency review states 135 tracked files / 130 docs; this baseline has 143 blobs / 136 Markdown files. It also references an earlier baseline SHA. | Reconcile counts and review-baseline references; retain historical review as historical evidence. | OPEN |
| AIR-AUD-002 | Critical | NautilusTrader source-level evidence was explicitly out of scope in the existing NT review. | Existing `docs/research/NAUTILUSTRADER-ARCHITECTURE-REVIEW.md` calls itself public-documentation analysis, not source audit. | Supersede its evidence limitation with pinned source-level report and compatibility matrix; retain as historical overview. | IN PROGRESS |
| AIR-AUD-003 | High | Rust/Python architecture remains a proposed direction and is not mapped to pinned NT v2 contracts. | SAD, TECHNOLOGY and ENGINE-ARCHITECTURE defer final commitment to benchmark/FFI spike. | Add precise runtime/interface mapping, ownership, thread/process semantics and compatibility tests. | IN PROGRESS |
| AIR-AUD-004 | High | Database ownership is split across canonical logical schema, backend physical guidance, execution facts and portfolio ledger semantics. | Existing docs explicitly identify `SCHEMA-SPECIFICATION.md` as logical schema authority and backend DDL as derivative/incomplete. | Preserve one canonical entity dictionary; add ledger semantics and source-of-truth rules; reconcile fields and FK relationships. | OPEN |
| AIR-AUD-005 | High | OMS, EMS, Risk and Portfolio definitions exist across several files and need cross-contract proof. | Quant, trading, broker and backend docs cover overlapping order, execution, reservation, position and accounting concerns. | Create responsibility matrix and state/event traceability; validate every transition against contracts. | OPEN |
| AIR-AUD-006 | High | Documentation governance checks are structural and explicitly lack full payload/runtime compatibility. | Governance standard lists OpenAPI payload, JSON Schema/AsyncAPI, migration runner, diagram conformance and model-checked state machine checks as pending. | Keep pending gaps explicit; define conformance additions and do not report absent checks as passing. | OPEN |
| AIR-AUD-007 | High | Existing source review and compatibility conclusions cannot be treated as pinned implementation evidence. | Existing research references rolling docs and asks for future pinning. | Pin exact tag and commit; attach paths, test references and disposition to each NT finding. | IN PROGRESS |

## 6. Per-document audit record schema

For each document, the detailed review record SHALL include: repository path; stable document ID; declared version; declared status; owner; canonical/derivative role; authoritative subject; dependencies and dependents; source revision; identified contradiction or omission; required correction; linked requirement/API/event/schema/state-machine IDs; required verification tests; priority; reviewer; review date; and disposition.

Where an existing document omits a field, record `NOT DECLARED`. Where a field has not yet been checked, record `NOT YET VERIFIED`. Do not substitute inferred values.

## 7. Audit workflow and exit criteria

1. Extract and verify document metadata for every inventory row.
2. Read each document's complete normative content and revision history.
3. Extract all requirement, API, event, entity, state and ADR identifiers.
4. Build duplicate/contradiction/dependency graph.
5. Compare canonical owners and derivatives.
6. Assign every finding an owner, priority, corrective action and test.
7. Update documents in place where possible; supersede only with traceable ADR.
8. Run documentation, link, identifier, contract and diagram checks.
9. Reconcile inventory counts against the final commit tree.

## 8. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-audit-baseline | 2026-12-24 | Captured complete recursive baseline inventory, provisional canonical map and verified initial discrepancies. |
| 0.2.0-audit-in-progress | 2026-12-24 | Recorded new audit deliverables, source-level review expansion and updated discrepancy disposition. |
| 0.3.0-audit-in-progress | 2026-12-24 | Recorded risk-bypass/inferred-fill compatibility deviations and CI evidence for the expanded compatibility matrix. |
| 0.4.0-audit-in-progress | 2026-12-24 | Added AIR-AUD-008 and registered the netting/hedging position lifecycle specification and D0 roadmap gate. |
| 0.5.0-audit-in-progress | 2026-12-24 | Reconciled historical tree counts, corrected finding-ID namespace collision, and recorded concrete database/event/state traceability gaps. |
| 0.6.0-audit-in-progress | 2026-12-24 | Updated AIR-AUD-002..008 dispositions after source-level TWAP/Python/event-store inspection, logical schema entity reconciliation and position event registration. |
| 0.7.0-audit-in-progress | 2026-12-24 | Completed another field-level database reconciliation pass and aligned schema/traceability registry versions. |
| 0.8.0-audit-in-progress | 2026-12-24 | Re-pinned the NautilusTrader evidence to v2.0.0rc11 and recorded the 28-path source/blob comparison and RC11-specific deviations. |
| 0.9.0-audit-in-progress | 2026-12-24 | Completed another key-attribute reconciliation across AIR-DB-001, SCHEMA-SPECIFICATION, contract registry and traceability; schema baseline advanced to 2.4.0. |
| 0.10.0-audit-in-progress | 2026-12-24 | Records successful documentation/contract CI evidence and upgrades governance automation finding to partially resolved while retaining payload/migration/diagram/model-checking gaps. |
| 0.11.0-audit-in-progress | 2026-12-24 | Adds AIR-AUD-009 for repository-wide document metadata/identity gaps; resolves duplicate seven-domain traceability ID and adds metadata to key canonical documents. |
| 0.12.0-audit-in-progress | 2026-12-24 | Updates per-document inventory dispositions and records successful documentation/contract CI runs. |
| 0.13.0-audit-in-progress | 2026-12-24 | Updates DOC/AIR-AUD-008 with official Capital.com hedgingMode/dealId/confirmation evidence and records undocumented partial close as unsupported by current API documentation. |
| 0.14.0-audit-in-progress | 2026-12-24 | Records additional component/service/IAM/WebSocket/replay/glossary/broker-gate reconciliations and updates per-document audit dispositions. |
| 0.15.0-audit-in-progress | 2026-12-24 | Reconciles quant Position Management lifecycle to canonical position state authority and records additional ITME, intent, allocation, backtesting and execution-analytics reviews. |
| 0.16.0-audit-in-progress | 2026-12-24 | Records architecture baseline, autonomous operations, observability, market-data, SDK parity, engineering standards, claims, product charter and quant attribution/signal review results. |
| 0.17.0-audit-in-progress | 2026-12-24 | Completes initial P0 review of broker/quant indexes, simulation, strategy lifecycle/SDK/validation, execution overview, Risk/ITME and trading-mode orchestration. |
| 0.18.0-audit-in-progress | 2026-12-24 | Reviews AI agent communication, identity, decision audit, governance, safety, tool permissions, context, inference API and model evaluation; assigns unique IDs and owner metadata. |
| 0.19.0-audit-in-progress | 2026-12-24 | Reviews model integration, broker deployment/test gates, deterministic simulation, validation, performance SLOs, reference-engine research and supply-chain release controls. |
| 0.20.0-audit-in-progress | 2026-12-24 | Reviews AI/notification indexes and notification contracts, aligns position alerts with AIR-EVT-POS-001..008, and records remaining research-reference status. |
| 0.21.0-audit-in-progress | 2026-12-24 | Completes the initial P2 review of master/product/audit, frontend UX, market-data/instrument and roadmap/visual design documents. |
| 0.22.0-audit-in-progress | 2026-12-24 | Records first-pass dispositions for all 136 baseline documents (70 P0, 38 P1, 22 P2) and distinguishes initial review coverage from full semantic approval. |
| 0.23.0-audit-in-progress | 2026-12-24 | Updates exact successful CI evidence to branch head d8ba43f and records repository-wide change-impact validation for 132 files. |


## 9. Audit workstream change set after baseline

The baseline inventory above remains immutable evidence for commit `db7b5db9ba97fa6c8de99aeda71164d5af858e88`. The documentation-audit branch has since added the following controlled documents; these are not counted in the 136-file baseline inventory rows:

| New document | Purpose | Review status |
|---|---|---|
| `docs/audit/AIR-DOC-AUDIT-001-COMPLETE-DOCUMENTATION-AUDIT.md` | This inventory and discrepancy register | Inventory baseline established; content review continues |
| `docs/research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md` | Pinned NautilusTrader source inspection | RC11 source-level review covers 28 pinned source paths with blob SHAs and test-source names; no tests/builds/benchmarks executed; final stable 2.0.x and provenance verification pending. |
| `docs/engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md` | Normative compatibility mapping and differential test requirements | Proposed 41-case differential compatibility matrix against RC11; no subsystem certified and no test executed. |
| `docs/data/AIR-DB-001-UNIFIED-TRADING-DATABASE-AND-FINANCIAL-LEDGER.md` | Integrated relational model and ledger semantics | Entity names/key fields reconciled to schema v2.4; full FK/cardinality/index/source-fact reference and physical migration review pending. |
| `docs/quality/AIR-TEST-002-ENGINE-CONFORMANCE-AND-DIFFERENTIAL-TESTING.md` | Engine conformance and test acceptance criteria | 41 differential conformance cases specified, including position/replay cases; tests not implemented or executed. |
| `docs/trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md` | Canonical position lifecycle, netting/hedging and protection state machines | 18 POS acceptance tests and four registered diagrams; event/schema/UI mappings added; broker account mode and position-ID semantics remain unverified. |

Updated in place: `docs/README.md`, `docs/architecture/ADRs.md`, `docs/research/NAUTILUSTRADER-ARCHITECTURE-REVIEW.md`, `docs/engine/ENGINE-ARCHITECTURE.md`, `docs/architecture/C4.md`, `docs/architecture/TECHNOLOGY.md`, `docs/architecture/ADRs.md`, `docs/data/SCHEMA-SPECIFICATION.md`, OMS/EMS and portfolio accounting references, `docs/trading/POSITION-MANAGEMENT-ITME-SPEC.md`, and `docs/roadmap/ROADMAP.md`. The historical NautilusTrader review now points to the pinned source report and compatibility specification.

Verified current branch tree: 176 entries, 149 tracked blobs and 142 Markdown files (recursive tree not truncated). This is 6 additional Markdown files and 6 additional blobs over the 136-Markdown/143-blob baseline.

## 10. Updated discrepancy status

| ID | Updated status | Evidence / remaining work |
|---|---|---|
| AIR-AUD-001 | RESOLVED | Snapshot counts reconciled: historical review baseline `1100c8344f07bac5ce4cee179d200a242d692e7b` = 162 tree entries / 135 blobs / 130 Markdown; audit baseline `db7b5db9ba97fa6c8de99aeda71164d5af858e88` = 170 / 143 / 136; current branch = 176 / 149 / 142. Counts differ because baselines differ, not because the tree report is inconsistent. Finding-ID collision with the pre-existing DOC-001..010 series is resolved by the AIR-AUD namespace. |
| AIR-AUD-002 | PARTIALLY RESOLVED | Source evidence is now re-pinned to latest published `v2.0.0rc11` commit `94490f6e9c61db83253c19a082f45c4ab1079772`; 28 major source paths were compared against rc9. Revalidated kernel/runtime, Trader lifecycle, MessageBus, Cache, Clock, Data/Execution/Risk/Portfolio engines, OrderFactory, Strategy, Component, Backtest, TWAP, Python bridge, reconciliation and event-store replay. Remaining: final stable 2.0.x review, custom algorithm plugin lifecycle, complete GIL/no-GIL and wheel matrix, filesystem/power-loss durability and full backend/retention review. Test names were inspected; no third-party tests were run. |
| AIR-AUD-003 | PARTIALLY RESOLVED | ADR-020 and compatibility matrix define the proposed Rust/Python boundary. Pinned reference facts now include PyO3 0.30.1, maturin 1.16.0 and Python >=3.13,<3.16, plus single-thread/unsendable callback behavior. Airbase build/FFI benchmarks, supported ABI targets, callback isolation and crash tests remain unverified; no final stack lock. |
| AIR-AUD-004 | PARTIALLY RESOLVED — FIELD MAPPING IMPROVED | AIR-DB-001 and SCHEMA-SPECIFICATION now share canonical table names and aligned key fields for broker account, orders, execution attempts, broker facts, position projections, ledger, and reconciliation. The schema includes environment profile, capability snapshot, allocation/protection, portfolio snapshot, ledger account/transaction/entry, financing/commission facts and agent decisions. Remaining: complete FK/cardinality/index/retention review, explicit typed source-fact reference design, per-currency golden fixtures, and physical migration/owner approval. |
| AIR-AUD-005 | PARTIALLY RESOLVED | OMS/EMS/Risk/Portfolio ownership remains separated. Position lifecycle facts now map to registered `AIR-EVT-POS-001..008` event IDs, position-mode schema fields and POS-001..018 acceptance scenarios. Remaining: machine-readable event payloads, API/UI projections, all producer/consumer ownership, and complete transition-to-requirement-to-schema-to-test traceability. |
| AIR-AUD-006 | PARTIALLY RESOLVED | Current branch documentation integrity and Airbase CI pass. `check_docs.py` validates 42 required artifacts, 212 requirement definitions, 44 canonical event types, 24 service names and 19 public routes; `check_contract_compatibility.py` reports 0 removed/renamed, 7 added event types and 11 added logical schema entities; `check_doc_impact.py` passes 31 changed files. Pending: full OpenAPI payload compatibility, machine-readable event JSON Schema/AsyncAPI, physical migration ordering/checksums, generated diagram conformance and model-checked state machines. |
| AIR-AUD-007 | PARTIALLY RESOLVED | Latest published prerelease pinned (`v2.0.0rc11`, commit `94490f6e9c61db83253c19a082f45c4ab1079772`); annotated tag object reports unsigned/unverified. Final stable 2.0.x re-review, independent provenance verification and complete transitive license/SBOM review remain open. |
| AIR-AUD-008 | PARTIALLY RESOLVED | Position lifecycle document adds netting/hedging/protection diagrams and 18 tests; it maps to `position_projection` and `AIR-EVT-POS-001..008`. Capital.com official docs now verify `hedgingMode` read via GET preferences, permanent `dealId`, GET/DELETE position routes, PUT protection amendment and `dealReference`/`affectedDeals` confirmation. Selected DEMO/LIVE mode values, close/reconcile behavior, hedge isolation, protection constraints and DEMO evidence remain open; partial close is not documented and is not assumed. |
| AIR-AUD-009 | PARTIALLY RESOLVED | Duplicate `AIRBASE-GOV-TRACE-001` is corrected: `SEVEN-DOMAIN-TRACEABILITY.md` now uses `AIRBASE-GOV-TRACE-7DOM-001`. Added IDs and owner/version/status/last-reviewed metadata to core architecture, deployment, technology, data, broker, requirements, trading, operations, security, roadmap and RC11/position/ledger/conformance specifications. Remaining supporting docs still have missing identity/owner/version metadata; CI currently checks 42 required artifacts rather than all controlled Markdown files. |


## 13. Current branch and verification status

- Audit baseline: `db7b5db9ba97fa6c8de99aeda71164d5af858e88`.
- Documentation branch: `docs/air-nt-compatibility-audit-2026-12-24`.
- Source-review expansion commit: `f1f688a55197e4f96f7a04205b768995f4292e33`.
- Audit status update commit: `2860b7e8554555b1d19411cc9dac3552df908b10`.
- Pull request: [#20](https://github.com/hossam-airbase/AirbaseTrader/pull/20), draft, not merged.
- Previous audited head `2860b7e8554555b1d19411cc9dac3552df908b10`: Documentation integrity and Airbase CI passed (runs 51647127033 and 51647126957).
- Compatibility hardening commit `0f6a0ccd7220ff7d52c7b517ea495b354fcfa4a5` adds explicit no-risk-bypass, inferred-fill and snapshot-correction deviations plus three tests (NT-COMP-034..036). Documentation integrity run 51647231360 and Airbase CI run 51647231276 both passed on that head. These are repository governance checks, not trading runtime or NautilusTrader differential tests.
- The audit remains incomplete: all baseline files are inventoried, but full per-document metadata extraction and line-level content review for all 136 baseline Markdown documents are not yet complete.


## 14. Additional discrepancy AIR-AUD-008 — position account modes

| ID | Severity | Finding | Evidence / impact | Required action | Status |
|---|---|---|---|---|---|
| AIR-AUD-008 | High | Existing OMS/EMS and ITME documents did not define complete independent netting and hedging position lifecycle state machines. | Initial review found order/attempt diagrams but no netting/hedging aggregation state machines. | Canonical position lifecycle spec created; netting/hedging/protection/partial/full close/correction/reconciliation diagrams added; event IDs and schema mapping registered; broker mode verification remains open. | PARTIALLY RESOLVED |
| AIR-AUD-009 | High | Repository-wide document identity and metadata are inconsistent outside the 42 CI-required artifacts. | Full 142-Markdown header scan found a duplicate `AIRBASE-GOV-TRACE-001` ID in TRACEABILITY.md and SEVEN-DOMAIN-TRACEABILITY.md, plus multiple canonical documents without standalone Document ID, version or owner metadata. | Assign unique IDs and owner/version/status/last-reviewed metadata to all controlled documents; explicitly classify index/contributor/history artifacts; extend CI uniqueness/metadata validation from 42 required artifacts to all controlled `docs/**/*.md`; maintain complete dependency/related-spec/test/priority records in the audit inventory. | PARTIALLY RESOLVED |

Created `docs/trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md` with four state diagrams and 18 acceptance tests. The document is proposed; broker capability, event registry and database constraints remain unverified. The position specification is now registered in `docs/README.md` and linked from the ITME position-management specification.


## 15. Latest CI evidence and remaining automated governance gaps

Verified on branch head `d8ba43f4ac371830b2ec16e70701ad2e209d72e7`:

| Workflow | Run ID | Result | Evidence |
|---|---:|---|---|
| Documentation integrity | 51659120214 | PASS | `scripts/check_docs.py`; 42 required artifacts, 212 requirement definitions, 44 canonical event types, 24 services, 19 public routes |
| Airbase CI | 51659120223 | PASS | Repository policy PASS; documentation integrity PASS; API route compatibility 0 removed/0 added; event catalogue 0 removed/renamed and 7 added; logical schema 0 removed/renamed and 11 added; PR impact validation PASS for 132 files |

The CI job explicitly reports these gates as PENDING: PostgreSQL migration ordering because the migration root is not implemented; API payload-level compatibility because no approved OpenAPI baseline exists; event payload compatibility because machine-readable JSON Schema/AsyncAPI definitions are absent. No application runtime tests, NautilusTrader tests, broker DEMO tests or performance benchmarks were run.



## 16. AIR-AUD-009 metadata scan evidence

The recursive Markdown scan covered all 142 files on the current branch. It confirmed that metadata completeness is not uniform: some normative documents contain standalone Document ID/version/status but omit owner or last-reviewed fields; several supporting documents and architecture overviews omit one or more of Document ID, version and status. The 42-artifact CI allowlist therefore does not yet enforce the governance standard across the full documentation tree.

The duplicate ID was corrected by changing `SEVEN-DOMAIN-TRACEABILITY.md` to `AIRBASE-GOV-TRACE-7DOM-001`; `TRACEABILITY.md` retains `AIRBASE-GOV-TRACE-001`. Metadata was added to key canonical architecture, deployment, technology, data, broker, requirements, trading, operations, security, roadmap and current audit/compatibility artifacts. This is a partial remediation, not a claim that all 142 documents now satisfy metadata policy.

**Next audit action:** complete the per-file metadata/authority/dependency/related-spec/problems/corrections/missing-information/tests/priority record, then expand automated metadata/ID validation to every controlled Markdown file while excluding explicitly classified contributor templates and generated/historical artifacts.


## 17. Repository-wide first-pass coverage and remaining depth

The initial inventory baseline contains 136 Markdown documents: 70 P0, 38 P1 and 22 P2. Each of the 136 baseline inventory rows now has a first-pass disposition; no row remains marked `NOT YET VERIFIED`. The current branch contains 142 Markdown files after the six independent engineering specifications were added and separately registered.

**Interpretation:** a first-pass disposition is not the same as full line-by-line technical approval. Several rows explicitly record partial review, metadata-only correction, official-document verification without DEMO evidence, or owner approval still pending. The audit remains IN PROGRESS until each file's detailed authority/dependency/related-spec/findings/corrections/missing-information/test/priority record is complete, all cross-document definitions are reconciled, and required owners approve the canonical contracts.

The current governance CI validates 42 required artifacts. AIR-AUD-009 remains PARTIALLY RESOLVED because metadata/ID validation has not yet been expanded to every controlled Markdown artifact. Full semantic link/diagram/model-checking, machine-readable API/event payload validation, PostgreSQL migration ordering and broker DEMO evidence remain open.
