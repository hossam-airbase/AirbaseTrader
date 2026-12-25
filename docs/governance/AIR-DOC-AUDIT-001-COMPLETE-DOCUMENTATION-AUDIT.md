# AIR-DOC-AUDIT-001 — Complete Documentation Audit and Discrepancy Register

**Document ID:** AIR-DOC-AUDIT-001  
**Version:** 0.40.0-proposed  
**Status:** Proposed audit baseline integrated for controlled review; 142/142 pinned baseline paths have first-pass records and documented deep-review coverage is partial; exhaustive content review, discrepancy closure, semantic validation and owner approval remain incomplete  
**Owner:** Engineering Governance / System Architecture  
**Repository:** `hossam-airbase/AirbaseTrader`  
**Source branch:** `docs/nautilustrader-compatibility-audit`  
**Integration branch:** `docs/airbase-canonical-integration-2026-12-25`  
**Baseline branch:** `main`  
**Baseline commit:** `db7b5db9ba97fa6c8de99aeda71164d5af858e88`  
**Baseline tree:** `db7b5db9ba97fa6c8de99aeda71164d5af858e88`  
**Inventory method:** Git tree API, recursive; baseline and branch-head inventories recorded separately  
**Baseline inventory counts:** 170 tree entries; 143 tracked blobs; 139 documentation/governance candidates; 136 Markdown files. **Source-branch inventory at recorded snapshot:** 174 tree entries; 147 tracked blobs; 143 candidates; 140 Markdown files; 3 YAML files. **Canonical integration-branch snapshot:** see AIR-DOC-AUDIT-005, pinned to commit `4ae064289303f8bf74ddd45d16ca34b0a4fd0ada`.  
**Important limitation:** The baseline tree has 142 candidate paths and AIR-DOC-AUDIT-002 records a first-pass inventory/review record for every path. This is record coverage, not exhaustive line-by-line review, approval or discrepancy closure; semantic cross-reference, contract, diagram and runtime validation remain incomplete.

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

The baseline figures below are historical and must not be presented as the current branch inventory. The original audit baseline snapshot is pinned to `842da3333ec5d3618e89fb57b01bc10d49d0d744` (142 candidates). The latest branch-head snapshot recorded for this revision is pinned to `bd3c0072e73e8f1c6174d313f15a7ad4b5384e7d` (143 candidates, including the post-snapshot AIR-DOC-AUDIT-002 register). Subsequent audit-document edits are content-only and do not change inventory cardinality.

| Metric | Baseline result | Original audit snapshot | Latest branch head |
|---|---:|
| Git tree entries (directories and files) | 170 | 173 | 174 |
| Tracked blobs | 143 | 146 | 147 |
| Documentation/governance candidates | 139 | 142 | 143 |
| Markdown files | 136 | 139 | 140 |
| YAML files | 3 | 3 | 3 |
| Other included formats (YAML/workflow governance) | 3 | 3 | 3 |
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

**Column semantics and reconciliation note:** This table preserves the original inventory-screening snapshot. Its "Not yet extracted" / "Inventory-only" values describe what was known at initial inventory capture; they are not the current first-pass review status. AIR-DOC-AUDIT-002 is the authoritative row-level first-pass register for the 142 baseline candidates and records observed metadata, purpose/authority, dependencies, initial findings and verification gaps. A first-pass record does not imply exhaustive content review, approval or semantic validation. The area column remains a candidate authority grouping only. Required corrections and dependencies are not guessed; they are recorded as pending review.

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


## 10. Current-branch inventory reconciliation

The baseline inventory remains pinned to `main` commit `db7b5db9ba97fa6c8de99aeda71164d5af858e88` (139 documentation/governance candidates: 136 Markdown and 3 YAML). The audit branch adds three new Markdown artifacts and updates existing files.

**Current audit-branch snapshot:** `docs/nautilustrader-compatibility-audit`, latest verified head `655e9c8b7b49288a7337a1278b2dbcdaf13da0ec`. The inventory count was calculated from the recursive tree and remains 142 candidates at this head.

| Metric | Baseline main | Current audit branch |
|---|---:|---:|
| Recursive tree entries | 170 | 173 |
| Tracked blobs | 143 | 146 |
| Documentation/governance candidates | 139 | 142 |
| Markdown candidates | 136 | 139 |
| YAML candidates | 3 | 3 |
| Newly created documents | — | 3 |

The 142 current candidates comprise 139 Markdown files and three YAML files. The current snapshot includes the three new artifacts: this audit register, AIR-NT-RE-002 and AIR-NT-COMPAT-001. The inventory is exhaustive for the defined candidate extensions; it is not a claim that every file has passed substantive engineering review.

## 11. Content-review findings — cross-document discrepancies

The following findings are based on direct reads of the current branch's normative documents, contract registries, state-machine specifications, broker specifications, governance artifacts and the pinned NautilusTrader source report. They supersede the earlier inventory-only placeholders where a concrete finding is stated. Findings remain open until the correction and its dependent artifacts are validated.

### AIR-DOC-F-001 — Mandatory metadata is not consistently applied

**Priority:** P2  
**Affected documents:** `docs/architecture/ADRs.md`, `SAD.md`, `C4.md`, `TECHNOLOGY.md`, `DOMAIN-MODEL.md`, `docs/data/DATA-ARCHITECTURE.md`, `docs/trading/RISK-ITME.md`, `docs/trading/PORTFOLIO-ACCOUNTING.md`, `docs/trading/EXECUTION.md`, `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md`, `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md`, `docs/ai/AI-GOVERNANCE.md`, `docs/security/THREAT-MODEL.md`, and other files whose headers omit one or more required fields.

**Evidence:** The governance standard requires stable ID, semantic version, status, owner, last-reviewed date, canonical authority (where derivative), product/release baseline and change history. Several architecture/operational authority documents have only a status line or no controlled metadata. Examples include SAD's inline baseline/status, C4 without a document identity header, TECHNOLOGY with only a candidate-stack status, and ADRs without a document-level version/owner/review header.

**Required correction:** Add a consistent metadata block to every controlled artifact. ADRs need stable ADR IDs and per-decision status; the ADR collection also needs document-level owner/revision metadata. Do not invent approval or review dates; use `Not yet reviewed` only if governance explicitly permits it, otherwise keep status proposed and record the missing owner review.

**Dependencies/tests:** Documentation metadata linter; duplicate-ID check; missing-owner/status/version/review-date report.

### AIR-DOC-F-002 — Technology decision status is inconsistent across architecture artifacts

**Priority:** P1  
**Affected documents:** `TECHNOLOGY.md`, `SAD.md`, `ENGINE-ARCHITECTURE.md`, `ARCHITECTURE-IMPLEMENTATION-BASELINE.md`, `REPOSITORY-STRUCTURE.md`, ADR-008 and ADR-010, engineering standards.

**Evidence:** TECHNOLOGY correctly calls the stack a candidate and says it is not locked. SAD and ENGINE-ARCHITECTURE describe a preferred/proposed Rust-native core and Python edge. REPOSITORY-STRUCTURE describes a target layout. ADR-010 records a Rust/Python direction. These are not necessarily incompatible, but their status language can be read as a committed technology selection despite the explicit benchmark/FFI qualification gates.

**Required correction:** Make the shared decision status explicit: Rust core/Python strategy interface is a proposed target direction, not an approved production bill of materials or implemented runtime. Keep the control-plane language, IPC topology, deployment split, FFI choice and crate adoption open until approved ADRs and benchmark evidence exist.

**Dependencies/tests:** ADR decision-state cross-check; architecture text consistency test; benchmark evidence links required before changing status.

### AIR-DOC-F-003 — Risk Authority has multiple overlapping normative homes

**Priority:** P1  
**Affected documents:** `docs/trading/RISK-ITME.md`, `docs/quant/RISK-ENGINE-SPECIFICATION.md`, `docs/quant/CAPITAL-ALLOCATION-SPECIFICATION.md`, `docs/trading/ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md`, `docs/quant/INTELLIGENT-TRADE-MANAGEMENT-SPECIFICATION.md`, `docs/quant/POSITION-MANAGEMENT-SPECIFICATION.md`.

**Evidence:** RISK-ITME combines a concise Risk Authority definition with ITME behavior and quantitative inputs. RISK-ENGINE-SPECIFICATION defines the risk domain aggregates and engineering baseline. Capital Allocation also describes reservations/utilization. ITME documents describe management proposals and risk gates. The responsibilities are mostly consistent, but no single approved authority map explicitly distinguishes the canonical risk-policy/reservation contract from capital-budget allocation and position-management proposal logic.

**Required correction:** Proposed authority split for owner approval: RISK-ENGINE-SPECIFICATION owns RiskRequest/RiskDecision/RiskPolicyVersion/RiskReservation semantics; CAPITAL-ALLOCATION-SPECIFICATION owns allocation budgets and transfers but cannot grant exposure; RISK-ITME is a concise overview/entry point; ITME specifications own proposals only and must call Risk Authority for any exposure-affecting action. Record the decision in ADR and update all links.

**Dependencies/tests:** Atomic reservation concurrency tests, cross-domain permission tests, AI/ITME cannot authorize test, and glossary/contract registry alignment.

### AIR-DOC-F-004 — ITME specification hierarchy needs an explicit canonical contract

**Priority:** P1  
**Affected documents:** `POSITION-MANAGEMENT-ITME-SPEC.md`, `ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md`, `quant/INTELLIGENT-TRADE-MANAGEMENT-SPECIFICATION.md`, `trading/RISK-ITME.md`, `quant/POSITION-MANAGEMENT-SPECIFICATION.md`.

**Evidence:** The active-position document states ITME is a decision service, not an order router. The pre-trade/exit/reallocation document says it extends position-management ITME and RISK-ITME. The quantitative ITM specification describes advisory/planning logic. The Position Management specification separately owns position projections. The distinction is reasonable but the top-level ownership/precedence is spread across prose and not registered as one contract family.

**Required correction:** Explicitly designate Position Management as owner of broker-reconciled position projections; ITME as owner of thesis/management assessment and proposals; Risk Authority as owner of permission and reservations; OMS/EMS as owner of order/dispatch; Reconciliation as owner of broker fact comparison. Link the detailed pre-trade/exit/reallocation addendum to the base ITME spec without duplicating state transitions or risk rules.

**Dependencies/tests:** Position/ITME proposal contract tests; stale-position rejection; requested-vs-confirmed protection; no direct order dispatch.

### AIR-DOC-F-005 — Canonical schema is designated, but cross-domain coverage still needs proof

**Priority:** P1  
**Affected documents:** `data/SCHEMA-SPECIFICATION.md`, `backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md`, `data/DATA-ARCHITECTURE.md`, `trading/PORTFOLIO-ACCOUNTING.md`, `interfaces/EVENT-CONTRACTS.md`, OMS/EMS and reconciliation specifications.

**Evidence:** SCHEMA-SPECIFICATION explicitly claims canonical logical schema and migration authority. The backend database specification explicitly declares itself derivative. Data Architecture lists the key entities and transaction invariants. Portfolio Accounting references canonical `broker_execution_fact` and says it owns posting rules, not a competing execution-fact schema. This is a good authority direction. However, the complete relational model still needs an entity-by-entity foreign-key and invariant crosswalk against orders, attempts, broker facts, positions, reservations, protection, financing, commissions, corrections, reconciliation and double-entry postings.

**Required correction:** Keep SCHEMA-SPECIFICATION as the only logical schema authority. Add a traceable entity-to-contract map and explicitly distinguish logical schema, physical migration implementation, broker raw evidence, projections and accounting ledger. Do not claim physical migration readiness: the canonical schema says physical migrations are not yet present.

**Dependencies/tests:** Schema-to-event/aggregate referential integrity tests; migration ordering/checksum/rollback tests once migrations exist; financial ledger invariants and recovery tests.

### AIR-DOC-F-006 — Canonical event taxonomy is designated, but semantic ownership must remain separated

**Priority:** P1  
**Affected documents:** `interfaces/EVENT-CONTRACTS.md`, `backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md`, `audit/BLACK-BOX-TRADE-RECORDER-SPEC.md`, notification architecture/API/audio specifications, WebSocket and streaming specification.

**Evidence:** EVENT-CONTRACTS explicitly owns internal event names, envelope semantics and producer/consumer mapping. Broker raw event names remain adapter-private. Black Box and Notification Architecture explicitly refer to EVENT-CONTRACTS and define their own evidence-family or notification-classification semantics rather than alternative transport taxonomies. The boundary is sound; the remaining risk is ensuring every listed producer/consumer, schema version and state transition is registered and machine-validated.

**Required correction:** Keep domain event name/payload authority in EVENT-CONTRACTS. Black Box owns trade-case evidence grouping; notification documents own classification/delivery; broker adapter owns raw broker mapping. Build a complete producer/consumer inventory and schema fixtures. Mark any unregistered event as unresolved rather than silently inventing it.

**Dependencies/tests:** Event catalogue producer/consumer completeness, JSON Schema validation, backward compatibility tests, duplicate/replay/out-of-order tests and notification adapter contract tests.

### AIR-DOC-F-007 — Broker capability claims remain deliberately unverified

**Priority:** P0 for any execution path; P1 for documentation readiness  
**Affected documents:** all `docs/broker/*`, broker testing/deployment, broker execution sync, instrument model, OMS/EMS state machines and risk sizing.

**Evidence:** The capability matrix marks broker capabilities `VERIFY_AGAINST_BROKER_SPEC`; endpoint/schema map labels itself documentation-derived and fixture verification required; authentication spec requires exact official spec and test vectors; master integration spec contains multiple verification markers. This caution is correct and must be preserved.

**Required correction:** Do not promote capability rows to supported without the official documentation revision, exact request/response fixture, account/environment applicability, DEMO test evidence and test commit. Specifically verify hedging/netting, order amend/cancel, stop/limit/protection semantics, partial fill reports, margin/financing, precision/limits, session expiry, rate limits and reconciliation endpoints.

**Dependencies/tests:** Official broker spec link/revision; contract tests; DEMO fixtures; account/environment isolation; reconnect and ambiguous-submit fault injection. No LIVE action is authorized by this audit.

### AIR-DOC-F-008 — Traceability and requirement atomization are not yet fully proven

**Priority:** P2  
**Affected documents:** SRS, ENGINE-REQUIREMENTS, TRACEABILITY, SEVEN-DOMAIN-TRACEABILITY, engineering epics, validation strategy, performance specification.

**Evidence:** SRS has multiple addenda and a large requirement set; traceability documents map requirements across domains and work packages. The governance rules require requirement → owner → component → contract → implementation → test → metric/runbook → release gate. A grouped row or test name alone does not prove a unique, executed verification result.

**Required correction:** Normalize every requirement to one stable ID, owner, shall statement, rationale, acceptance method, linked canonical contract, test ID, evidence status and release gate. Split compound requirements where independent verification is needed. Keep tests planned/defined distinct from tests executed.

**Dependencies/tests:** Requirement ID uniqueness and reference validation; unmapped requirement report; test evidence exact commit/CI run/environment.

### AIR-DOC-F-009 — C4 and visual design artifacts need a governed source relationship

**Priority:** P2  
**Affected documents:** `architecture/C4.md`, `visual/COMPLETE-VISUAL-DESIGN-AND-ARCHITECTURE.md`, `ARCHITECTURE-IMPLEMENTATION-BASELINE.md`, Figma/visual design deliverables.

**Evidence:** C4 contains Mermaid system, container, execution sequence, ITME, deployment and trust-boundary views. The visual package contains a much larger set of architecture and screen diagrams, while the implementation baseline calls C4 Mermaid sources canonical. Without explicit diagram IDs and ownership, two valid-looking diagrams can drift.

**Required correction:** Assign stable diagram IDs, one canonical source per architecture view, owner, version, linked requirements/contracts, rendered artifact provenance and change triggers. Visual package diagrams must either embed the canonical source or clearly identify themselves as presentation derivatives.

**Dependencies/tests:** Markdown/Mermaid parse and render checks; duplicate diagram ID detection; link/source ownership checks; diagram-to-contract change impact review.

### AIR-DOC-F-010 — CI checks must not imply semantic conformance

**Priority:** P1  
**Affected documents:** documentation governance, `.github/workflows/ci.yml`, `.github/workflows/docs.yml`, repository scripts and contract registries.

**Evidence:** Governance explicitly lists pending OpenAPI/JSON Schema/AsyncAPI compatibility, physical migration runner/schema drift, generated diagram conformance, model-checked state transitions and runtime producer/consumer tests. These are correctly described as pending. Structural checks alone cannot close DOC-001..DOC-010.

**Required correction:** Separate checks into (a) static document hygiene, (b) registry/reference consistency, (c) machine-readable schema compatibility, (d) diagram validation, (e) model/state-machine conformance and (f) runtime contract tests. Each report must state coverage and unimplemented gates. No missing checker may be reported as pass.

**Dependencies/tests:** CI workflow inspection; intentionally broken fixture tests for each checker; exact workflow run and commit evidence.

### AIR-DOC-F-011 — Rust/Python runtime and process isolation remain design-level

**Priority:** P1  
**Affected documents:** `TECHNOLOGY.md`, `ENGINE-ARCHITECTURE.md`, `STRATEGY-SDK-PARITY.md`, `quant/STRATEGY-SDK-SPECIFICATION.md`, `ENGINE-REQUIREMENTS.md`, `SUPPLY-CHAIN-RELEASE.md`.

**Evidence:** The documents identify PyO3/maturin as candidates and require explicit ownership, GIL behavior, ABI, cancellation, resource limits, panic/exception containment and isolation. No benchmark or implementation evidence is attached to the architecture baseline.

**Required correction:** Keep binding choice and process topology proposed. Define exact API/ABI boundary, ownership/lifetime, thread affinity, callback cancellation/deadline, error translation, serialization schema and worker isolation in an ADR-backed spike before compatibility claims.

**Dependencies/tests:** Rust/Python round-trip/property tests, FFI lifetime and leak tests, panic/exception containment, GIL/thread stress, process crash/restart and performance benchmarks.

### AIR-DOC-F-012 — Proposed maturity and operational evidence are correctly separate but inconsistently surfaced

**Priority:** P2  
**Affected documents:** product charter, master mandate, README, docs index, component specifications, roadmap, operations runbooks and release gates.

**Evidence:** Root README correctly says the repository is at foundation/specification maturity and no capability is live-approved without source, test, deployment and release evidence. Master mandate separates Specified/Implemented/Tested/Integrated/Operational/Production-approved. Other documents use varied terms such as proposed, detailed design, normative, implementation pending and unverified.

**Required correction:** Adopt one controlled status vocabulary for documents, decisions, capabilities, tests, broker capabilities and releases. Distinguish document maturity from software implementation maturity and broker capability verification. Every index entry must show the status of the artifact, not imply implementation.

**Dependencies/tests:** Status vocabulary in glossary/registry; metadata linter; index consistency check.

### AIR-DOC-F-013 — Strategy SDK and engine strategy APIs require a hard capability boundary

**Priority:** P1  
**Affected documents:** `quant/STRATEGY-SDK-SPECIFICATION.md`, `engine/STRATEGY-SDK-PARITY.md`, Strategy/Actor runtime, AI governance, broker adapter and Nautilus compatibility docs.

**Evidence:** Airbase strategy specifications define intent-only workers without broker credentials or dispatch. NautilusTrader's strategy OrderApi can construct order objects and its Trader coordinates strategies and execution algorithms. The architectures are not behaviorally equivalent at the strategy interface.

**Required correction:** State that compatibility is achieved through an Airbase adapter behind Risk Authority/OMS/EMS; do not expose Nautilus order submission APIs to Airbase strategy/AI workers. Parent-child execution algorithm quantity and authority must remain bounded by the parent authorization.

**Dependencies/tests:** SDK negative permission tests; broker egress denial; cumulative child-order cap; restart and cancel race tests.

### AIR-DOC-F-014 — Replay, event store and broker recovery need three distinct concepts

**Priority:** P0 for live recovery  
**Affected documents:** `engine/CLOCK-EVENT-REPLAY.md`, `quality/DETERMINISTIC-SIMULATION.md`, `audit/BLACK-BOX-TRADE-RECORDER-SPEC.md`, `backend/OBSERVABILITY-LOGGING-AND-RECOVERY-SPECIFICATION.md`, `operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md`, Nautilus compatibility docs.

**Evidence:** Nautilus kernel event-store replay restores cache and skips live engine/client/trader startup and reconciliation. Airbase documents replay, evidence reconstruction and broker reconciliation across separate artifacts. Those are distinct operations and must not be represented by one generic "recovery" state.

**Required correction:** Define: (1) deterministic replay of immutable recorded input for analysis; (2) cache/projection rebuild from Airbase durable facts; (3) live broker recovery/reconciliation before dispatch. Each has separate entry criteria, side-effect policy, failure handling and acceptance evidence.

**Dependencies/tests:** Replay read-only test; cache-loss rebuild; live restart with missing/duplicate/late broker reports; no-new-exposure-before-reconciliation gate.

### AIR-DOC-F-015 — Financial types and calculation contracts need a single precision policy

**Priority:** P0 for risk/order calculations  
**Affected documents:** instrument model, schema, API/event contracts, risk sizing, portfolio accounting, strategy SDK, broker endpoint map and Nautilus compatibility report.

**Evidence:** Airbase documents decimal-string wire values and instrument precision/increments. Nautilus Price/Quantity are precision-bearing types, but constructors include floating-point inputs and Decimal conversion with banker's rounding. These are different conversion contracts and cannot be assumed equivalent.

**Required correction:** Specify canonical decimal parsing, scale, overflow, rounding mode, tick/quantity step validation, currency conversion precision, intermediate calculation precision and final conservative rounding for every financial calculation. Prohibit float ingress for broker money/price/quantity unless a documented conversion boundary proves exactness.

**Dependencies/tests:** Half-way rounding tests, extreme precision/overflow, FX conversion, tick/step validation, cross-language round-trip and risk-boundary property tests.

## 12. Canonical authority decisions proposed for owner review

| Subject | Proposed canonical authority | Supporting artifacts | Decision state |
|---|---|---|---|
| Product mission/invariants | PRODUCT-CHARTER + MASTER-ENGINEERING-MANDATE (separate product vs engineering authority) | README, SRS | Proposed |
| Requirements | SRS | ENGINE-REQUIREMENTS supplement, traceability | Proposed |
| System architecture | SAD | C4, implementation baseline, component specs | Proposed |
| Architecture decisions | ADR collection | Decision-specific ADRs | Proposed; individual ADR acceptance varies |
| Technology | TECHNOLOGY plus accepted ADRs | ENGINE-ARCHITECTURE, repository structure | Candidate/proposed; not locked |
| Engine runtime | ENGINE-ARCHITECTURE | CLOCK-EVENT-REPLAY, STRATEGY-SDK-PARITY, Nautilus research | Proposed |
| OMS/EMS lifecycle | ORDER-LIFECYCLE-STATE-MACHINES | OMS/EMS specs, EXECUTION, broker mapping, UI projections | Proposed canonical |
| Logical schema | SCHEMA-SPECIFICATION | Backend DB guide, Data Architecture, accounting | Proposed canonical; physical migrations absent |
| Public API | API-CONTRACTS | Backend protocol spec, UI contracts | Proposed canonical |
| Domain event taxonomy | EVENT-CONTRACTS | Broker mappings, Black Box, notifications, WebSocket | Proposed canonical |
| Risk contracts | RISK-ENGINE-SPECIFICATION (proposed) | RISK-ITME overview, Capital Allocation, ITME | Owner decision pending |
| ITME proposals | POSITION-MANAGEMENT-ITME-SPEC (base) plus ITME-PRETRADE-EXIT-REALLOCATION-SPEC (extension) | Quant ITM and Position Management specs | Proposed; hierarchy clarification required |
| Broker integration | BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC | Capability, auth, endpoint, market data, execution, error/recovery | Proposed; broker facts unverified |
| AI authority | AI-GOVERNANCE | AI safety, tool permissions, agent and audit contracts | Proposed |
| Quality/conformance | VALIDATION-STRATEGY | Broker testing, deterministic simulation, performance spec | Proposed |
| Documentation governance | DOCUMENTATION-GOVERNANCE | Audit, consistency review, registries, traceability | Proposed standard |

No authority proposal in this table is an owner-approved decision unless the owning ADR/registry explicitly says so.

## 13. Existing DOC-001 through DOC-010 revalidation status

| Finding | Current audit result | Disposition |
|---|---|---|
| DOC-001 — competing order lifecycle definitions | Canonical OMS Order and EMS ExecutionAttempt state machines exist and are referenced by OMS/EMS/broker/UI/runbook documents. Full payload/schema/test mapping still open. | Partially reconciled; not closed |
| DOC-002 — event taxonomy drift | EVENT-CONTRACTS is designated canonical; adapter, Black Box and notification docs state their derivative boundaries. Producer/consumer catalogue and machine validation incomplete. | Partially reconciled; not closed |
| DOC-003 — multiple schema authorities | SCHEMA-SPECIFICATION designated canonical; backend DB guide explicitly derivative; physical migrations absent and full entity crosswalk incomplete. | Partially reconciled; not closed |
| DOC-004 — API boundary overlap | Interface Boundary Registry classifies surfaces; backend API protocol and AI/strategy/broker boundaries need route-level enforcement evidence. | Partially reconciled; not closed |
| DOC-005 — grouped requirement traceability | SRS and two traceability artifacts exist; atomic requirement/test evidence crosswalk still incomplete. | Open |
| DOC-006 — maturity/status vocabulary | Root README and master mandate separate specification from implementation; controlled status metadata inconsistent. | Open |
| DOC-007 — UI lifecycle semantics | UI state and screen specs reference canonical OMS/EMS lifecycle; all screens and notifications require cross-check against state catalogue. | Partially reconciled; not closed |
| DOC-008 — diagram governance | C4 and visual package exist; stable diagram IDs/source-of-truth/render validation not established. | Open |
| DOC-009 — CI semantic validation | Governance explicitly lists several semantic checks as pending; workflow execution evidence still required. | Open |
| DOC-010 — claim and broker evidence binding | Provenance policy and broker verification markers exist; evidence refs need to be attached to each broker capability claim. | Partially reconciled; not closed |

## 14. Per-document review completion rule and current status

The recursive path inventory is complete for the current audit branch. A first-pass content review has been performed across the major architecture, engine, database, interface, trading, broker, AI, quality, security, operations, governance, frontend, research and roadmap families. The findings above are substantive but do not yet constitute final owner-approved closure for every one of the 142 candidate files.

For each document, the final per-file audit record must contain its actual ID/version/status/owner/review date, canonical authority or derivative relationship, incoming/outgoing dependencies, precise discrepancy/finding IDs, required correction, missing contract/acceptance information, and test IDs. If a field is absent, the register must say **Missing in source document**, not infer a value from the folder or filename.

The audit cannot be marked complete until the per-file metadata/dependency extraction and cross-document link/state/schema/event/diagram validation have been recorded for all candidates. No document may be marked approved solely because it has been read.

## 15. Revision history

| Version | Date | Change |
|---|---|---|
| 0.2.0-proposed | 2026-12-25 | Reconciled current branch inventory to 142 candidates; added 15 substantive cross-document findings, proposed canonical authorities and independent DOC-001..010 revalidation. |


## 16. Repository automation and validation scope review

**Files inspected:** `.github/workflows/ci.yml`, `.github/workflows/docs.yml`, `scripts/check_docs.py`, `scripts/check_contract_compatibility.py`, `scripts/check_doc_impact.py`, `scripts/check_repo_policy.py`.

| Check | Actual behavior observed | What it does not prove | Audit disposition |
|---|---|---|---|
| Required-file check | Checks a curated list of required repository files exist | Does not ensure every inventoried document is indexed or reviewed | Keep; add inventory/index parity |
| Markdown local-link check | Regex-scans local Markdown link targets and checks path existence | Does not validate fragment anchors, Markdown syntax, links embedded in HTML/reference definitions, Mermaid references or rendered docs | Keep; improve parser and anchor checks |
| Metadata check | Checks six metadata fields and duplicate IDs for a curated set of ten controlled documents | Does not enforce the governance metadata policy across all 139 Markdown files or 142 current candidates | P1 gap; expand to all controlled docs or registry-driven inventory |
| Requirement ID uniqueness | Checks definition IDs in SRS and ENGINE-REQUIREMENTS | Does not validate all requirement references, atomicity, traceability completeness or test evidence | Partial |
| Event catalogue | Checks canonical event IDs/types/version syntax and two required event names | Does not validate payload schemas, producers/consumers, state transition mapping or runtime publication | Partial |
| Service registry | Checks service ID formatting/uniqueness in the service catalogue | Does not prove deployed service boundaries or permission enforcement | Partial |
| Public API routes | Checks route prefix and duplicate method/path definitions | Does not validate request/response schemas, authorization behavior or generated OpenAPI | Partial |
| Contract compatibility | Compares route set, event ID/type set and logical schema entity names against PR base; applies document-level SemVer rules | Does not compare field-level schema changes, constraints, foreign keys, state machines, event payloads or broker fixtures | Partial |
| PR change impact | Requires named sections/fields in the PR body | Does not validate the accuracy/completeness of the declared impact | Partial |
| Repository policy | Regex-scans source suffixes for selected secret patterns, prohibited account lifecycle function names, strategy network imports and committed env files | Not SAST/DAST, secret scanning, dependency scanning, license scanning or proof against dynamically constructed calls | Lightweight guard only |
| Workflow triggers | PR CI and docs workflows run on relevant Markdown/script changes; main-branch push workflow exists | Workflow definition is not evidence a particular run passed | Pending run evidence |

**Required governance correction:** the documentation checker should derive its controlled-file set from an explicit registry or exhaustive inventory, not a short hard-coded list. It must report per-file metadata completeness and clearly separate hard errors, warnings, pending semantic gates and out-of-scope checks.

**Validation status:** workflow and script source inspected. No local validator or GitHub Actions run is claimed as executed in this audit entry.

## 17. First-pass per-file review map

The following map records the current review scope and the principal authority/dependency issue observed. It is not a substitute for the final row-by-row register fields required in Section 14.

| File | Observed role / authority | Review finding or dependency |
|---|---|---|
| `docs/MASTER-ENGINEERING-MANDATE.md` | Product-level engineering mandate | Explicitly distinguishes specified from implemented/tested/operational; must defer detailed contracts to canonical domain docs |
| `docs/requirements/SRS.md` | Requirements authority | Large multi-addendum baseline; atomization and traceability remain open |
| `docs/requirements/ENGINE-REQUIREMENTS.md` | Engine requirements supplement | Must remain additive to SRS; Rust/Python requirements depend on approved FFI decision |
| `docs/architecture/SAD.md` | System architecture candidate authority | Metadata incomplete; Rust/Python target remains proposed |
| `docs/architecture/C4.md` | Architecture view set | Metadata/diagram IDs missing; align with implementation baseline and visual derivatives |
| `docs/architecture/ADRs.md` | Architecture decision collection | Document-level metadata missing; ADR-020 proposed and not owner-approved |
| `docs/architecture/TECHNOLOGY.md` | Technology candidate matrix | Correctly not locked; reconcile wording with SAD/Engine Architecture/ADR-010 |
| `docs/architecture/ARCHITECTURE-IMPLEMENTATION-BASELINE.md` | Consolidated architecture constraints | Broad coverage; ensure no proposed topology is read as deployed implementation |
| `docs/architecture/COMPONENT-SPECS.md` | Component authority matrix | Align service and aggregate IDs with service registry and contract registry |
| `docs/architecture/DOMAIN-MODEL.md` | Domain aggregate overview | No full metadata header; maintain as overview, not competing field-level contract |
| `docs/engine/ENGINE-ARCHITECTURE.md` | Engine runtime authority candidate | Clear volatile runtime vs durable application authority; benchmark/implementation pending |
| `docs/engine/CLOCK-EVENT-REPLAY.md` | Clock and replay semantics | Must distinguish replay, cache rebuild and live broker recovery |
| `docs/engine/STRATEGY-SDK-PARITY.md` | Strategy parity summary | Derivative of quant Strategy SDK contract; intent-only boundary must remain explicit |
| `docs/data/SCHEMA-SPECIFICATION.md` | Canonical logical schema/migration authority | Physical migrations absent; cross-domain entity and accounting mapping pending |
| `docs/data/DATA-ARCHITECTURE.md` | Storage responsibility overview | No metadata header; references schema authority and event ledger rules |
| `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` | Derivative DB implementation guide | Correctly names SCHEMA-SPECIFICATION as canonical; verify DDL/entity completeness against it |
| `docs/interfaces/API-CONTRACTS.md` | Canonical public API | Proposed; OpenAPI generation and field-level compatibility remain pending |
| `docs/interfaces/EVENT-CONTRACTS.md` | Canonical event taxonomy | Proposed; payload schemas and producer/consumer automation pending |
| `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md` | Canonical OMS/EMS lifecycle | Two aggregates correctly separated; detailed TODO/open decisions remain and need explicit closure |
| `docs/quant/ORDER-MANAGEMENT-SPECIFICATION.md` | OMS domain model and invariants | Must not define competing state transitions; references lifecycle authority |
| `docs/quant/EXECUTION-MANAGEMENT-SPECIFICATION.md` | EMS domain model and attempt semantics | Must not define competing transport states; references lifecycle authority |
| `docs/quant/RISK-ENGINE-SPECIFICATION.md` | Risk domain contracts | Proposed detailed authority candidate; align with RISK-ITME and allocation ownership |
| `docs/trading/RISK-ITME.md` | Concise risk/ITME overview | Metadata missing and responsibilities overlap; establish derivative role |
| `docs/quant/POSITION-MANAGEMENT-SPECIFICATION.md` | Position projection domain | Correctly distinct from order lifecycle; must bind only confirmed/reconciled execution evidence |
| `docs/trading/POSITION-MANAGEMENT-ITME-SPEC.md` | ITME active-position proposal | Decision service only; not execution/risk authority |
| `docs/trading/ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md` | ITME extension | Explicitly additive; quantitative calibration and architecture approval remain open |
| `docs/trading/PORTFOLIO-ACCOUNTING.md` | Accounting posting/valuation semantics | Metadata missing; ledger/entity and correction invariants require full schema crosswalk |
| `docs/broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md` | Canonical broker integration candidate | Large integration spec; numerous VERIFY markers; broker capabilities not verified |
| `docs/broker/CAPITAL-COM-CAPABILITY-MATRIX.md` | Capability verification authority | Rows remain unverified; do not promote without evidence |
| `docs/broker/CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md` | Broker wire mapping | Documentation-derived only; fixtures required |
| `docs/ai/AI-GOVERNANCE.md` | AI authority and lifecycle | Metadata incomplete; permission enforcement belongs in gateway/service identity |
| `docs/ai/AI-TOOL-PERMISSION-MATRIX.md` | AI grant/action matrix | Security-critical; verify grant schema against IAM and audit records |
| `docs/ai/AI-DECISION-AUDIT-SPECIFICATION.md` | Agent/model/tool provenance | Align event identity/schema with canonical event and audit envelope |
| `docs/security/THREAT-MODEL.md` | Security threat/control model | Metadata incomplete; update against real deployment and actual implementation |
| `docs/quality/VALIDATION-STRATEGY.md` | Quality and release verification authority | Planned tests must remain distinct from executed evidence |
| `docs/quality/BROKER-TESTING-DEPLOYMENT-SPEC.md` | Broker-specific test and deployment gate | No LIVE authorization; keep broker-specific tests evidence-bound |
| `docs/quality/PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md` | Provisional performance/SLO contract | Numeric targets are hypotheses pending reproducible benchmark evidence |
| `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md` | Operational procedures | Metadata and deployment-specific command/owner binding missing |
| `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md` | LIVE release control | Correctly does not itself authorize LIVE; bind gates to evidence |
| `docs/visual/COMPLETE-VISUAL-DESIGN-AND-ARCHITECTURE.md` | Presentation/visual design package | 597 lines and 13 TODO markers observed; canonical architecture diagram source must be explicit |

The remaining AI, frontend, market-data, notification, research, security, operations and roadmap documents were included in the first-pass content-family review. Their final individual metadata/dependency/test fields remain subject to the per-file extraction gate in Section 14.

## 18. Revision history

| Version | Date | Change |
|---|---|---|
| 0.3.0-proposed | 2026-12-25 | Added automation scope review and first-pass per-file authority/dependency map; no validation run or owner approval claimed. |


## 19. Audit integrity correction and current verification snapshot

**Snapshot date:** 2026-12-25  
**Branch:** `docs/nautilustrader-compatibility-audit`  
**Initial audit correction head:** `56d54bc359a19d0882eb56676185daed81953ee7`  
**Subsequent source-test addendum head:** `8f3ed86171e982f9df00296d9e4d6d31e415489e`  
**Per-document register started:** `7c4d1a0464e8499671f837d63a1614d5a58549c6`  
**Latest recorded audit/index update:** `842283d2052085c60329b17471a161afdc5c317b`

The branch-head recursive Git tree was independently re-read. It contains 173 tree entries, 146 tracked blobs and 142 documentation/governance candidates (139 Markdown and 3 YAML). The baseline inventory in Sections 1–2 remains useful as a historical comparison, but is not the current branch inventory.

**Document-control defect found:** the prior revision history recorded 0.2.0-proposed and 0.3.0-proposed while the document header and inventory summary still identified 0.1.0-proposed and baseline-only counts. This revision corrects the header and explicitly separates baseline from branch-head counts. The audit is not complete merely because these figures now reconcile.

**CI evidence:** GitHub Actions for this exact head reported Documentation integrity = completed/success and Airbase CI = completed/success. These results establish that the configured workflows passed for this commit; they do not establish semantic correctness, completeness of the per-document audit, NautilusTrader test execution, broker compatibility or runtime safety.

**Remaining hard gates:**
- Complete the row-by-row metadata, authority, dependency, discrepancy, correction and test-evidence extraction for all 142 candidates. The existing inventory-only rows and first-pass family map are not accepted as satisfying this gate.
- Reconcile the discrepancy register against actual source text and identify affected dependent documents for every finding.
- Complete source/test review of the pinned NautilusTrader revision, with source paths and test declarations recorded; distinguish inspected test cases from executed tests.
- Validate Markdown links and anchors, Mermaid references, requirement/contract identifiers, state-machine cross-references, event payload schemas and diagram source authority.
- Obtain named domain-owner and legal review dispositions where required.

**Phase gate:** Architecture reconciliation remains blocked until the preceding gates have evidence and explicit disposition. No implementation or trading behavior is in scope.


## 20. Per-document review register status

The row-level register is maintained in [AIR-DOC-AUDIT-002 — Per-Document Review Register](AIR-DOC-AUDIT-002-PER-DOCUMENT-REVIEW-REGISTER.md). At the latest register update, all 142 candidates in the original audit snapshot have unique individual first-pass records based on source inspection. The row-level records include observed metadata, authority, dependencies, initial findings, correction actions and evidence status; they are not exhaustive source-content reviews. The register itself was created after that snapshot and is the 143rd candidate in the latest branch tree. The first-pass register does not establish that every line and cross-reference in each file has been deeply reviewed. Metadata not present in source is recorded as missing rather than inferred.

The register identifies 54 numbered cross-record findings, DOC-REG-001 through DOC-REG-054. These are not all closed discrepancy dispositions: closure requires inspecting all affected documents, updating canonical authority mapping, validating dependent references and obtaining owner acceptance where required.

**NautilusTrader verification update:** AIR-NT-RE-002 v0.4.0-proposed now includes pinned-source line references for TradingNode lifecycle, Trader startup/rollback, execution-algorithm dispatch, live queue backpressure, MessageBus typed/Any routing, Python callback boundary, event-store durability/replay and upstream test sources. The live enqueuer path is `nautilus_trader/live/enqueue.py`; earlier `live/queue.py` references are corrected as path errors. NT-COMP-011 through NT-COMP-030 are proposed Airbase differential tests. No upstream or Airbase tests were executed.

**Current phase gate:** No architecture reconciliation begins until all 142 individual records are complete, discrepancy closure is evidenced, remaining source verification is complete, and exact-head documentation CI is reviewed.


## 21. Updated completion status — baseline record coverage versus closure

**Baseline per-document record coverage:** AIR-DOC-AUDIT-002 maps 142 unique first-pass record IDs to all 142 paths in the original pinned baseline inventory. Path parity was programmatically compared against the recursive Git tree at `842da3333ec5d3618e89fb57b01bc10d744`: 142 candidates, 142 unique records, zero missing paths, zero extra paths.

**Latest branch inventory:** The latest recursive tree at `bd3c0072e73e8f1c6174d313f15a7ad4b5384e7d` contains 174 tree entries, 147 tracked blobs and 143 documentation/governance candidates (140 Markdown, 3 YAML). The additional candidate is AIR-DOC-AUDIT-002 itself, created after the original baseline inventory; it is explicitly recorded as a post-snapshot artifact.

**What is complete:** inventory and first-pass register record coverage for the 142 baseline candidates. This is not exhaustive substantive review.

**What remains open:** source/test verification completion; discrepancy closure and dependent-document corrections; requirement and contract traceability; field-level API/event/schema validation; state-machine and diagram consistency; Markdown anchors/Mermaid rendering; broker capability verification; legal and domain-owner acceptance; exact-head CI.

**NautilusTrader source evidence:** AIR-NT-RE-002 v0.11.0-proposed now includes kernel state persistence/replay lifecycle and event-store writer/verifier/retention source/test review, plus CFD precision findings. AIR-NT-COMP-001 v0.10.0-proposed includes NT-COMP-001 through NT-COMP-025. All 33 Airbase differential tests remain proposed; none is marked passed.

**Gate:** The architecture reconciliation phase remains blocked. The 142/142 first-pass-register milestone does not mean exhaustive content review is complete. It does not close the 54 cross-record discrepancy findings (4 limited-scope resolved, 1 partially resolved, 49 open) or authorize architecture changes.


## 22. Discrepancy disposition snapshot

AIR-DOC-AUDIT-002 section 17 records the disposition of all 54 numbered cross-record findings: four limited-scope resolutions (DOC-REG-024, DOC-REG-044, DOC-REG-045 and DOC-REG-049), one partial resolution (DOC-REG-018), and 49 open findings. The four resolved items are limited to inventory/version control or confirmed Markdown formatting defects; they do not close substantive semantic, architecture, broker or implementation gaps. The direct Strategy/ExecutionAlgorithm order-authority mismatch remains open within DOC-REG-018. No architecture-level discrepancy is considered closed by metadata cleanup alone.

The earlier 15 audit-level discrepancy themes overlap with these 54 row-level findings; a final one-to-many crosswalk is still required to demonstrate that every original theme is either resolved or explicitly accepted as an open decision.


## 23. Crosswalk — original audit themes to per-document discrepancy findings

The original 15 audit-level themes are mapped to the 54 row-level findings in AIR-DOC-AUDIT-002. This crosswalk prevents a theme from being considered resolved merely because one affected document was corrected.

| Original theme | Primary row-level findings | Current status | Required closure evidence |
|---|---|---|---|
| AUD-01 Metadata and document governance | DOC-REG-001, 006, 024, 037, 044, 045, 049 | PARTIAL | 142 records complete and snapshot control corrected; remaining metadata omissions require source updates, governance schema adoption and registry-driven CI across all controlled documents. |
| AUD-02 Technology decision state | DOC-REG-007, 010, 018 | OPEN | Approved ADR with alternatives, benchmark/license/security evidence; reconcile SAD, TECHNOLOGY, ENGINE-ARCHITECTURE and repository structure. |
| AUD-03 Risk Authority versus Capital Allocation | DOC-REG-033, 041, 042, 046 | OPEN | Canonical aggregate/command ownership, atomic reservation/consumption contract, cross-strategy concurrency tests and domain-owner approval. |
| AUD-04 Position Management versus ITME hierarchy | DOC-REG-034, 041, 047 | OPEN | Single owner for position projection, ITME proposal, Risk authorization, OMS/EMS dispatch and reconciliation; state-machine and permission tests. |
| AUD-05 Logical schema versus physical database | DOC-REG-009, 012, 017, 042, 057 | OPEN | Complete logical-to-physical entity/field/FK/index/RLS/migration crosswalk, accounting journal constraints and migration/rollback tests. |
| AUD-06 Event contracts and event consumers | DOC-REG-003, 006, 015, 027, 029, 048, 050, 051, 059, 061 | OPEN | Canonical payload schemas, producer/consumer registry, outbox/inbox guarantees, event state-transition mapping and compatibility tests. |
| AUD-07 Capital.com capability verification | DOC-REG-013, 014, 016, 060 | OPEN | Official broker spec revision, account/region/instrument scope, fixtures, controlled DEMO evidence and named broker reviewer; all unverified claims retain VERIFY_AGAINST_BROKER_SPEC. |
| AUD-08 Requirement atomization and traceability | DOC-REG-025, 036, 040, 048, 050 | OPEN | Every atomic requirement mapped to owner, contract/schema, test ID, exact run/artifact, metric/runbook and release gate; full reference validation. |
| AUD-09 C4 and diagram authority | DOC-REG-006, 007, 008, 021, 026, 043 | OPEN | Stable diagram IDs, owner/revision, canonical source mapping, rendered Mermaid/Figma validation and semantic boundary review. |
| AUD-10 CI governance versus semantic proof | DOC-REG-001, 025, 037, 038, 043, 058, 062 | OPEN | Registry-driven document/contract checks plus schema, anchor, diagram, escaped-newline/formatting, state-machine and payload validation; exact-head CI evidence. |
| AUD-11 Rust/Python FFI and process isolation | DOC-REG-018, 037, 039 | OPEN | ABI/interpreter support matrix, GIL/callback ownership, panic/error/cancellation semantics, thread/process isolation, crash and memory-boundary tests. |
| AUD-12 Status vocabulary and maturity | DOC-REG-002, 007, 024, 052 | PARTIAL | Audit snapshots and compatibility metadata corrected; normalize status definitions across all documents and ensure “approved”, “normative”, “baseline” and “implemented” are not conflated. |
| AUD-13 Strategy SDK intent-only boundary | DOC-REG-018, 022, 033, 054 | PARTIAL | NautilusTrader direct order API mismatch documented and compatibility metadata corrected; Airbase worker isolation, intent gateway, Risk Authority and negative tests remain required. |
| AUD-14 Replay, cache rebuild and live broker recovery | DOC-REG-017, 030, 035, 038, 042 | OPEN | Three distinct recovery procedures, immutable broker fact lineage, restart reconciliation barrier and deterministic fault/recovery tests. |
| AUD-15 Financial precision and rounding | DOC-REG-015, 028, 036, 042 | PARTIAL | NautilusTrader Decimal/half-even behavior inspected; Airbase field-specific conservative rounding policy, broker increment validation and accounting policy approval remain open. |

**Crosswalk disposition:** No original audit-level theme is fully closed. AUD-01, AUD-12, AUD-13 and AUD-15 have limited partial progress; all others remain open. The three partial themes still require substantive source corrections and/or owner approval. This maps the 15 themes to the 54 row-level findings but does not close them.

**Phase gate:** Architecture reconciliation remains blocked until source/test verification is complete, all open themes have approved dispositions, and the affected canonical documents/dependents have been reconciled with exact evidence.


## 24. Audit depth clarification

AIR-DOC-AUDIT-002 establishes exact 142-path inventory coverage and first-pass records. It does not establish exhaustive full-text review of every candidate. The remaining substantive audit must inspect complete content, cross-references, requirements, schemas, events, state machines, diagrams, embedded code/config examples and dependencies, recording evidence at section/line granularity where possible. The audit must not proceed to architecture reconciliation until this deeper review and the outstanding NautilusTrader verification are complete.


## 25. Additional deep-review finding

Deep-review pass 3 identified DOC-REG-043: the OMS allowed-transition table omits `REQUIRES_REAUTHORIZATION -> RISK_PENDING`, while the Mermaid state diagram includes it. The state-machine owner must confirm the intended guarded transition and reconcile the canonical table/diagram. This increases the row-level discrepancy count to 43 (1 limited-scope resolved, 1 partially resolved, 41 open). The original 15 audit themes remain mapped, with DOC-REG-043 assigned to AUD-09 (diagram/state-machine authority) and AUD-10 (semantic validation automation).


## 26. Additional documentation-quality disposition

DOC-REG-044 identified and corrected a literal escaped-newline sequence in `docs/trading/PORTFOLIO-ACCOUNTING.md` that collapsed a section heading and paragraph into one Markdown line. The correction is recorded in AIR-DOC-AUDIT-002 section 22 and committed at `a790c215c46983668f5546dee55c7e1674543653`. This closes only the formatting defect; accounting authority and metadata review remain open.

The row-level discrepancy total is now 44: two limited-scope resolved, one partially resolved and 41 open. No original audit-level theme is fully closed.


## 27. Additional formatting disposition

DOC-REG-045 records two confirmed literal escaped-newline defects in the release-gates and operations-runbooks documents. Both were corrected in documentation-only commits and re-fetched for verification. This is limited formatting closure, not approval of release or incident procedures. A repository-wide scan for additional escaped-newline occurrences remains pending.


## 28. Additional deep-review evidence pass 4

AIR-DOC-AUDIT-002 section 24 records deeper inspection of IAM authorization/configuration, AI tool permissions, threat model, supply-chain release, real-capital release gates and operational runbooks. These documents are specification-consistent on broker-account preservation, Airbase-only emergency suspension, AI prohibition on LIVE/direct broker actions and separate operator LIVE activation. Implementation, policy-engine, penetration, SBOM/signature, backup/restore and operational drill evidence remain absent or pending.

DOC-REG-045 formatting corrections were made to the two operations documents. This does not close their substantive release/runbook findings. The row-level discrepancy count remains 45: 3 limited-scope resolved, 1 partially resolved and 41 open.


## 29. Additional cross-domain discrepancies

Deep-review pass 5 adds three high-impact findings:
- DOC-REG-046: AllocationReservation versus RiskReservation ownership/lifecycle is not explicitly separated.
- DOC-REG-047: Position Management and ITME define overlapping position-state vocabularies without a canonical mapping.
- DOC-REG-048: ITME API/event additions are not fully reconciled into canonical API/EVENT/interface registries.

These findings map to AUD-03, AUD-04, AUD-06 and AUD-08 respectively. The row-level discrepancy total is now 48: three limited-scope resolved, one partially resolved and 44 open.


## 30. Per-document register version alignment

AIR-DOC-AUDIT-002 is now v0.2.0-proposed. It contains 142 baseline first-pass records, five deep-review evidence passes and discrepancy dispositions. Its explicit scope clarification remains controlling: record/path coverage is complete, but exhaustive substantive review of all baseline documents is not complete.


## 31. Additional formatting disposition

DOC-REG-049 records and closes the escaped-newline formatting defect in the notification architecture document. This is the fourth confirmed formatting correction; a repository-wide escaped-newline scan remains pending. The row-level discrepancy total is now 49: four limited-scope resolved, one partially resolved and 44 open.


## 32. Additional notification API discrepancy

DOC-REG-050 identifies notification HTTP routes in the notification-specific contract that are absent from the canonical public API inventory, which declares itself the sole public client REST surface. Reconcile each route into API-CONTRACTS and INTERFACE-BOUNDARY-REGISTRY or explicitly classify it as non-public/not exposed. This finding maps to AUD-06 and AUD-08. The row-level discrepancy total is now 50: four limited-scope resolved, one partially resolved and 45 open.


## 33. Additional AI governance discrepancies

Deep-review pass 7 adds:
- DOC-REG-051: AI Decision Audit's 20 named event types are not explicitly mapped to canonical event IDs/schemas or a separate registered internal audit-event family.
- DOC-REG-052: Model Integration and Model Evaluation define differing lifecycle/evaluation sequences without a clear state-machine crosswalk.

These map to AUD-06 (event contract governance) and AUD-12 (status/maturity vocabulary). The row-level discrepancy total is now 52: four limited-scope resolved, one partially resolved and 47 open.


## 34. Additional NautilusTrader queue lifecycle finding

AIR-NT-RE-002 v0.10.0-proposed records that ThrottledEnqueuer has an explicit cancel_pending_tasks() method, but the inspected Live ExecutionEngine and RiskEngine kill paths cancel consumer tasks without visibly invoking that method. Existing upstream queue saturation/kill test sources do not establish pending producer-task cleanup. NT-COMP-031 requires explicit Airbase proof of bounded backlog and deterministic pending-task shutdown. This remains source evidence, not an upstream defect verdict, until all call sites and ownership are reviewed.


## 35. Re-review disposition — WebSocket OMS state example

DOC-REG-053 was re-reviewed against the exact pinned OMS state-machine and API documents. The canonical OMS state table explicitly defines `EXECUTION_PENDING`, and its allowed-transition table explicitly permits `EXECUTION_PENDING → WORKING`; API-CONTRACTS also lists `EXECUTION_PENDING`. The WebSocket example therefore uses a canonical state and legal transition. DOC-REG-053 is closed as a false positive; no source correction is required for this state pair. Machine-readable WebSocket payload/schema validation remains pending. Remove DOC-REG-053 from the AUD-06, AUD-09 and AUD-10 open-finding crosswalk.


## 36. Additional execution-algorithm compatibility evidence

AIR-NT-RE-002 v0.11.0-proposed records that NautilusTrader ExecutionAlgorithm has a command-capable endpoint and child-order spawning semantics that can modify primary leaves quantity. Upstream tests cover child-order quantity restoration on deny/reject and algorithm lifecycle/registration, but not Airbase account-wide risk reservation, policy revocation, concurrent parent/child exposure or restart recovery. NT-COMP-032/033 require those Airbase-specific guarantees. Strategy workers remain intent-only; any execution-algorithm adaptation must sit behind Risk Authority and OMS/EMS.


## 37. Additional AI permission mapping discrepancy

DOC-REG-054 identifies four agent roles in AI-AGENT-SPECIFICATIONS that are not explicitly represented or mapped in AI-TOOL-PERMISSION-MATRIX. Deny-by-default is a safe fallback but does not define intended capability profiles. Require a manifest-role to permission-profile mapping with explicit deny-all where appropriate and machine-readable Tool Gateway enforcement. This maps to AUD-13 (strategy/AI authority boundary) and AUD-11 (runtime permission enforcement). The row-level discrepancy total is now 54: four limited-scope resolved, one partially resolved and 49 open.


## 38. Substantive core requirements and contract review

AIR-DOC-AUDIT-002 v0.3.1-proposed and AIR-DOC-AUDIT-006 record deep-review pass 9 across the Product Charter, SRS, SAD, Domain Model, Technology Evaluation, Engine Architecture, API Contracts, Event Contracts, Schema Specification and Documentation Governance, with supporting registry/traceability checks.

The static crosswalk found 237 unique requirement/NFR identifiers in the pinned SRS. After expanding explicit numeric ranges and abbreviated comma/range notation in TRACEABILITY and SEVEN-DOMAIN-TRACEABILITY, 235/237 (99.16%) are represented; REQ-UX-020 and REQ-UX-021 remain unmapped (DOC-REG-056). The review also found conflicting risk-decision p99 budgets: SRS NFR-LAT-001 and the architecture/performance baseline specify 20 ms, while SRS NFR-ARCH-009 specifies 50 ms (DOC-REG-055). Both findings remain open pending owner decisions.

Static inventory checks in this pass found 19 public API routes with no duplicate method/path pairs and no missing corresponding interface-registry entries, 37 unique canonical event IDs and 19 unique logical schema entity names in the inspected tables. These are text-level checks, not execution of repository scripts or runtime contracts.

The discrepancy register now contains 59 row-level records: seven limited-scope resolved (including the DOC-REG-053 false-positive closure, DOC-REG-058 formatting corrections and DOC-REG-059 schema-version example correction), one partially resolved and 51 open. First-pass inventory coverage remains 142/142; this is not exhaustive semantic review of all 142 baseline documents. The broader audit, source verification, automated exact-head validation and owner approvals remain incomplete.


## 39. Re-review correction and discrepancy count

The re-review of DOC-REG-053 corrected an earlier inaccurate assertion: `EXECUTION_PENDING` is a canonical OMS state and the example transition to `WORKING` is explicitly allowed. The finding is closed as a false positive, not as a result of a code/document change. AIR-DOC-AUDIT-002 is now v0.3.1-proposed.

After adding DOC-REG-055 and DOC-REG-056 and closing DOC-REG-053 as a false positive, the discrepancy register contains 56 row-level records: five limited-scope resolved (including the false-positive closure), one partially resolved and 50 open. No audit-level theme is fully closed. The 142 baseline paths still have first-pass records, but exhaustive substantive review of all 142 documents, all discrepancy dispositions and independent owner approvals remain incomplete.


## 40. Trading-contract and imported-document review pass 10

AIR-DOC-AUDIT-002 v0.4.0-proposed and AIR-DOC-AUDIT-006 record substantive review of the OMS/EMS state machine, Position Management/ITME, Portfolio Accounting, Risk Engine, Capital Allocation, Broker Abstraction/Capital.com integration, broker execution/position synchronization and real-capital release gates.

Two additional findings were recorded:
- DOC-REG-057: Portfolio Accounting referenced `ledger_account`, `ledger_transaction` and `ledger_entry` as entities in SCHEMA-SPECIFICATION, but the complete canonical schema did not define them. Portfolio Accounting was corrected to state that these entities remain required but absent pending owner-approved schema design. The finding remains open.
- DOC-REG-058: Four selected PR #20 document versions reintroduced literal escaped-newline formatting defects. All four were corrected, versioned and re-fetched; zero literal backslash-n sequences remain in those four files. The formatting finding is closed, but a repository-wide scan remains pending.

DOC-REG-053 was independently re-reviewed and closed as a false positive because EXECUTION_PENDING is a canonical OMS state and EXECUTION_PENDING → WORKING is an allowed transition. The previous incorrect discrepancy statement was removed from the open audit crosswalk.

The discrepancy register now contains 58 row-level records: six limited-scope resolved, one partially resolved and 51 open. The 142 baseline records remain first-pass inventory coverage, not exhaustive review of all baseline documents. Architecture reconciliation and PR merge remain blocked.


## 41. Contract example consistency correction

DOC-REG-059 identified a non-SemVer `schema_version: "1.0"` in the Capital Allocation illustrative command envelope. The example was corrected to `"1.0.0"`, the document version was advanced to 1.0.1-proposed, and the corrected source was re-fetched. This is a limited-scope documentation correction only; no runtime schema or implementation is claimed.

The discrepancy register now contains 60 row-level records: seven limited-scope resolved, one partially resolved and 52 open. The full audit and merge gates remain incomplete.


## 42. Broker source provenance review

DOC-REG-060 records that the Capital.com endpoint map, authentication/session statements and numeric rate-limit/streaming claims remain documentation snapshots without exact pinned official API revision/retrieval fingerprints and per-claim account/environment evidence. These claims have been explicitly labelled `VERIFY_AGAINST_BROKER_SPEC`; no production throttles or broker mutations are authorized by the snapshots. Closure requires exact source provenance, sanitized fixtures and controlled DEMO evidence.

DOC-REG-059 was extended to correct the illustrative `schema_version` from `1.0` to `1.0.0` in both Capital Allocation and the Capital.com API Endpoint Map. Both examples were re-fetched after correction.

The discrepancy register now contains 60 row-level records: seven limited-scope resolved, one partially resolved and 52 open. Broker capability verification, all 142-document substantive audit, exact-head CI and owner approvals remain incomplete.


## 43. Additional pinned NautilusTrader source/test-source verification

AIR-DOC-AUDIT-002 v0.4.3-proposed records independent re-fetch of ten additional NautilusTrader v2.0.0rc11 source/test files and three v1.231.0 queue/shutdown source/test files, with exact blob SHAs and selected assertion inspection. The v2 review inspected algorithm child-order routing through RiskEngine, TWAP size-grid/precision behavior, Python callback access guards, event-store writer acknowledgement/backpressure, integrity verification, replay, backtest panic isolation and live reconciliation test sources. The v1 review re-confirmed the pending producer put-task helper and the absence of its invocation in the inspected engine kill paths; selected shutdown tests do not assert pending producer-task cleanup.

No NautilusTrader test, build, benchmark, runtime or Airbase differential test was executed. These are pinned source/test-source findings only. The v2 tag remains an unsigned/unverified prerelease; v1.231.0 remains a separate historical reference. License/provenance review, complete subsystem/test coverage, actual authorized test execution and Airbase conformance evidence remain open. This pass does not close any row-level discrepancy or authorize dependency adoption.

The discrepancy register remains at 60 row-level records: seven limited-scope resolved, one partially resolved and 52 open. Full 142-document substantive audit, owner approvals, exact-head CI and final integration review remain pending.


## 44. Expanded scoped relative-link validation

AIR-DOC-AUDIT-004 section 9 records a 20-document relative-link path check at canonical branch commit `7b266c7e66699f26301fc33af3881d54c0672954`. It inspected 145 Markdown relative links and found zero missing relative path targets. The scope includes the eight selected documents, six audit records, two pinned NautilusTrader research records, the canonical OMS state machine, Capital Allocation and three Capital.com broker specifications.

This is not repository-wide link closure: heading-anchor validity, external URL reachability, rendered Markdown and the remaining repository links are still unverified. The audit register remains at 60 records: seven limited-scope resolved, one partially resolved and 52 open. No merge gate is satisfied by this scoped check alone.


## 45. AI governance, security and supply-chain review

AIR-DOC-AUDIT-002 v0.4.4-proposed records substantive review pass 12 across ten AI/security artifacts: agent specifications, tool-permission matrix, AI decision audit, AI governance, AI safety controls, AI system architecture, model integration, model evaluation, threat model and supply-chain release.

The review reconfirmed the intended security boundary: AI outputs are untrusted proposals; deterministic services retain trading authority; the Tool Gateway is the sole authorization path; agent workers have no broker credentials, broker network route or trading-aggregate write access; and model/prompt/tool/data changes require evaluation. No implementation or security-test result is inferred from these specifications.

Existing open findings were refined, not closed:
- DOC-REG-051: 20 named AI audit event types still require canonical event ID/schema mapping or a separately registered internal audit-event family.
- DOC-REG-052: model lifecycle and evaluation-stage vocabularies still require a state-machine crosswalk.
- DOC-REG-054: four agent roles lack explicit permission profiles; Market Intelligence/Market analyst and Operations Assistant/Ops assistant also require stable role IDs or explicit aliases.

No prompt-injection, penetration, tool-gateway, provider, SBOM, signature, or runtime test was executed. The discrepancy register remains at 60 records: seven limited-scope resolved, one partially resolved and 52 open. Full 142-document substantive review and all approval/CI gates remain pending.


## 46. Frontend/backend contract review pass 13

AIR-DOC-AUDIT-002 v0.4.5-proposed records substantive review of ten frontend/backend artifacts: State Management, Screen Specifications, Command Center/Workspace, UI Architecture, API/Internal Protocols, WebSocket/Streaming, Service/Module Ownership, Database/Data Model, Broker Adapter/Internal Messaging and IAM/Authorization.

The review confirmed that the 20-screen inventory in UI Architecture matches the 20 modules in the detailed Command Center specification and that the five workspace presets are represented consistently. It also confirmed that the backend service catalogue prohibits broker-account lifecycle operations and preserves Risk Authority, OMS, EMS, adapter and accounting boundaries.

DOC-REG-020 remains open but is partially clarified: Command Center v1.0.1-proposed now distinguishes command-processing labels from canonical OMS states and EMS attempt diagnostics; full route/action/state mapping and consumer-driven contract tests remain pending. DOC-REG-059 was extended to correct the Frontend State Management illustrative schemaVersion from `1.0` to `1.0.0`.

No new row-level discrepancy was opened. The register remains at 60 records: seven limited-scope resolved, one partially resolved and 52 open. The full audit, owner approvals, exact-head CI and runtime verification remain incomplete.


## 47. SemVer consistency review across selected contract examples

DOC-REG-059 was expanded after reviewing selected quant, strategy, frontend, broker and notification contract examples. Thirteen illustrative envelopes had used the non-SemVer string `1.0` in `schema_version` or `schemaVersion`. All thirteen were corrected to string `1.0.0`, their document versions advanced to 1.0.1-proposed, and each corrected file was re-fetched. The affected list is recorded in AIR-DOC-AUDIT-006 section 14.

This closes DOC-REG-059 for the thirteen scoped examples only. It does not establish repository-wide schema-version consistency; a full scan and automated contract-version validation remain pending. No runtime schema or application code changed.


## 48. Notification position-event registry reconciliation

DOC-REG-061 identifies that Notification Architecture listed AIR-EVT-POS-001 through AIR-EVT-POS-008 while canonical EVENT-CONTRACTS contains only AIR-EVT-POS-001 / `position.reconciled`. Seven source-event IDs/types are therefore not registered in the canonical contract. Notification Architecture v1.1.2-proposed now labels POS-002..008 as proposed notification mappings only; it does not assert they are approved producer contracts or emitted events.

Closure requires Position and Event Platform owners to approve stable IDs, schemas, producers/consumers, versioning and compatibility policy, register them in EVENT-CONTRACTS, and validate consumers against the registry. The discrepancy register now contains 61 records: seven limited-scope resolved, one partially resolved and 53 open.


## 49. Exact-commit upstream NautilusTrader CI verification

The audit independently queried GitHub Actions for both pinned upstream commits and verified successful workflows at the exact SHAs:

- **NautilusTrader v2.0.0rc11** commit `94490f6e9c61db83253c19a082f45c4ab1079772`: build run `49192654128` succeeded (38 jobs; Rust tests and Python 3.13/3.14/3.15 test jobs succeeded); Docker `49192653940` and docs `49192654058` succeeded.
- **NautilusTrader v1.231.0** commit `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`: build run `30745762719` succeeded (31 jobs; Rust tests and build matrix succeeded); security audit `30745762716` succeeded (7 jobs, including OSV, pip-audit, cargo-audit, cargo-deny and cargo-vet); Docker `30745762756` and docs `30745762725` succeeded.

These are upstream CI results, not tests run by Airbase. The earlier “not executed” statements in source-review sections refer to direct execution by this audit; Section 49 records the later verification of upstream CI. The job summaries do not identify the result of each individual inspected test name. No Airbase differential test, targeted queue-saturation stress test, broker DEMO test, benchmark or Airbase runtime was executed. Neither CI success nor source review establishes compatibility certification or dependency approval.


## 50. Latest scoped link validation

At canonical branch head `5021e0edc6e5528e40d3710f1c8c17f55c4a7e9f`, a refreshed relative-path check covered 20 documents and 142 Markdown links. It found zero missing relative path targets, including all 127 links in `docs/README.md`. This does not establish heading-anchor validity, external URL reachability, rendered Markdown correctness or repository-wide link closure.


## 51. Quality, market-data, instrument and operations review pass 14

AIR-DOC-AUDIT-002 v0.4.9-proposed records substantive review of ten artifacts covering validation, broker test/deployment gates, deterministic simulation, performance/reliability, charting/analytics, data catalog, instrument model, data architecture, real-capital release gates and incident runbooks.

The review reconfirmed that performance targets remain provisional until benchmarked, broker facts require official source/DEMO evidence, instrument capabilities are unsupported until verified, and account lifecycle remains separate from Airbase authorization. No benchmark, broker DEMO, restore/failover drill, fault-injection test or LIVE gate was executed.

DOC-REG-062 records two escaped-newline defects in Validation Strategy and Deterministic Simulation. Both were corrected, versioned and re-fetched; zero literal backslash-n sequences remain in those two files. A repository-wide formatting scan remains pending.

The discrepancy register now contains 62 records: eight limited-scope resolved, one partially resolved and 53 open.


## 52. Architecture and governance review pass 15

AIR-DOC-AUDIT-002 v0.5.0-proposed records substantive review of Autonomous Operations, C4, Component Specifications, Deployment/Environments, Repository Structure, Claims/Provenance, Contract Registry, the historical consistency review, Glossary and Interface Boundary Registry.

Static checks found that all 36 component event names are present in EVENT-CONTRACTS and all 19 public API route entries are present in INTERFACE-BOUNDARY-REGISTRY. Architecture and deployment specifications preserve the intended authority boundaries and broker-account lifecycle invariant.

Two audit corrections were made:
- The earlier inventory row claiming AIR-NT-COMPAT-001 had a header/revision mismatch was stale. The current header and revision history both record 0.4.0-rc11-source-verified; the row was corrected.
- The C4 container view groups OMS and Position/ITME in one box, while Component Specs defines separate ownership. DOC-REG-006 now requires the diagram to label these as distinct bounded-context modules within the modular core or explain a deliberate deployment grouping.

No new row-level discrepancy was opened. The discrepancy register remains at 62 records: eight limited-scope resolved, one partially resolved and 53 open.
