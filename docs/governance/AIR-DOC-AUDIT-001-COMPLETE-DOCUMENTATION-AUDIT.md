# AIR-DOC-AUDIT-001 — Complete Documentation Audit and Discrepancy Register

**Document ID:** AIR-DOC-AUDIT-001  
**Version:** 0.1.0-proposed  
**Status:** Baseline inventory established; substantive review in progress  
**Owner:** Engineering Governance / System Architecture  
**Repository:** `hossam-airbase/AirbaseTrader`  
**Branch:** `docs/nautilustrader-compatibility-audit`  
**Baseline branch:** `main`  
**Baseline commit:** `db7b5db9ba97fa6c8de99aeda71164d5af858e88`  
**Baseline tree:** `db7b5db9ba97fa6c8de99aeda71164d5af858e88`  
**Inventory method:** Git tree API, recursive, pinned to the baseline commit  
**Inventory counts:** 170 tree entries; 143 tracked blobs; 139 documentation/governance candidates; 136 Markdown files  
**Important limitation:** This version establishes the exhaustive path inventory from the baseline tree. It does not claim that every file's complete contents have been substantively reviewed. Version, dependencies, authority and defects remain explicitly pending until each file is inspected.

## 1. Purpose and audit rules

This register is the control record for the repository-wide documentation audit. It prevents the index or a selected set of architecture documents from being mistaken for the complete repository inventory.

Rules:

1. The pinned Git tree is the inventory authority for this audit snapshot.
2. A path is not excluded merely because it is a workflow, agent instruction, template or governance file; those can impose documentation or delivery requirements.
3. "Inventory-only" is not an approval, correctness, implementation or verification status.
4. A candidate authority shown below is a routing hint based on repository location, not a final authority decision.
5. Exact version/status/owner/dependencies are to be extracted from each document's metadata and reconciled with the governance standard.
6. No document is deleted or silently demoted due to overlap.
7. A finding is closed only when the correction, dependent-document impact, validation evidence and owner disposition are recorded.
8. No application code, trading behavior, broker configuration or production setting is in scope.

## 2. Inventory summary

| Metric | Baseline result |
|---|---:|
| Git tree entries (directories and files) | 170 |
| Tracked blobs | 143 |
| Documentation/governance candidates | 139 |
| Markdown files | 136 |
| Other included formats (YAML/workflow governance) | 3 |
| Baseline commit | `db7b5db9ba97fa6c8de99aeda71164d5af858e88` |

Included areas: root documentation, GitHub governance/templates/workflows, agent instructions, and all documentation under `docs/`.

## 3. Canonical authority candidates

These are initial authority candidates to be confirmed after content-level review:

| Subject | Candidate canonical authority | Supporting/derivative documents |
|---|---|---|
| Product mission and invariants | `docs/product/PRODUCT-CHARTER.md` and `docs/MASTER-ENGINEERING-MANDATE.md` (scope boundary to be reconciled) | README, SRS, completeness review |
| Requirements | `docs/requirements/SRS.md` | ENGINE-REQUIREMENTS, roadmap, traceability |
| System architecture | `docs/architecture/SAD.md` | C4, implementation baseline, component specs, ADRs |
| Technology choices | `docs/architecture/TECHNOLOGY.md` plus accepted ADRs | repository structure, engineering standards |
| Engine runtime | `docs/engine/ENGINE-ARCHITECTURE.md` | clock/replay, strategy parity, NautilusTrader research |
| OMS/EMS lifecycle | `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md` | execution, OMS/EMS quant specs, broker mapping, API/events |
| Logical schema | `docs/data/SCHEMA-SPECIFICATION.md` | backend database implementation guide, accounting model |
| Public API | `docs/interfaces/API-CONTRACTS.md` | backend internal protocols, frontend contracts |
| Event taxonomy | `docs/interfaces/EVENT-CONTRACTS.md` | notification, broker messaging, streaming, audit |
| Risk authority | `docs/trading/RISK-ITME.md` and the risk engine spec (single authority decision pending) | ITME, quant risk, allocation, strategy intent |
| Broker integration | `docs/broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md` | endpoint/schema, capability, auth, execution sync, recovery |
| AI authority | `docs/ai/AI-GOVERNANCE.md` | permissions, safety, agents, tool and audit contracts |
| Test/conformance | `docs/quality/VALIDATION-STRATEGY.md` | broker testing, deterministic simulation, performance |
| Documentation governance | `docs/engineering/DOCUMENTATION-GOVERNANCE.md` | consistency review, contract registry, traceability, claims |

Authority candidates do not override accepted ADRs or owner-approved decisions. Any conflict must be resolved by explicit decision record.

## 4. Document inventory and discrepancy register

**Column semantics:** Version and status are intentionally "Not yet extracted" / "Inventory-only" where a complete metadata/content review has not yet been performed. The area column is a candidate authority grouping only. Required corrections and dependencies are not guessed; they are recorded as pending review.

| Audit ID | Filename | Version | Current status | Authority candidate | Dependencies | Problems | Required corrections | Missing information | Required tests |
|---|---|---|---|---|---|---|---|---|---|
| AIR-DOC-0001 | `.github/ISSUE_TEMPLATE/engineering-task.yml` | Not yet extracted | Inventory-only | repository-governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0002 | `.github/PULL_REQUEST_TEMPLATE.md` | Not yet extracted | Inventory-only | repository-governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0003 | `.github/copilot-instructions.md` | Not yet extracted | Inventory-only | repository-governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0004 | `.github/workflows/ci.yml` | Not yet extracted | Inventory-only | repository-governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0005 | `.github/workflows/docs.yml` | Not yet extracted | Inventory-only | repository-governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0006 | `CONTRIBUTING.md` | Not yet extracted | Inventory-only | repository-governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0007 | `README.md` | Not yet extracted | Inventory-only | repository-governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0008 | `SECURITY.md` | Not yet extracted | Inventory-only | repository-governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0009 | `agent.md` | Not yet extracted | Inventory-only | repository-governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0010 | `docs/MASTER-ENGINEERING-MANDATE.md` | Not yet extracted | Inventory-only | MASTER-ENGINEERING-MANDATE.md authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0011 | `docs/PROJECT-COMPLETENESS-REVIEW.md` | Not yet extracted | Inventory-only | PROJECT-COMPLETENESS-REVIEW.md authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0012 | `docs/README.md` | Not yet extracted | Inventory-only | README.md authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0013 | `docs/ai/AGENT-COMMUNICATION-CONTRACTS.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0014 | `docs/ai/AI-AGENT-SPECIFICATIONS.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0015 | `docs/ai/AI-DECISION-AUDIT-SPECIFICATION.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0016 | `docs/ai/AI-GOVERNANCE.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0017 | `docs/ai/AI-SAFETY-CONTROLS.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0018 | `docs/ai/AI-SYSTEM-ARCHITECTURE.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0019 | `docs/ai/AI-TOOL-PERMISSION-MATRIX.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0020 | `docs/ai/CONTEXT-AND-MEMORY-ARCHITECTURE.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0021 | `docs/ai/INFERENCE-API-CONTRACTS.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0022 | `docs/ai/MODEL-EVALUATION-PROCEDURES.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0023 | `docs/ai/MODEL-INTEGRATION-SPECIFICATION.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0024 | `docs/ai/README.md` | Not yet extracted | Inventory-only | ai authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0025 | `docs/architecture/ADRs.md` | Not yet extracted | Inventory-only | architecture authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0026 | `docs/architecture/ARCHITECTURE-IMPLEMENTATION-BASELINE.md` | Not yet extracted | Inventory-only | architecture authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0027 | `docs/architecture/AUTONOMOUS-OPERATIONS-SPEC.md` | Not yet extracted | Inventory-only | architecture authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0028 | `docs/architecture/C4.md` | Not yet extracted | Inventory-only | architecture authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0029 | `docs/architecture/COMPONENT-SPECS.md` | Not yet extracted | Inventory-only | architecture authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0030 | `docs/architecture/DEPLOYMENT-AND-ENVIRONMENTS.md` | Not yet extracted | Inventory-only | architecture authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0031 | `docs/architecture/DOMAIN-MODEL.md` | Not yet extracted | Inventory-only | architecture authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0032 | `docs/architecture/REPOSITORY-STRUCTURE.md` | Not yet extracted | Inventory-only | architecture authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0033 | `docs/architecture/SAD.md` | Not yet extracted | Inventory-only | architecture authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0034 | `docs/architecture/TECHNOLOGY.md` | Not yet extracted | Inventory-only | architecture authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0035 | `docs/audit/BLACK-BOX-TRADE-RECORDER-SPEC.md` | Not yet extracted | Inventory-only | audit authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0036 | `docs/backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md` | Not yet extracted | Inventory-only | backend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0037 | `docs/backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md` | Not yet extracted | Inventory-only | backend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0038 | `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` | Not yet extracted | Inventory-only | backend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0039 | `docs/backend/IAM-AUTHORIZATION-AND-CONFIGURATION-SPECIFICATION.md` | Not yet extracted | Inventory-only | backend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0040 | `docs/backend/OBSERVABILITY-LOGGING-AND-RECOVERY-SPECIFICATION.md` | Not yet extracted | Inventory-only | backend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0041 | `docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md` | Not yet extracted | Inventory-only | backend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0042 | `docs/backend/WEBSOCKET-AND-STREAMING-SPECIFICATION.md` | Not yet extracted | Inventory-only | backend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0043 | `docs/broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0044 | `docs/broker/CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0045 | `docs/broker/CAPITAL-COM-AUTHENTICATION-SESSION-SPEC.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0046 | `docs/broker/CAPITAL-COM-CAPABILITY-MATRIX.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0047 | `docs/broker/CAPITAL-COM-ERROR-RATE-LIMIT-RECOVERY-SPEC.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0048 | `docs/broker/CAPITAL-COM-EXECUTION-AND-POSITION-SYNC-SPEC.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0049 | `docs/broker/CAPITAL-COM-INSTRUMENT-AND-MARKET-DATA-SPEC.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0050 | `docs/broker/CAPITAL-COM-INTEGRATION-PACKAGE.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0051 | `docs/broker/CAPITAL-COM-INTEGRATION-TEST-AND-LIVE-GATES.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0052 | `docs/broker/CAPITAL-COM.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0053 | `docs/broker/README.md` | Not yet extracted | Inventory-only | broker authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0054 | `docs/data/DATA-ARCHITECTURE.md` | Not yet extracted | Inventory-only | data authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0055 | `docs/data/SCHEMA-SPECIFICATION.md` | Not yet extracted | Inventory-only | data authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0056 | `docs/engine/CLOCK-EVENT-REPLAY.md` | Not yet extracted | Inventory-only | engine authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0057 | `docs/engine/ENGINE-ARCHITECTURE.md` | Not yet extracted | Inventory-only | engine authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0058 | `docs/engine/STRATEGY-SDK-PARITY.md` | Not yet extracted | Inventory-only | engine authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0059 | `docs/engineering/DOCUMENTATION-GOVERNANCE.md` | Not yet extracted | Inventory-only | engineering authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0060 | `docs/engineering/PRODUCTION-SOFTWARE-ENGINEERING-STANDARDS.md` | Not yet extracted | Inventory-only | engineering authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0061 | `docs/frontend/COMMAND-CENTER-AND-WORKSPACE-SPEC.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0062 | `docs/frontend/COMPONENT-LIBRARY-SPECIFICATION.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0063 | `docs/frontend/DESIGN-SYSTEM.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0064 | `docs/frontend/DESIGN-TOKENS-COLOR-TYPOGRAPHY-ICONOGRAPHY.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0065 | `docs/frontend/FRONTEND-IMPLEMENTATION-AND-ACCEPTANCE.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0066 | `docs/frontend/FRONTEND-UX-ENGINEERING-PACKAGE.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0067 | `docs/frontend/INFORMATION-ARCHITECTURE-AND-USER-JOURNEYS.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0068 | `docs/frontend/INTERACTION-RESPONSIVE-ACCESSIBILITY-SPEC.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0069 | `docs/frontend/INTERACTIVE-TOOL-GUIDANCE-AND-CONTEXTUAL-HELP-SPEC.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0070 | `docs/frontend/SCREEN-SPECIFICATIONS.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0071 | `docs/frontend/STATE-MANAGEMENT-AND-UI-BACKEND-CONTRACTS.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0072 | `docs/frontend/UI-ARCHITECTURE.md` | Not yet extracted | Inventory-only | frontend authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0073 | `docs/governance/CLAIMS-AND-PROVENANCE.md` | Not yet extracted | Inventory-only | governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0074 | `docs/governance/CONTRACT-REGISTRY.md` | Not yet extracted | Inventory-only | governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0075 | `docs/governance/DOCUMENTATION-CONSISTENCY-REVIEW-2026-12-24.md` | Not yet extracted | Inventory-only | governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0076 | `docs/governance/GLOSSARY.md` | Not yet extracted | Inventory-only | governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0077 | `docs/governance/INTERFACE-BOUNDARY-REGISTRY.md` | Not yet extracted | Inventory-only | governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0078 | `docs/governance/SEVEN-DOMAIN-TRACEABILITY.md` | Not yet extracted | Inventory-only | governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0079 | `docs/governance/TRACEABILITY.md` | Not yet extracted | Inventory-only | governance authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0080 | `docs/interfaces/API-CONTRACTS.md` | Not yet extracted | Inventory-only | interfaces authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0081 | `docs/interfaces/EVENT-CONTRACTS.md` | Not yet extracted | Inventory-only | interfaces authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0082 | `docs/markets/ADVANCED-CHARTING-ANALYTICS-SPEC.md` | Not yet extracted | Inventory-only | markets authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0083 | `docs/markets/DATA-CATALOG.md` | Not yet extracted | Inventory-only | markets authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0084 | `docs/markets/INSTRUMENT-MODEL.md` | Not yet extracted | Inventory-only | markets authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0085 | `docs/operations/AUDIO-ALERT-CATALOG-AND-SOUND-MAPPING.md` | Not yet extracted | Inventory-only | operations authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0086 | `docs/operations/INTELLIGENT-NOTIFICATION-AUDIO-SPEC.md` | Not yet extracted | Inventory-only | operations authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0087 | `docs/operations/NOTIFICATION-API-AND-PREFERENCE-CONTRACTS.md` | Not yet extracted | Inventory-only | operations authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0088 | `docs/operations/NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md` | Not yet extracted | Inventory-only | operations authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0089 | `docs/operations/NOTIFICATION-PRIORITY-ESCALATION-AND-DELIVERY.md` | Not yet extracted | Inventory-only | operations authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0090 | `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md` | Not yet extracted | Inventory-only | operations authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0091 | `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md` | Not yet extracted | Inventory-only | operations authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0092 | `docs/operations/VISUAL-NOTIFICATION-AND-ACCESSIBILITY-SPEC.md` | Not yet extracted | Inventory-only | operations authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0093 | `docs/product/PRODUCT-CHARTER.md` | Not yet extracted | Inventory-only | product authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0094 | `docs/quality/BROKER-TESTING-DEPLOYMENT-SPEC.md` | Not yet extracted | Inventory-only | quality authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0095 | `docs/quality/DETERMINISTIC-SIMULATION.md` | Not yet extracted | Inventory-only | quality authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0096 | `docs/quality/PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md` | Not yet extracted | Inventory-only | quality authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0097 | `docs/quality/VALIDATION-STRATEGY.md` | Not yet extracted | Inventory-only | quality authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0098 | `docs/quant/BACKTESTING-ARCHITECTURE.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0099 | `docs/quant/CAPITAL-ALLOCATION-SPECIFICATION.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0100 | `docs/quant/EXECUTION-ANALYTICS-SPECIFICATION.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0101 | `docs/quant/EXECUTION-MANAGEMENT-SPECIFICATION.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0102 | `docs/quant/INTELLIGENT-TRADE-MANAGEMENT-SPECIFICATION.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0103 | `docs/quant/ORDER-MANAGEMENT-SPECIFICATION.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0104 | `docs/quant/PERFORMANCE-ATTRIBUTION-MODELS.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0105 | `docs/quant/POSITION-MANAGEMENT-SPECIFICATION.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0106 | `docs/quant/README.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0107 | `docs/quant/RISK-ENGINE-SPECIFICATION.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0108 | `docs/quant/SIGNAL-PROCESSING-ARCHITECTURE.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0109 | `docs/quant/SIMULATION-SPECIFICATION.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0110 | `docs/quant/STRATEGY-LIFECYCLE-SPECIFICATION.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0111 | `docs/quant/STRATEGY-SDK-SPECIFICATION.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0112 | `docs/quant/STRATEGY-VALIDATION-PROCEDURES.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0113 | `docs/quant/TRADE-INTENT-CONTRACTS.md` | Not yet extracted | Inventory-only | quant authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0114 | `docs/requirements/ENGINE-REQUIREMENTS.md` | Not yet extracted | Inventory-only | requirements authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0115 | `docs/requirements/SRS.md` | Not yet extracted | Inventory-only | requirements authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0116 | `docs/research/AI-INTEGRATION-REFERENCE-REVIEW.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0117 | `docs/research/BROKER-ADAPTER-REFERENCE-COMPONENT-REVIEW.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0118 | `docs/research/FRONTEND-TRADING-WORKSTATION-REFERENCE-REVIEW.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0119 | `docs/research/NAUTILUSTRADER-ARCHITECTURE-REVIEW.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0120 | `docs/research/NOTIFICATION-REFERENCE-ENGINE-COMPONENT-REVIEW.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0121 | `docs/research/PERFORMANCE-REFERENCE-ENGINE-RESEARCH.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0122 | `docs/research/PRODUCTION-ENGINEERING-REFERENCE-RESEARCH.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0123 | `docs/research/QUANT-REFERENCE-COMPONENT-MAPPING.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0124 | `docs/research/REFERENCE-ENGINE-ANALYSIS.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0125 | `docs/research/REFERENCE-ENGINE-EVALUATION.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0126 | `docs/research/REFERENCE-ENGINE-SOURCE-REVIEW-2026-12-24.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0127 | `docs/research/REVERSE-ENGINEERING-IMPLEMENTATION-PLAN.md` | Not yet extracted | Inventory-only | research authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0128 | `docs/roadmap/ENGINEERING-EPICS-AND-ACCEPTANCE.md` | Not yet extracted | Inventory-only | roadmap authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0129 | `docs/roadmap/ROADMAP.md` | Not yet extracted | Inventory-only | roadmap authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0130 | `docs/security/SUPPLY-CHAIN-RELEASE.md` | Not yet extracted | Inventory-only | security authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0131 | `docs/security/THREAT-MODEL.md` | Not yet extracted | Inventory-only | security authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0132 | `docs/trading/EXECUTION.md` | Not yet extracted | Inventory-only | trading authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0133 | `docs/trading/ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md` | Not yet extracted | Inventory-only | trading authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0134 | `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md` | Not yet extracted | Inventory-only | trading authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0135 | `docs/trading/PORTFOLIO-ACCOUNTING.md` | Not yet extracted | Inventory-only | trading authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0136 | `docs/trading/POSITION-MANAGEMENT-ITME-SPEC.md` | Not yet extracted | Inventory-only | trading authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0137 | `docs/trading/RISK-ITME.md` | Not yet extracted | Inventory-only | trading authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0138 | `docs/trading/TRADING-MODE-ORCHESTRATION-SPEC.md` | Not yet extracted | Inventory-only | trading authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |
| AIR-DOC-0139 | `docs/visual/COMPLETE-VISUAL-DESIGN-AND-ARCHITECTURE.md` | Not yet extracted | Inventory-only | visual authority candidate | Cross-document references pending | Content review pending | Content review pending | Review dependencies and claims |

## 5. Existing findings requiring independent re-verification

The prior consistency review at `docs/governance/DOCUMENTATION-CONSISTENCY-REVIEW-2026-12-24.md` records DOC-001 through DOC-004 as documentation reconciliations completed in PR #19, while explicitly leaving owner approval, machine-readable contracts, migrations and executable verification pending. These are **claims in the existing review**, not independently revalidated conclusions in this audit.

| Finding | Existing reported disposition | Audit action |
|---|---|---|
| DOC-001 — competing order lifecycle definitions | Proposed canonical OMS Order and EMS ExecutionAttempt state machines; owner approval/runtime verification pending | Re-fetch all dependent docs and verify names, transitions, race behavior, event and schema mappings |
| DOC-002 — event taxonomy drift | Proposed canonical event IDs and schema versioning; schema/CI verification pending | Compare every producer/consumer and event payload reference; add machine-readable conformance |
| DOC-003 — multiple schema authorities | Logical schema authority designated; physical migration implementation pending | Verify logical model against all domain contracts and ledger/accounting; validate physical migration plan |
| DOC-004 — API boundary overlap | Interface boundary registry proposed; security enforcement pending | Verify public/internal/agent/strategy/broker trust boundaries and permissions |

## 6. Baseline discrepancy

The existing 2026-12-24 consistency review reports a baseline commit of `1100c8344f07bac5ce4cee179d200a242d692e7b` and 135 tracked files. The current audit baseline is `db7b5db9ba97fa6c8de99aeda71164d5af858e88`, containing 170 recursive tree entries and 143 blobs. This is not automatically a defect: the reviews may target different snapshots or counting methods. The earlier review's inventory and findings must be reconciled to the current pinned tree, and any changes since its baseline must be included.

## 7. Priority model

- **P0:** Potentially unsafe or materially incorrect live-execution, risk, financial-accounting, account lifecycle, security or recovery semantics.
- **P1:** Core engine, order/event/schema/broker contract mismatch or missing conformance behavior.
- **P2:** Requirements traceability, operational completeness, deployment, observability, performance and test evidence gaps.
- **P3:** Editorial, navigation, duplication and low-risk consistency defects.

Priority is assigned to findings, not inferred from a document's folder.

## 8. Audit completion gates

The inventory stage is complete for the pinned baseline. The full audit remains open until:

- All 139 listed paths are classified by actual content, including metadata, authority, dependencies and revision state.
- Every normative contract and major architecture claim is traced to one canonical authority.
- DOC-001 onward are independently revalidated against the current baseline.
- Every contradiction has a disposition: corrected, superseded by ADR, accepted with rationale, or unresolved with owner and due gate.
- All cross-references and diagrams are reconciled.
- All new documents are indexed and have traceability.
- Documentation checks execute against the final proposed branch.

## 9. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-proposed | 2026-12-25 | Established pinned recursive baseline inventory and audit controls; substantive review pending. |
