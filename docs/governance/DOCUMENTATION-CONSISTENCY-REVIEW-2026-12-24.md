# Documentation Consistency Review — 2026-12-24

**Document ID:** AIRBASE-GOV-AUDIT-001  
**Version:** 1.2.0-proposed  
**Status:** Review findings; remediation in progress  
**Owner:** Engineering Governance / System Architecture  
**Last reviewed:** 2026-12-24  
**Applicable baseline:** Airbase Trader Pro engineering baseline 1.x  
**Review baseline:** `main` at `1100c8344f07bac5ce4cee179d200a242d692e7b`  
**Review scope:** Repository inventory and cross-domain engineering review of normative requirements, architecture, API/event contracts, schemas, OMS/risk/position lifecycle, broker integration, UI, AI, quality, operations and CI.

## 1. Executive assessment

The repository contains a broad and generally coherent engineering specification baseline. This review is a historical snapshot at `1100c8344f07bac5ce4cee179d200a242d692e7b`; its finding IDs DOC-001 through DOC-010 are reserved to this review and must not be reused by later audit registers. It consistently establishes several critical safety principles: central deterministic risk authority, broker-neutral intents, OMS/EMS separation, broker-confirmed execution truth, reconciliation before retry after ambiguous submission, DEMO/LIVE isolation, least-privilege AI, append-only evidence, and preservation of broker account existence/configuration.

The repository is not an implemented or production-approved trading system. The review confirms that documents describe proposed behavior and logical target architecture; the repository completeness review also records that deployable engine, broker integration, database migrations, strategy fleet and workstation implementation/evidence are outstanding.

**Disposition: Do not treat the documentation baseline as internally closed or production-ready.** The most important remaining work is semantic reconciliation of competing state-machine and event definitions, selection of a single physical schema/migration authority, and expansion of CI from structural checks to contract-aware validation.

## 2. Review method and coverage

The review inventoried the recursive `main` tree at `1100c8344f07bac5ce4cee179d200a242d692e7b` (162 tree entries, 135 tracked blobs, 130 Markdown files) and examined repository governance and automation, documentation index, completeness review, master mandate, SAD/C4/ADRs, component/service ownership, domain model, API and event contracts, backend protocol and persistence specifications, data architecture/schema, broker capability and execution specifications, OMS/EMS, risk, position management, UI/backend contracts and screen specifications, AI safety, traceability, validation, broker deployment tests, operations runbooks and LIVE gates.

This is a repository-wide structural inventory with targeted deep cross-document review of the highest-risk interfaces. It is not a claim that every line of all 135 files, every rendered drawing, or any unimplemented runtime behavior has been independently verified. The findings below identify concrete inconsistencies observed and the additional review required.

## 3. Findings and required disposition

### DOC-001 — Competing order lifecycle definitions
**Severity:** P1 — safety-critical contract inconsistency  
**Disposition:** Documentation reconciliation completed in PR #19 as a proposed canonical design; owner approval, implementation and verification remain pending.  
**Evidence:** `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md`, `docs/interfaces/API-CONTRACTS.md`, `docs/trading/EXECUTION.md`, `docs/quant/ORDER-MANAGEMENT-SPECIFICATION.md`, `docs/broker/CAPITAL-COM-EXECUTION-AND-POSITION-SYNC-SPEC.md`, `docs/quant/EXECUTION-MANAGEMENT-SPECIFICATION.md`, `docs/quality/BROKER-TESTING-DEPLOYMENT-SPEC.md`, `docs/architecture/SAD.md`, `docs/architecture/DOMAIN-MODEL.md`, `docs/architecture/C4.md`, frontend state/screen specifications and operations runbook.

The original conflict arose because the API, execution, OMS and broker specifications mixed logical order lifecycle states with per-dispatch transport/confirmation states.

**Resolution applied:** A canonical OMS Order state machine and a separate EMS ExecutionAttempt state machine now have explicit ownership, state definitions, transition tables, Mermaid diagrams, ambiguity/retry/cancel/fill semantics and verification cases. API, OMS, EMS, broker and broker-testing specifications now reference the canonical lifecycle; SAD and domain model use canonical state/event names; C4 sequence view distinguishes the two aggregates; frontend state/screen contracts define user-facing labels and disable unsafe retry; the incident runbook references the canonical procedure; ADR-016 records the proposed architecture decision; REQ-EXE-008..010 and REQ-UX-019 have requirement-level mappings; existing REQ-EXE-001..007 meanings remain unchanged.

**Remaining acceptance:** OMS, EMS, Risk, Data and Frontend owners must approve the semantics. Event payload schemas, physical migrations and executable runtime tests remain pending; DOC-002 and DOC-003 have separate documentation-level reconciliations recorded below. No runtime behavior is claimed as implemented or verified.

### DOC-002 — Event naming and catalogue drift
**Severity:** P1 — integration/contract inconsistency  
**Disposition:** Documentation reconciliation completed in PR #19 as a proposed canonical taxonomy; domain-owner approval, machine-readable schemas and executable compatibility tests remain pending.  
**Evidence:** `docs/interfaces/EVENT-CONTRACTS.md`, `docs/architecture/COMPONENT-SPECS.md`, broker messaging, WebSocket, notification and Black Box specifications.

**Resolution applied:** Canonical transport event IDs/types and proposed per-event schema versions are now registered in EVENT-CONTRACTS.md. Component PascalCase labels map to canonical wire types; OMS and EMS state changes use separate event types; broker facts retain source attribution. Event schema_version is a string SemVer, distinct from platform/document release. Broker messaging, WebSocket, notifications, audit and registry now reference the canonical event authority. ADR-017 records the proposed decision.

**Remaining acceptance:** Event Platform and each producer/consumer owner must approve payload semantics and compatibility. Machine-readable JSON Schema/AsyncAPI files, producer/consumer inventory evidence and compatibility CI remain pending. No runtime producer/consumer behavior is claimed as implemented or verified.

### DOC-003 — Multiple schema authorities
**Severity:** P1 — persistence correctness and migration risk  
**Disposition:** Documentation reconciliation completed in PR #19 as a proposed canonical model and migration policy; Data Platform/domain-owner approval and physical migration implementation remain pending.  
**Evidence:** `docs/data/SCHEMA-SPECIFICATION.md`, `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md`, `docs/data/DATA-ARCHITECTURE.md`, `docs/trading/PORTFOLIO-ACCOUNTING.md`.

**Resolution applied:** SCHEMA-SPECIFICATION.md is now the sole canonical logical schema and ownership authority. It explicitly maps OMS Order, OrderTransition, EMS ExecutionAttempt, ExecutionAttemptTransition, BrokerExecutionFact, position projection and reconciliation records. The backend database specification is derivative and its SQL is explicitly partial/non-deployable. The proposed sole physical migration root is `database/migrations/postgresql/`; the repository baseline has no migration directory or executable schema, so this is a planned path, not existing implementation. Event schema_version is aligned to string SemVer.

**Remaining acceptance:** Data Platform, OMS, EMS, Risk, Portfolio and Security owners must approve entities, keys, constraints, retention and RLS. The physical migration root, complete DDL, migration ledger, checksums, migration runner, schema drift checks, clean-install/upgrade/restore tests and deployment procedures remain unimplemented. No database migration is claimed to have run.

### DOC-004 — API surface overlap and trust classification
**Severity:** P1 — security and integration clarity  
**Disposition:** Documentation reconciliation completed in PR #19 as a proposed interface-boundary baseline; Security/API/Broker/Fleet owner approval and runtime enforcement remain pending.  
**Evidence:** `docs/interfaces/API-CONTRACTS.md`, `docs/backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md`, `docs/backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md`, `docs/backend/WEBSOCKET-AND-STREAMING-SPECIFICATION.md`, `docs/governance/INTERFACE-BOUNDARY-REGISTRY.md`, C4.

**Resolution applied:** The new interface registry classifies public client REST, internal synchronous application operations, strategy worker intent protocol, AI tool protocol, durable events, operator WebSocket, adapter-private BrokerPort and broker-external APIs. API-CONTRACTS.md is the sole public REST route inventory. Backend protocol documentation now lists internal application commands rather than a competing REST path inventory. BrokerPort is explicitly adapter-private; C4 includes a trust-boundary diagram; ADR-019 records the proposed decision.

**Remaining acceptance:** IAM scope names, public route permissions, workload identities, network egress rules and negative tests must be approved and implemented. No runtime boundary enforcement is claimed as implemented or verified.

### DOC-005 — Requirement traceability remains partly grouped
**Severity:** P2 — assurance/coverage gap  
**Evidence:** `docs/governance/TRACEABILITY.md`, `docs/governance/SEVEN-DOMAIN-TRACEABILITY.md`.

The existing matrices provide useful domain/component/contract/UI/verification summaries, but some rows still group requirement ranges. This PR adds atomic mappings for the DOC-001 OMS/EMS, DOC-002 event, DOC-003 schema, DOC-004 interface and SYS-FAIL-001..012 critical test slices. The full requirement population still lacks implementation package, UI/help/runbook, exact test ID and evidence commit/run mappings for every atomic requirement.

**Resolution applied:** Preserve the current matrices as indexes and add requirement-level DOC-001..004 and SYS-FAIL mappings with explicit NOT_IMPLEMENTED/NOT_VERIFIED status. **Remaining:** complete the same mapping for every remaining atomic requirement, including implementation packages, user documentation and exact evidence; never infer from a document reference.

### DOC-006 — Capability maturity and artifact status vocabularies need separation
**Severity:** P2 — governance ambiguity  
**Evidence:** `docs/MASTER-ENGINEERING-MANDATE.md` uses capability maturity terms (Specified, Implemented, Tested, Integrated, Operational, Production-approved); the documentation index previously used Accepted/Tested while individual documents use Proposed and pending language.

These labels describe two different things: artifact lifecycle and system capability maturity.

**Required resolution:** Use Draft/Proposed/Approved/Implemented/Verified/Deprecated/Retired for artifact lifecycle. Retain capability maturity as a separate evidence-backed dimension and define its meanings in the governance standard. A document's Approved status does not imply the described feature is implemented or verified.

### DOC-007 — State-machine semantics are not consistently reflected in UI and operator docs
**Severity:** P1 — operator safety  
**Evidence:** `docs/frontend/SCREEN-SPECIFICATIONS.md`, `docs/frontend/STATE-MANAGEMENT-AND-UI-BACKEND-CONTRACTS.md`, order, position, broker and operations specifications.

The canonical OMS/EMS lifecycle now has an explicit UI label/action projection in the state-machine specification and frontend state/screen documents. Runtime screen implementation, accessibility behavior and E2E evidence remain pending.

**Required resolution:** For each canonical state, define API representation, user-visible label, permitted action, confirmation requirement, stale/unknown behavior, accessibility announcement, telemetry and runbook. Ensure UI cannot represent a local request as broker-confirmed execution or flatness.

### DOC-008 — Architecture diagrams need a governed source-to-text relationship
**Severity:** P2 — architecture drift risk  
**Evidence:** C4 diagrams in `docs/architecture/C4.md`, Mermaid state/flow diagrams embedded in trading and operational specifications, visual architecture package and screen diagrams.

C4 sequence and interface trust-boundary diagrams have been reconciled with the canonical OMS/EMS and interface registries. Repository-wide stable diagram IDs, owner/source metadata and automated diagram/service/event conformance remain pending.

**Required resolution:** Register each normative diagram with ID, view type, owner, source document and version. Derive diagrams from canonical service/contract/state definitions where possible. Validate service names, trust boundaries, data flows and state labels. Exported images must be reproducible and non-authoritative unless explicitly designated.

### DOC-009 — CI does not yet validate semantic consistency
**Severity:** P1 — governance enforcement gap  
**Disposition:** Initial static documentation governance, route/catalogue/entity compatibility and PR impact checks implemented and passed in CI runs #106 and #131 on commit `37ca02c564078d65e12bac2fc785fbe3d686cf2f`. Both docs-integrity and repository-policy jobs passed.  
**Evidence:** `scripts/check_docs.py`, `scripts/check_contract_compatibility.py`, `scripts/check_doc_impact.py`, `.github/workflows/ci.yml`, `.github/workflows/docs.yml`, `.github/PULL_REQUEST_TEMPLATE.md`.

**Implemented and CI-verified:** 42 required artifacts, local Markdown links, controlled metadata and unique document IDs, 212 unique requirement definitions, 37 canonical event contract IDs/types/schema versions, 24 unique lowercase kebab-case service IDs, 19 unique public API routes, OMS/EMS state-machine cross-references (including quant EMS and broker-testing specifications), canonical schema entity presence, backend DDL derivative guard, outbox string schema version, route/event/entity catalogue compatibility against PR base, and structured PR impact fields.

**Explicitly pending:** OpenAPI request/response payload compatibility; JSON Schema/AsyncAPI payload compatibility; physical migration root, migration runner/checksum ledger/schema drift; generated diagram consistency; model-checked state transition consistency; runtime producer/consumer and code-level contract tests. CI reports absent baselines as PENDING rather than claiming these checks passed.

**Required resolution:** Continue staged implementation only after owner-approved machine-readable contracts exist. Keep manual owner reviews and critical safety checks blocking until automation is evidenced.

### DOC-010 — Architecture and broker capability claims are correctly cautious but need evidence binding
**Severity:** P1 — external integration uncertainty  
**Evidence:** SAD, broker capability matrix, Capital.com endpoint/schema, authentication/session and execution specifications.

The documents appropriately mark account discovery, streaming, order types, stops, cancellation, rate limits and regional eligibility as `VERIFY_AGAINST_BROKER_SPEC`. This is correct, but each capability needs official specification revision, retrieval date, account/region/instrument scope, evidence reference and DEMO verification result before implementation or release claims.

**Required resolution:** Maintain per-capability evidence and explicit unsupported states. Do not generalize a single successful DEMO test to all accounts, regions or instruments.

## 4. Positive architectural consistency

The following principles are repeatedly supported across the reviewed architecture and engineering documents:
- Broker accounts are preserved; Airbase trading authorization is a separate control.
- Risk Authority is the sole deterministic exposure-increasing authorization authority.
- OMS owns Airbase order state; EMS owns dispatch; broker facts/reconciliation establish execution truth; accounting owns financial postings.
- No blind retry after ambiguous broker submission.
- Broker acknowledgement, fill, cancellation request and confirmed cancellation are distinct.
- DEMO and LIVE credentials, state and permissions are isolated.
- AI and strategy workers cannot access broker credentials or bypass risk.
- Market/account/risk uncertainty fails closed for new exposure.
- Audit evidence is append-only and corrections use compensating records.
- A modular core with isolated workers is preferred over premature microservice decomposition.

These are suitable invariants for automated policy tests and architecture conformance checks.

## 5. Priority remediation plan

| Priority | Work item | Exit evidence |
|---|---|---|
| P0 | Confirm all critical safety invariants and prevent contradictory execution semantics from reaching code | Owner-approved ADR/contract baseline; negative authorization tests |
| P1 | Reconcile OMS order state vs EMS attempt/confirmation state | One approved transition model; API/event/UI mapping; property and failure tests |
| P1 | Normalize event names and version every event payload | Registry complete; producer/consumer map; compatibility CI |
| P1 | Select physical schema/migration authority and reconcile logical models | Approved schema ADR; immutable migrations; drift/restore tests |
| P1 | Classify all API surfaces and broker mutation boundaries | Endpoint registry; IAM matrix; contract tests |
| P1 | Expand semantic documentation CI | Required checks and test fixtures; demonstrated failure on intentional inconsistency |
| P1 | Bind broker capabilities to official revision and DEMO evidence | Per-capability evidence matrix |
| P2 | Complete atomic requirement-to-implementation/UI/test/manual/evidence mapping | No unowned or unverified requirement hidden in grouped ranges |
| P2 | Register and validate diagrams | Diagram inventory and service/state consistency checks |
| P2 | Standardize metadata and capability maturity reporting | Repository-wide lint and status audit |

## 6. Acceptance and release boundary

This review and the governance PR are documentation work only. They do not demonstrate that runtime components pass the proposed test matrix. No real-money autonomous deployment is approved by this review. Release gates, independent technical/risk/security/operations sign-offs and explicit operator authorization remain mandatory.

Capital.com DEMO and LIVE account existence/configuration must remain intact. Emergency controls may restrict Airbase-originated trading authorization and exposure, never disable or close broker accounts.

## 7. Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0-proposed | 2026-12-24 | Initial cross-document review and prioritized consistency findings. |


## 8. Phase C readiness finding

**Disposition:** BLOCKED — no executable trading implementation or runtime test harness exists in the reviewed repository snapshot. At this review's historical commit (`1100c8344f07bac5ce4cee179d200a242d692e7b`), the tree contains 135 tracked blobs: 130 Markdown files, 2 scripts and 3 GitHub workflow/template/configuration files. The later audit baseline and active documentation branch have different counts; see AIR-DOC-AUDIT-001 for exact tree snapshots. No tracked runtime source, test suite or physical migration implementation is established by this historical count.

The validation strategy now defines SYS-FAIL-001..012 and the Phase C entry gate. These are acceptance specifications, not executed tests. No reproducible simulation, broker DEMO execution, paper-trading evidence, failure-recovery drill, security qualification or performance benchmark is claimed. Phase C requires implementation and the exact evidence bundle before it can proceed.

## 9. Finding identifier and baseline governance

Finding identifiers DOC-001 through DOC-010 in this document are stable identifiers for the findings defined in Section 3. They are not a repository-global namespace and must not be reused by another audit. The repository-wide inventory register uses AIR-AUD-001 through AIR-AUD-008 to avoid collision. In particular, this document's DOC-001 means "Competing order lifecycle definitions"; AIR-AUD-001 means "Repository inventory snapshot counts and finding-ID namespace". See [AIR-DOC-AUDIT-001](../audit/AIR-DOC-AUDIT-001-COMPLETE-DOCUMENTATION-AUDIT.md).

The historical count in Section 8 is tied to the review baseline commit, not a statement about the current branch. The inventory register records three independently verified snapshots: 1100c834... (135 blobs / 130 Markdown), db7b5db... (143 blobs / 136 Markdown), and the current audit branch (149 blobs / 142 Markdown).

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Clarified immutable historical baseline counts and reserved DOC-001..010 finding identifiers; linked the repository-wide AIR-AUD namespace. |


## 10. Current disposition after repository-wide and RC11 reconciliation

The table below updates the status of the stable DOC finding IDs in this review. These IDs are distinct from the AIR-AUD finding namespace in AIR-DOC-AUDIT-001. "Documentation reconciled" does not imply implementation, runtime verification or owner approval.

| Finding | Current status | Work now reflected in canonical documents | Remaining acceptance / evidence |
|---|---|---|---|
| DOC-001 | PARTIALLY RESOLVED | Canonical OMS Order and EMS ExecutionAttempt state machines remain authoritative; AIR-TRD-POSITION-STATE-001 adds separate netting/hedging position and protection state machines; frontend state projection now maps position states to user-visible labels and safe actions. | OMS/EMS/Risk/Position owner approval; machine-readable event payloads; physical migrations; runtime state-machine and UI tests. |
| DOC-002 | PARTIALLY RESOLVED | EVENT-CONTRACTS registers position fact events AIR-EVT-POS-001..008 and scoped payload requirements; position state machine references registered event IDs. | JSON Schema/AsyncAPI payload definitions, producer/consumer inventory and compatibility CI; domain-owner approval. |
| DOC-003 | PARTIALLY RESOLVED | SCHEMA-SPECIFICATION remains the sole field-level logical schema authority; AIR-DB-001 now aligns canonical entity names and key fields and adds ledger, allocation, protection and agent provenance entities. Schema version 2.4.0 reconciles broker account, instrument precision, risk evaluation sequence, position aggregate version, accounting evidence and audit/configuration attributes. | Full FK/cardinality/index/retention review; typed source-fact reference design; PostgreSQL DDL/migrations, clean-install/upgrade/restore tests and owner approval. |
| DOC-004 | PARTIALLY RESOLVED | Interface boundary registry, public REST route authority, adapter-private BrokerPort and C4 trust-boundary diagram remain canonical. | IAM scope/route permission approval, workload identity and egress enforcement, and negative authorization tests. |
| DOC-005 | PARTIALLY RESOLVED | TRACEABILITY.md now maps POS-001..018 to state/event/schema ownership and proposes REQ-POS-001..005 atomic requirement slices. | Approve proposed REQ-POS IDs and complete atomic requirement-to-package/UI/help/runbook/test/evidence mapping for every remaining requirement. |
| DOC-006 | PARTIALLY RESOLVED | DOCUMENTATION-GOVERNANCE.md now separates artifact lifecycle status from capability maturity and defines evidence-based promotion gates. | Add/validate capability-maturity metadata across applicable artifacts; automate metadata validation and enforce owner evidence in CI. |
| DOC-007 | PARTIALLY RESOLVED | Frontend state-management contract maps canonical position/protection states, freshness, safe actions, unknown and reconciliation-required states; OMS/EMS UI projection remains linked to canonical state machine. | Update screen-level wireframes/copy and accessibility details; implement and execute E2E/API tests proving no optimistic closed/flat/protected claims. |
| DOC-008 | PARTIALLY RESOLVED | C4.md now assigns stable IDs, view types, owners and canonical sources to eight C4 diagrams and registers four position state diagrams. | Inventory and register all remaining normative diagrams; automate diagram/service/event/state label consistency and generated-image provenance. |

**Cross-register rule:** DOC-001..010 belong to this consistency review; AIR-AUD-001..008 belong to AIR-DOC-AUDIT-001. References must use the full ID and owning register when ambiguity is possible.

| Version | Date | Change |
|---|---|---|
| 1.2.0-proposed | 2026-12-24 | Updates DOC-001..008 dispositions after position, UI, event, schema, maturity and diagram reconciliation. |
