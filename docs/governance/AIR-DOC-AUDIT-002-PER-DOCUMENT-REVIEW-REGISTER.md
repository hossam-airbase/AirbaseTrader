# AIR-DOC-AUDIT-002 — Per-Document Review Register

**Document ID:** AIR-DOC-AUDIT-002  
**Version:** 0.5.0-proposed  
**Status:** 142/142 baseline candidates have individual first-pass inventory/review records; full substantive content review, discrepancy closure and independent semantic validation remain pending  
**Owner:** Engineering Governance (proposed; owner approval pending)  
**Inventory snapshot:** `842da3333ec5d3618e89fb57b01bc10d49d0d744`  
**Inventory authority:** Recursive Git tree at the snapshot above  
**Review method:** Direct source-file retrieval by pinned blob SHA, with metadata/header and representative-section inspection. This is first-pass screening, not a claim that every line, cross-reference, diagram or embedded contract in every file has received deep review. Metadata values are transcribed only when present; absent fields are recorded as missing, not inferred.

## 1. Purpose and evidence rules

This register is the row-level companion to AIR-DOC-AUDIT-001. It records actual source metadata, document purpose/authority, dependencies, findings, required corrections, and verification evidence. A document is not considered approved merely because it has been read.

- **Observed** means directly present in the fetched source or the inspected representative sections.
- **First-pass record** means inventory path, metadata screening, intended role, apparent dependencies and initial findings are recorded. It does not mean full semantic review is complete.
- **Missing** means no explicit value was found in the inspected content.
- **Proposed** means a reviewer recommendation, not an accepted decision.
- **Not verified** means a dependency or behavior requires source, owner, broker, legal or runtime evidence.
- No test is marked passed unless an execution record identifies the exact test, revision, command, environment and result.
- The pinned baseline inventory contains 142 candidates. Record numbers are unique review-record identifiers, not a claim about lexicographic path order. The per-document register itself was created after the baseline snapshot and is therefore tracked as a post-snapshot governance artifact, not counted among the original 142.

## 2. Individual review records

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 1 | `.github/ISSUE_TEMPLATE/engineering-task.yml` | ID/version/status/owner: Missing (YAML form schema only) | GitHub intake template; collects problem, acceptance, dependencies, risks and failure modes. Not a requirements authority. | GitHub issue forms; requirement and change-control conventions. | Add stable work-item/requirement linkage and explicit verification/evidence fields; validate YAML form schema. | Static structure inspected; GitHub form rendering not verified. **PARTIAL** |
| 2 | `.github/PULL_REQUEST_TEMPLATE.md` | ID/version/status/owner: Missing | Change-control template; asks for summary, change impact and verification, including trading/broker/DEMO/LIVE boundary. | ADRs, change-impact checker, CI evidence, release gates. | Require exact tested head SHA, commands/environment, outcomes, evidence links, reviewer dispositions and explicit not-run status. | Content inspected; template use/enforcement not proven. **PARTIAL** |
| 3 | `.github/copilot-instructions.md` | ID/version/status/owner: Missing | AI coding assistant guidance; instructs reading core project documents and respecting invariants. | `/agent.md`, README, docs index, project completeness review, broker specs. | File paths and authority precedence should be checked against actual repository tree and canonical authority registry; avoid duplicate/conflicting rules. | Content inspected; actual Copilot behavior not testable from document. **PARTIAL** |
| 4 | `.github/workflows/ci.yml` | ID/version/status/owner: Missing | CI workflow for repository safety policy; workflow definition, not proof of execution. | GitHub Actions, `scripts/check_repo_policy.py`, pinned checkout action. | Add explicit permissions/minimal token, concurrency/cancellation policy and artifacted run evidence as appropriate; ensure branch protection actually requires checks. | Workflow source inspected; exact-head run evidence tracked separately. **PARTIAL** |
| 5 | `.github/workflows/docs.yml` | ID/version/status/owner: Missing | Documentation workflow invoking docs, contract compatibility and PR impact checks. | `check_docs.py`, `check_contract_compatibility.py`, `check_doc_impact.py`. | Current curated checks do not prove semantic completeness, anchors, diagrams, payload schemas or all-document metadata; expand registry-driven validation. | Workflow source inspected; passing workflow cannot replace semantic audit. **PARTIAL** |
| 6 | `CONTRIBUTING.md` | ID/version/status/owner: Missing | Contributor onboarding and contribution rules; subordinate to agent contract, accepted ADRs and canonical specs. | README, agent.md, PR template, license and security policy. | States no license selected; ensure repository-level license state is consistent and clearly block assumptions about reuse. Confirm branch protection statement remains current. | Content inspected; contributor workflow not independently exercised. **PARTIAL** |
| 7 | `README.md` | Title observed; ID/version/owner: Missing; maturity statement: foundation/specification | Public project overview and navigation; not detailed domain contract. | Docs index, master mandate, architecture, broker specs, governance and license. | Maturity boundary is explicit. Keep all capability claims aligned with implementation evidence; current unprotected-main and no-license statements require periodic repository-state verification. | Content inspected; links and claims require automated/periodic validation. **PARTIAL** |
| 8 | `SECURITY.md` | Title observed; ID/version/owner: Missing | Vulnerability reporting and high-level security invariants. | Threat model, supply-chain release, IAM, AI safety, incident runbooks. | Reporting route depends on private vulnerability reporting availability; verify repository setting. Add response SLA/triage ownership and supported versions when maintainers define them. | Content inspected; private reporting setting and response operations not verified. **PARTIAL** |
| 9 | `agent.md` | ID absent; version 1.0.0; status approved repository-wide AI and engineering contributor contract; authority points to approved requirements/baseline/ADRs/contracts | Normative contributor operating contract. | README, SRS, SAD, accepted ADRs, API/event/domain contracts, security/risk invariants. | Status says approved while referenced architecture and contracts include proposed states; authority must be precise and distinguish binding invariants from proposed design. Ensure document authority does not overrule account lifecycle preservation or operator LIVE authority. | Content inspected; approval record and rule-to-contract traceability not yet verified. **PARTIAL / GOVERNANCE REVIEW** |
| 10 | `docs/MASTER-ENGINEERING-MANDATE.md` | ID AIRBASE-MASTER-ENG-001; version 1.2.0-proposed; status proposed; authority claims product mission and approved seven-domain architecture | Product/system engineering mandate and cross-domain requirements baseline. | SRS, SAD, domain model, component specs, ADRs, API/event/schema contracts, release gates. | Authority phrase “approved seven-domain architecture” conflicts with proposed status/owner review and proposed technology choices unless approval evidence is linked. Split binding product invariants from unapproved architecture. | Content inspected; owner approval and requirement traceability not verified. **PARTIAL** |
| 11 | `docs/PROJECT-COMPLETENESS-REVIEW.md` | Baseline commit and date observed; document ID/version/owner missing; disposition says specification baseline, not implemented/live-approved | Whole-project completeness/gap review; assessment, not canonical contract. | README, all domain specs, security, AI runtime, accounting, operations and release gates. | Historical review uses a prior baseline SHA; update or label as historical snapshot. Statements about repository contents and missing implementation must be revalidated against current head. | Content inspected; inventory assertions need exact-head comparison. **PARTIAL / SNAPSHOT STALE** |
| 12 | `docs/README.md` | Baseline 1.4.0-proposed; status comprehensive specification baseline, implementation/independent architecture acceptance pending; owner/ID missing | Documentation index and declared authority map. | All 142 inventory candidates and canonical contract register. | Index references need parity validation against all inventory candidates; index status and linked document maturity must not imply approval. Validate local links and anchors. | Content inspected; full link/anchor/index parity not executed. **PARTIAL** |
| 13 | `docs/ai/AGENT-COMMUNICATION-CONTRACTS.md` | ID AIRBASE-AI-MSG-001; version 1.0.0-proposed; status normative messaging contract; owner missing | Agent message envelope, routing and delivery contract. | AI agent specs, event contracts, IAM, Tool Gateway, audit specification, schema registry. | Clarify whether the bus is internal agent transport or shares canonical domain event envelope; align delivery guarantees, idempotency, retention and schema compatibility with EVENT-CONTRACTS. | Acceptance cases listed; no executable contract tests evidenced. **PARTIAL** |
| 14 | `docs/ai/AI-AGENT-SPECIFICATIONS.md` | ID AIRBASE-AI-AGENT-001; version 1.0.0-proposed; status normative agent contract; owner missing | Agent manifest, capability scope, lifecycle and output restrictions. | AI governance, tool permission matrix, context architecture, messaging, model evaluation, IAM. | Manifest includes model/prompt/schema references; define registry ownership, immutable digest verification, revocation propagation and compatibility policy. Maintain proposal-only output boundary. | Acceptance concepts inspected; schema validator/runtime evidence absent. **PARTIAL** |
| 15 | `docs/ai/AI-DECISION-AUDIT-SPECIFICATION.md` | ID AIRBASE-AI-AUDIT-001; version 1.0.0-proposed; status mandatory evidence contract; owner missing | AI decision provenance and audit event contract; explicitly not trading ledger or chain-of-thought store. | EVENT-CONTRACTS, audit/black-box recorder, IAM, retention, model/tool registries. | Reconcile event envelope and retention/deletion semantics with canonical event and data governance; define transactional outbox/integrity and privacy controls consistently. | Acceptance list present; storage durability, hash verification and deletion propagation not demonstrated. **PARTIAL** |
| 16 | `docs/ai/AI-GOVERNANCE.md` | Status proposed runtime specification; ID/version/owner missing | AI governance overview; contributor rules live in agent.md; enforcement belongs to deterministic software. | AI system architecture, agent specs, Tool Gateway, safety, evaluation, decision audit, IAM. | Add full document metadata and explicit precedence; ensure overview does not duplicate detailed normative requirements. Keep prompts/model outputs non-authoritative. | Content inspected; runtime enforcement not implemented/evidenced. **PARTIAL** |
| 17 | `docs/ai/AI-SAFETY-CONTROLS.md` | ID AIRBASE-AI-SAFETY-001; version 1.0.0-proposed; status mandatory control baseline; owner missing | Threat/control baseline for AI workload isolation and abuse prevention. | THREAT-MODEL, IAM, network policy, Tool Gateway, audit, incident runbooks, supply-chain. | Map threats to control IDs, owners, verification methods and residual risks; reconcile isolation claims with deployment topology. Include no route to broker credentials/trading write stores and preserve existing-position observability during quarantine. | Verification scenarios listed; no red-team execution evidence. **PARTIAL** |
| 18 | `docs/ai/AI-SYSTEM-ARCHITECTURE.md` | ID AIRBASE-AI-ARCH-001; version 1.0.0-proposed; status normative design specification, implementation evidence pending; owner missing | Logical AI-plane architecture and authority boundary. | SAD, C4, component/service registry, AI governance, agent specs, event/API contracts. | Verify diagram component IDs and service boundaries against canonical registries; avoid “normative” being mistaken for approved/deployed. AI cannot control risk, orders, broker accounts, ledger or emergency actions. | Diagram/source and service mapping need validation; no implementation evidence. **PARTIAL** |
| 19 | `docs/ai/AI-TOOL-PERMISSION-MATRIX.md` | ID AIRBASE-AI-TOOLS-001; version 1.0.0-proposed; status security-critical authorization specification; owner missing | Agent-to-tool capability matrix and server-side grant enforcement. | IAM, AI agent manifests, Tool Gateway, audit events, environment/account scopes. | Define machine-readable grant schema, deny/allow precedence, resource-level scopes, revocation race behavior and audit correlation; test that no agent can invoke broker mutation or grant LIVE. | Negative tests enumerated; no policy engine execution evidence. **PARTIAL / SECURITY-CRITICAL** |
| 20 | `docs/ai/CONTEXT-AND-MEMORY-ARCHITECTURE.md` | ID AIRBASE-AI-CONTEXT-001; version 1.0.0-proposed; status privacy/security-sensitive data architecture; owner missing | Context classes, provenance and ACL-filtered retrieval; memory is not authoritative domain state. | AI governance, IAM, data classification, decision audit, domain read APIs, retention/deletion policy. | Align retention/deletion, tenant/environment ACLs and source freshness with data architecture and privacy policy; define stale broker/risk snapshot rejection and embedding rebuild controls. | Acceptance tests listed; no retrieval/restore/deletion execution evidence. **PARTIAL** |

## 3. Cross-record findings raised by this batch

| Finding ID | Severity | Affected records | Evidence and required disposition |
|---|---|---|---|
| DOC-REG-001 | High | 1–6, 8, 12, 16 | Repository templates and several governance documents lack stable document ID/version/owner/status metadata. Adopt the metadata schema from DOCUMENTATION-GOVERNANCE and classify templates/workflows under an explicit exception policy. |
| DOC-REG-002 | High | 9–10, 12 | Approval/authority wording is stronger than the proposed maturity of referenced architecture. Separate binding invariants, approved decisions and proposed designs; link approval evidence. |
| DOC-REG-003 | High | 13–20 | AI message, event, audit and tool contracts risk defining overlapping envelopes and authority. Establish canonical envelope/schema ownership and explicit references between contracts. |
| DOC-REG-004 | Critical | 9, 10, 17–19 | Security boundary must guarantee AI cannot mutate broker accounts, authorize LIVE or bypass Risk Authority. Require explicit negative tests and machine-enforced authorization evidence. |
| DOC-REG-005 | Medium | 7, 11–12 | README and completeness review are snapshot-sensitive; validate maturity claims, inventory and index parity at a pinned commit. |

## 4. Batch coverage and outstanding work

| Batch | Review record IDs | Individual records | Status |
|---|---:|---:|---|
| 1 | 1–10 | 10 | Inspected |
| 2 | 11–20 | 10 | Inspected |
| 3 | 21–30 | 10 | Inspected |
| 4 | 31–40 | 10 | Inspected |
| 5 | 41–50 | 10 | Inspected |
| 6 | 51–60 | 10 | Inspected |
| 7 | 61–70 | 10 | Inspected |
| 8 | 71–80 | 10 | Inspected |
| 9 | 81–90 | 10 | Inspected |
| 10 | 91–100 | 10 | Inspected |
| 11 | 101–110 | 10 | Inspected |
| 12 | 111–120 | 10 | Inspected |
| 13 | 121–130 | 10 | Inspected |
| 14 | 131–140 | 10 | Inspected |
| 15 | 141–142 | 2 | Inspected |

This register is not a sign-off. All 142 baseline candidates have individual content-review records; discrepancy closure, dependent-document corrections, semantic validation and owner acceptance remain open. Cross-record findings are provisional until those closure gates are evidenced.

## 5. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-proposed | 2026-12-25 | Created first 20 evidence-backed per-document records from the pinned branch-head inventory. |


## 3. Individual review records — batch 3 (candidates 21–30)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 21 | `docs/ai/INFERENCE-API-CONTRACTS.md` | ID AIRBASE-AI-API-001; version 1.0.0-proposed; status internal/external API contract; owner missing | AI task/inference API surface; proposals only, no execution endpoint. | API-CONTRACTS, IAM, AI agent specs, Tool Gateway, audit events, OpenAPI. | Proposed routes require generated OpenAPI and field-level request/response schemas; align error envelope, auth scopes, idempotency, cancellation and task state with canonical API contract. | Acceptance cases listed; OpenAPI and auth tests not evidenced. **PARTIAL** |
| 22 | `docs/ai/MODEL-EVALUATION-PROCEDURES.md` | ID AIRBASE-AI-EVAL-001; version 1.0.0-proposed; status model/agent promotion gate; owner missing | Evaluation and promotion gate for models/agents; does not grant trading authority. | Model registry, dataset governance, threat model, AI safety, monitoring, release gates. | Define reproducibility manifest, metric thresholds, evaluator independence, dataset license evidence and rollback criteria; avoid vague stage transition without state owner. | Procedure described; evaluation artifacts/threshold approvals absent. **PARTIAL** |
| 23 | `docs/ai/MODEL-INTEGRATION-SPECIFICATION.md` | ID AIRBASE-AI-MODEL-001; version 1.0.0-proposed; status provider-neutral integration contract; owner missing | Provider/model adapter and registry contract. | Inference API, model evaluation, AI governance, data classification, security and legal review. | Provider terms, data residency, retention/training, revision pinning and fallback equivalence remain provider-specific and unverified. Add adapter conformance schema and explicit allowed data classes. | Test plan listed; provider selection/legal approval absent. **PARTIAL** |
| 24 | `docs/ai/README.md` | ID AIRBASE-AI-MASTER-001; version 1.0.0-proposed; status normative design package, implementation/independent acceptance pending; owner missing | AI documentation package index and mission/authority overview. | All AI specifications, SRS REQ-AI-010–025, Epic E23, IAM, risk and ledger services. | Verify links and requirement/Epic references against canonical registry; avoid describing package as normative where individual specs remain proposed. | Content inspected; link/traceability checks pending. **PARTIAL** |
| 25 | `docs/architecture/ADRs.md` | Document-level ID/version/status/owner missing; entries individually labelled Proposed in opening statement | Collection of architecture decisions; no decision is accepted until explicit review. | SAD, implementation baseline, technology matrix, component specs, C4, domain/API/event contracts. | Add document metadata and ADR template with status, context, decision, alternatives, consequences, owner, approvers, date, supersedes/superseded-by and evidence. Confirm each decision's status is consistent with prose elsewhere. | ADR content inspected; no owner acceptance record established. **PARTIAL / APPROVAL BLOCKER** |
| 26 | `docs/architecture/ARCHITECTURE-IMPLEMENTATION-BASELINE.md` | ID AIRBASE-ARCH-BASE-002; version 1.0.0-proposed; status proposed, architecture-owner/security review required; authority and scope present; owner missing | Consolidated architecture implementation constraints; derivative of canonical architecture and contracts. | Master mandate, SRS, SAD, C4, domain model, component specs, deployment, threat model, event/data contracts, ADRs. | Large cross-reference surface needs per-section traceability to canonical authority; ensure proposal status is not contradicted by “baseline” wording; all referenced contracts/diagrams need owner and stable IDs. | Content inspected; semantic links and owner review pending. **PARTIAL** |
| 27 | `docs/architecture/AUTONOMOUS-OPERATIONS-SPEC.md` | ID AIRBASE-ARCH-OPS-001; version 1.0.0-proposed; status proposed, architecture-owner review required; authority/scope present; owner missing | Command authority and autonomous operations overview. | Master mandate, component/domain model, API/event contracts, Risk/ITME, execution, AI governance, release gates. | Translate metaphorical roles into stable component/service/aggregate IDs and ensure no overlap with detailed domain contracts; verify emergency actions preserve broker account lifecycle. | Invariants present; authority mapping and failure-state tests pending. **PARTIAL** |
| 28 | `docs/architecture/C4.md` | Document-level ID/version/owner missing; opening statement says logical target diagrams only, not deployment evidence | C4 architecture view source; diagram authority candidate. | SAD, deployment topology, component registry, interface-boundary registry, Mermaid renderer. | Add stable diagram IDs, scope, owner, revision and canonical-view mapping; validate Mermaid syntax, links and trust-boundary consistency. Diagrams must remain explicitly target-state, not deployed topology. | Diagram source inspected; renderer/anchor/semantic checks not executed. **PARTIAL** |
| 29 | `docs/architecture/COMPONENT-SPECS.md` | ID AIR-ARCH-COMP-001; version 1.2.0-proposed; status proposed for architecture review; owner missing | Component responsibility/authority matrix. | SAD, domain model, service/module specs, API/event contracts, IAM, deployment and state machines. | Validate unique component IDs and exactly one write authority per aggregate; reconcile Risk, OMS, EMS, Position Management, ITME, Reconciliation and Portfolio Accounting boundaries against detailed specs. | Acceptance requirements listed; registry parity and architecture approval pending. **PARTIAL / HIGH IMPACT** |
| 30 | `docs/architecture/DEPLOYMENT-AND-ENVIRONMENTS.md` | Status proposed; hosting provider/physical topology unselected; ID/version/owner missing | Logical deployment and environment isolation design. | C4, threat model, IAM, broker adapter, quality deployment spec, operations and release gates. | Add metadata and deployment trust-boundary IDs; test effective permission conjunction and fail-closed startup. Explicitly preserve broker-account existence across environment teardown; separate Airbase authorization from broker account lifecycle. | Logical content inspected; no physical deployment or network policy evidence. **PARTIAL / SAFETY-CRITICAL** |

### Batch 3 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-006 | High | 21, 24, 25, 28, 29 | Add stable API/ADR/diagram/component identities and machine-checked cross-reference integrity. Clarify C4 container view's `OMS and Position / ITME` grouping as distinct bounded-context modules within the proposed modular core, or document a deliberate deployment grouping; do not imply shared authority. |
| DOC-REG-007 | High | 25–30 | Architecture documents are proposed but are sometimes titled or described as baselines/normative specifications. Clarify status vocabulary and ensure no proposal is mistaken for an accepted decision. |
| DOC-REG-008 | Critical | 27, 29, 30 | Reconcile autonomous command authority, component ownership and environment teardown against the non-negotiable broker-account lifecycle invariant and separate trading authorization. |



## 4. Individual review records — batch 4 (candidates 31–40)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 31 | `docs/architecture/DOMAIN-MODEL.md` | Document ID/version/status/owner missing | Domain and service responsibility matrix; aggregate ownership overview. | Component specs, SAD, service registry, API/event contracts, lifecycle state machines, schema. | Add metadata and stable bounded-context/aggregate IDs. Clarify Capital Allocation versus Risk Authority; Position Management projection versus ITME proposal; reconciliation versus broker raw facts; Portfolio Accounting ledger authority. | Content inspected; compare all aggregate claims with canonical specs/registry. **PARTIAL / HIGH IMPACT** |
| 32 | `docs/architecture/REPOSITORY-STRUCTURE.md` | ID AIR-ARCH-REPO-001; version 1.1.0-detailed-design; status proposed target layout; owner missing | Proposed monorepo/package layout; not a current file-tree or deployed topology. | Technology ADRs, component ownership, build/dependency policy, security boundaries. | Explicitly label target-only and keep directories subordinate to accepted domain ownership; resolve Rust/Python selection only after ADR approval. | Content inspected; no implementation layout verified. **PARTIAL** |
| 33 | `docs/architecture/SAD.md` | Baseline 1.1.0-detailed-design; status proposed; ID/owner missing | System architecture description and logical planes. | Master mandate, C4, component/domain model, deployment, ADRs, threat model, requirements. | Add document ID/owner and explicit version semantics; reconcile planes and ownership with domain model; keep Capital.com facts VERIFY_AGAINST_BROKER_SPEC and avoid implied stack approval. | Content inspected; architecture approval and C4 consistency pending. **PARTIAL / HIGH IMPACT** |
| 34 | `docs/architecture/TECHNOLOGY.md` | Status candidate stack, not locked; ID/version/owner missing | Technology evaluation matrix; candidate list, not bill of materials. | ADRs, engineering standards, reference-engine research, benchmarks, supply-chain policy. | Add metadata; maintain candidate-only state; require reproducible workload benchmarks, license/security/operational assessment and approved ADR before adoption. Reconcile Rust/Go/Python wording with SAD and repository structure. | Content inspected; no technology decision approved. **PARTIAL / DECISION OPEN** |
| 35 | `docs/audit/BLACK-BOX-TRADE-RECORDER-SPEC.md` | ID AIRBASE-AUD-BBX-001; version 1.0.0-proposed; status proposed engineering baseline; owner missing | Trade lifecycle evidence and reconstruction subsystem; not execution authority or financial ledger. | Market data, Strategy/AI proposals, Risk decisions, OMS/EMS, broker reconciliation, Portfolio Accounting, event contracts. | Define event provenance, append-only integrity, retention, ordering, correction references and source-authority labels; prevent synthetic/inferred events from masquerading as broker facts. | Requirements REQ-BBX-001–014 referenced; no storage/integrity runtime evidence. **PARTIAL** |
| 36 | `docs/backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md` | ID AIRBASE-BE-API-001; version 1.0.0-proposed; status contract baseline; owner missing | Protocol selection and internal communication rules; potential cross-cutting API authority. | API-CONTRACTS, EVENT-CONTRACTS, IAM, WebSocket spec, broker adapter, schema registry. | Establish precedence versus canonical API/EVENT contracts; avoid duplicate route/envelope authority. OpenAPI 3.1 and protobuf/event schemas need generated validation and compatibility policy. | Security/test cases listed; generated schemas not evidenced. **PARTIAL / AUTHORITY OVERLAP** |
| 37 | `docs/backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md` | ID AIRBASE-BE-BROKER-001; version 1.1.0-proposed; status canonical broker-neutral port; Capital.com mapping unverified; owner missing | BrokerPort and adapter-private messaging boundary; EMS mutation, scoped reconciliation reads. | Capital.com specs/capability matrix, EMS, reconciliation, interface-boundary registry, event contracts, IAM. | Verify broker port signatures against canonical EMS/reconciliation contracts; keep vendor DTOs private and capability claims VERIFY_AGAINST_BROKER_SPEC. Explicitly prohibit account lifecycle methods and preserve separate DEMO/LIVE credentials/deployments. | Contract/test list present; no broker fixture/DEMO evidence. **PARTIAL / BROKER VERIFICATION BLOCKED** |
| 38 | `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` | ID AIRBASE-BE-DATA-001; version 1.1.0-proposed; status derivative implementation guide; canonical logical schema is SCHEMA-SPECIFICATION; owner missing | Physical database guidance; explicitly non-canonical derivative. | SCHEMA-SPECIFICATION, portfolio accounting, event store, IAM/RLS, migrations, backup/recovery. | DDL explicitly incomplete/non-deployable. Add full entity/field/FK/index/RLS crosswalk and migration ownership; ensure exact numeric/decimal semantics and immutable financial postings. | DDL not deployable; production migrations and tests absent. **PARTIAL / SCHEMA GAP** |
| 39 | `docs/backend/IAM-AUTHORIZATION-AND-CONFIGURATION-SPECIFICATION.md` | ID AIRBASE-BE-SEC-001; version 1.0.0-proposed; status security baseline, threat-model/penetration review required; owner missing | Identity, RBAC+ABAC, environment/account/resource scope and privileged action control. | Threat model, AI permission matrix, service identity, deployment, emergency control, release gates. | Formalize policy decision/obligation schema, grant revocation races and separation of duties; ensure LIVE approval is operator-controlled and emergency suspend never modifies broker account lifecycle. | Verification matrix listed; IAM implementation/penetration evidence absent. **PARTIAL / SECURITY-CRITICAL** |
| 40 | `docs/backend/OBSERVABILITY-LOGGING-AND-RECOVERY-SPECIFICATION.md` | ID AIRBASE-BE-OPS-001; version 1.0.0-proposed; status operational design baseline; RPO/RTO/retention open; owner missing | Observability, audit separation, health/readiness, backup and recovery design. | Operations runbooks, threat model, Black Box, database, event transport, reconciliation, SLO spec. | Set measurable RPO/RTO and retention only after business impact analysis; define readiness semantics tied to reconciliation/risk/audit safety; prevent telemetry loss from implying financial audit loss. | Runbook/test concepts present; no backup restore/DR or monitoring evidence. **PARTIAL** |

### Batch 4 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-009 | Critical | 31, 33, 35, 37, 38 | Establish canonical authority for aggregates, external facts, evidence and accounting; preserve broker-confirmed facts as distinct from inferred events. |
| DOC-REG-010 | High | 33, 34, 32 | Resolve technology and target topology wording through accepted ADRs; current stack remains unselected. |
| DOC-REG-011 | Critical | 37, 39 | Prove broker adapter and IAM controls cannot perform broker account lifecycle operations; trading permission is an independent Airbase control. |
| DOC-REG-012 | High | 36, 38 | Resolve API/protocol and logical/physical schema authority; define generated field-level compatibility checks. |



## 5. Individual review records — batch 5 (candidates 41–50)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 41 | `docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md` | ID AIRBASE-BE-SVC-001; version 1.1.0-proposed; status proposed canonical service ownership baseline; owner Backend Platform/System Architecture; last reviewed 2026-12-24 | Service/module ownership and extraction policy. | Component specs, domain model, service registry, API/event contracts, IAM, SLOs and runbooks. | Clarify logical service catalogue versus deployed services; ensure each service has unique stable ID and single aggregate authority; property/fault/security tests are planned, not evidence of implementation. | Content inspected; registry parity and architectural tests not run. **PARTIAL** |
| 42 | `docs/backend/WEBSOCKET-AND-STREAMING-SPECIFICATION.md` | ID AIRBASE-BE-WS-001; version 1.1.0-proposed; status proposed contract; broker stream details unverified; owner missing | Operator-facing WebSocket and stream protocol; not a command authorization channel. | API contracts, event contracts, IAM, broker adapter streaming, notification architecture, observability. | Separate UI stream, broker stream and durable event transport. Define sequence/cursor authority, replay retention, slow-consumer behavior and reconnect semantics. Client disconnect must not mutate order/position/risk state. | Acceptance list present; protocol implementation and broker stream details not verified. **PARTIAL** |
| 43 | `docs/broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md` | ID AIRBASE-BROKER-002; version 1.0.0-proposed; status proposed, broker verification/architecture acceptance required; authority/owner/initial adapter/implementation posture stated | Main broker abstraction and Capital.com adapter specification; all wire/capability details remain VERIFY_AGAINST_BROKER_SPEC. | BrokerPort, Capital.com API docs, capability matrix, endpoint map, EMS, reconciliation, IAM, release gates. | Dated documentation review is not current broker evidence. Re-verify endpoint, quotas, session, precision, order/protection semantics against official spec revision and controlled DEMO fixtures. Maintain read-only discovery as distinct from order mutations. | No DEMO evidence established by this document. **PARTIAL / BROKER BLOCKED** |
| 44 | `docs/broker/CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md` | ID AIRBASE-BRK-API-001; version 1.0.0-proposed; status documentation-derived map, fixture verification required; owner missing | Broker wire-schema mapping and normalization boundary. | Official Capital.com spec, broker adapter, canonical API/events, instrument model, test fixtures. | Preserve three-layer distinction (wire, adapter, domain). Pin official API revision and schema fixture digest per endpoint; mark all inferred fields/status semantics unverified. | Acceptance tests listed; golden fixture execution absent. **PARTIAL** |
| 45 | `docs/broker/CAPITAL-COM-AUTHENTICATION-SESSION-SPEC.md` | ID AIRBASE-BRK-AUTH-001; version 1.0.0-proposed; status proposed, broker contract tests required; owner missing | Broker credential/session handling inside adapter workload. | IAM, secret provider, deployment environments, official auth docs, adapter observability. | Session encryption/auth details and header behavior must be pinned to current official spec; define token rotation/revocation and concurrent session limits from verified evidence. Never expose credentials to agents/UI/strategies. | Wire details explicitly unverified; no broker contract tests evidenced. **PARTIAL / SECURITY-CRITICAL** |
| 46 | `docs/broker/CAPITAL-COM-CAPABILITY-MATRIX.md` | ID AIR-BROKER-CAP-001; version 1.1.0-detailed-design; status unverified integration checklist; mandatory VERIFY label; owner missing | Authoritative checklist for broker capability verification. | Official API spec, account region/type, target instrument, adapter, test fixtures, DEMO evidence. | Capability statuses must include source revision/date, account type/region, instrument, environment, fixture/test run and reviewer; avoid generic support claims. | Exit criteria explicit; no capability promoted to verified in current evidence. **PARTIAL / EXECUTION BLOCKER** |
| 47 | `docs/broker/CAPITAL-COM-ERROR-RATE-LIMIT-RECOVERY-SPEC.md` | ID AIRBASE-BRK-OPS-001; version 1.0.0-proposed; status missing; owner missing | Broker error taxonomy, throttling and reconnect/recovery behavior. | Official rate-limit docs, session spec, adapter, EMS unknown-outcome state, reconciliation, runbooks. | Add explicit metadata and source evidence for quotas/retry-after/session limits. Distinguish not-sent, unknown outcome and broker-rejected; never blind retry ambiguous submissions. | Fault-injection cases listed; no executed evidence. **PARTIAL** |
| 48 | `docs/broker/CAPITAL-COM-EXECUTION-AND-POSITION-SYNC-SPEC.md` | ID AIRBASE-BRK-EXEC-001; version 1.0.0-proposed; status/owner missing | Broker order/position synchronization; delineates OMS, EMS, broker facts, reconciliation and accounting. | Order lifecycle, EMS, broker adapter, reconciliation, Portfolio Accounting, risk reservations. | Verify all Capital.com order/deal/position semantics, partial close, protection amend and race behavior. Keep raw broker facts separate from inferred events and position projections; specify exact unknown-outcome recovery. | Test scenarios listed; no DEMO fixture evidence. **PARTIAL / HIGH RISK** |
| 49 | `docs/broker/CAPITAL-COM-INSTRUMENT-AND-MARKET-DATA-SPEC.md` | ID AIRBASE-BRK-MKT-001; version 1.0.0-proposed; status/owner missing | Broker instrument mapping, market-data normalization and feed quality. | Instrument model, data catalog, broker endpoints, event contracts, precision policy, market-data quality controls. | Mapping needs effective-dated revisions, account eligibility and source provenance. Verify bid/ask, tick/step, contract multiplier, timezone, market sessions and subscription limits with fixtures. | Test vectors listed; no feed fixture execution evidence. **PARTIAL** |
| 50 | `docs/broker/CAPITAL-COM-INTEGRATION-PACKAGE.md` | ID AIRBASE-BRK-MASTER-001; version 1.0.0-proposed; status proposed baseline/no trading authorization; owner Domain IV with Risk/Security; review date 2026-12-24 | Integration package index and release/test scope overview. | Broker abstraction, auth, endpoint/schema, instrument/data, execution sync, error recovery, test and LIVE gates. | Ensure package status never implies broker verification or trading authorization; re-check official links and pin source snapshots/digests before implementation. | Content inspected; external-source freshness and all referenced test evidence pending. **PARTIAL** |

### Batch 5 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-013 | Critical | 43–50 | Capital.com claims remain unverified. No adapter execution approval until official spec revision, account scope, instrument fixtures and controlled DEMO evidence are recorded. |
| DOC-REG-014 | Critical | 45, 47, 48 | Auth/session expiry and ambiguous order submission must converge through explicit EMS state and broker reconciliation; no blind retry. |
| DOC-REG-015 | High | 42, 44, 48, 49 | Establish common sequence, provenance, time, precision and raw-fact schemas across stream, REST reports and canonical projections. |
| DOC-REG-016 | High | 43, 46, 50 | Separate adapter readiness, capability verification, trading permission and operator LIVE approval; none implies another. |



## 6. Individual review records — batch 6 (candidates 51–60)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 51 | `docs/broker/CAPITAL-COM-INTEGRATION-TEST-AND-LIVE-GATES.md` | ID AIRBASE-BRK-QUAL-001; version 1.0.0-proposed; status normative release gate/no LIVE activation; owner missing | Broker integration test ladder and LIVE release prerequisites. | Capability matrix, broker contracts, IAM, risk, reconciliation, operations, release gates. | Add explicit accountable signatories and evidence artifact schema; ensure gate decisions cannot disable/delete/deactivate/close broker accounts. LIVE remains operator-authorized only. | Gate/test plan inspected; no evidence of actual tests or approvals. **PARTIAL / RELEASE BLOCKER** |
| 52 | `docs/broker/CAPITAL-COM.md` | Document ID/version/owner missing; status design baseline; broker-specific facts unverified | Concise Capital.com adapter overview and environment/account preservation rules. | Broker master package, BrokerPort, official API, capability matrix, EMS/reconciliation. | Proposed operation list includes close_position but not account lifecycle operations; validate every operation and distinguish close-position (trading action) from account lifecycle. Ensure no fallback between DEMO/LIVE. | Summary inspected; details must be verified against canonical broker docs and adapter interface. **PARTIAL** |
| 53 | `docs/broker/README.md` | ID AIRBASE-BRK-PKG-001; version 1.0.0-proposed; status missing; owner missing | Broker package index and maturity disclaimer. | All broker specs and capability registry. | Add status/owner/last-reviewed metadata; validate index parity and explicitly state all specs proposed and broker facts unverified. | Links/content inspected; link checks pending. **PARTIAL** |
| 54 | `docs/data/DATA-ARCHITECTURE.md` | Document ID/version/status/owner missing | Storage responsibility overview; explicitly derivative of SCHEMA-SPECIFICATION. | Canonical schema, broker facts, event/outbox, audit, analytics, object store, cache. | Add metadata and stable store/authority IDs; maintain derivative status and do not redefine entities or migration semantics. Clarify financial facts and cache/rebuild authority. | Content inspected; schema crosswalk pending. **PARTIAL** |
| 55 | `docs/data/SCHEMA-SPECIFICATION.md` | ID AIR-DATA-SCHEMA-001; version 2.0.0-proposed; status proposed canonical logical schema/migration authority; physical migrations absent; owner Data Platform/Domain Architecture; last reviewed 2026-12-24 | Canonical logical schema and migration policy. | Domain model, backend DB guide, OMS/EMS, risk reservation, broker fact, portfolio ledger, event/outbox, IAM/RLS. | Physical migration implementation absent. Build entity/field/FK/index/constraint/RLS crosswalk; resolve accounting ledger and immutable correction/replay model; exact NUMERIC/decimal policy. | Canonical logical authority stated; no deployable migrations or migration tests. **PARTIAL / CRITICAL DATA GAP** |
| 56 | `docs/engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md` | ID AIR-NT-COMPAT-001; current header 0.4.0-rc11-source-verified; status proposed normative compatibility target, conformance not established; owner Engine Architecture/System Architecture; pinned v2.0.0rc11 commit stated | Airbase compatibility requirements and proposed differential conformance tests. | AIR-NT-RE-002, engine architecture, risk, OMS/EMS, data/precision, lifecycle and test strategy. | Reconcile compatibility matrix and test IDs against current AIR-NT-RE-002 v0.5.0-source-rc11; ensure no test is marked passed without Airbase execution and owner approval. | Header and revision history both record 0.4.0; upstream CI evidence is recorded separately; no Airbase conformance tests executed. **PARTIAL** |
| 57 | `docs/engine/CLOCK-EVENT-REPLAY.md` | ID AIR-ENG-REPLAY-001; version 1.1.0-detailed-design; status proposed normative semantics; owner missing | Time ordering, deterministic replay, clock domains and correction semantics. | Event contracts, persistence/event store, engine architecture, cache, broker reconciliation and audit. | Separate event replay, cache rebuild and live broker recovery explicitly; ensure replay has no broker side effects and correction events preserve immutable source lineage. | Acceptance scenarios listed; deterministic replay tests not evidenced. **PARTIAL** |
| 58 | `docs/engine/ENGINE-ARCHITECTURE.md` | ID AIR-ENG-CORE-001; version 1.1.0-detailed-design; status proposed target, benchmark/implementation spike required; owner missing | Engine runtime target architecture; Rust preferred core/Python quant/control edge is proposed. | Technology ADR, NautilusTrader compatibility, clock/replay, strategy SDK, risk, OMS/EMS, deployment. | Technology proposal conflicts with TECHNOLOGY matrix's Go-or-Rust candidate and SAD generic modular core; resolve only via approved ADR and benchmark. No latency/throughput claim without reproducible evidence. | Content inspected; implementation and benchmark evidence absent. **PARTIAL / DECISION OPEN** |
| 59 | `docs/engine/STRATEGY-SDK-PARITY.md` | ID AIR-ENG-SDK-001; version 1.1.0-detailed-design; status proposed SDK contract; owner missing | Research/backtest/DEMO/LIVE strategy contract and parity constraints. | Strategy SDK spec, strategy lifecycle, intent contracts, Risk Authority, sandbox, engine adapter. | Ensure API parity does not import NautilusTrader direct order-submission authority into strategy worker. Define deterministic data/time semantics and test no credential/network access. | Acceptance list present; no parity/sandbox tests executed. **PARTIAL** |
| 60 | `docs/engineering/DOCUMENTATION-GOVERNANCE.md` | ID AIRBASE-GOV-DOC-001; version 1.0.0-proposed; status proposed standard/adoption evidence pending; owner Engineering Governance/System Architecture; last reviewed 2026-12-24 | Governance standard for canonical authority, metadata, references, change impact and cross-artifact consistency. | AIR-DOC-AUDIT-001/002, contract registry, claims/provenance, traceability, CI validators. | Governance rules are proposed but checker only enforces curated subsets. Expand validation to inventory/registry-driven coverage and report metadata/link/anchor/ID/schema/state/diagram checks separately. | Content inspected; enforcement incomplete. **PARTIAL / GOVERNANCE GAP** |

### Batch 6 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-017 | Critical | 55, 57, 58 | Reconcile canonical logical schema, immutable financial postings, replay/correction and live recovery semantics before architecture sign-off. |
| DOC-REG-018 | High | 56, 58, 59 | Resolve NautilusTrader compatibility metadata and direct strategy order API parity; adapter must preserve intent-only strategy boundary. |
| DOC-REG-019 | High | 54, 55, 60 | Documentation governance and schema authority are not yet fully machine-enforced; close with registry-driven checks and migration crosswalk. |



## 7. Individual review records — batch 7 (candidates 61–70)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 61 | `docs/engineering/PRODUCTION-SOFTWARE-ENGINEERING-STANDARDS.md` | ID AIRBASE-ENG-STD-001; version 1.0.0-proposed; status proposed standard, adoption/implementation evidence pending; owner Platform Architecture/Engineering Governance | Cross-cutting engineering, security, testing, delivery and third-party component standard. | Documentation governance, ADRs, CI, supply-chain release, quality strategy, all service specs. | Map each normative “MUST” to stable control ID, owner, CI or review evidence and exception process; ensure reference-engine/license assessment is mandatory. | Content inspected; adoption and enforcement not established. **PARTIAL / GOVERNANCE GATE** |
| 62 | `docs/frontend/COMMAND-CENTER-AND-WORKSPACE-SPEC.md` | ID AIRBASE-UX-002; version 1.0.0-proposed; status proposed; owner Domain I with VI/VII; authority listed | Detailed operator workstation and command UX specification. | SRS, UI architecture, design system, API/event contracts, Risk Authority, OMS/EMS, AI governance, release gates. | Validate every command against server-side authorization and command lifecycle; ensure stale/unknown state never implies success. Preserve environment/account identity and clear distinction between Airbase permission and broker account lifecycle. | Content inspected; UI implementation/usability evidence absent. **PARTIAL** |
| 63 | `docs/frontend/COMPONENT-LIBRARY-SPECIFICATION.md` | ID AIRBASE-UX-COMP-001; version 1.0.0-proposed; status/owner missing | Component tiers and reusable UI component contracts. | Design system, design tokens, screen specs, accessibility and UI architecture. | Add status/owner metadata; define API/variant/accessibility contract and semantic-state mapping; avoid component names that obscure domain authority (e.g., TradingPermission versus AccountIdentity). | Content inspected; no component package/visual/accessibility evidence. **PARTIAL** |
| 64 | `docs/frontend/DESIGN-SYSTEM.md` | ID AIR-UX-DS-001; version 1.1.0-detailed-design; status proposed, validate tokens in implementation; owner missing | Semantic design-system and operator safety visual language. | Token spec, component library, workspace, interaction/accessibility, environment/risk status semantics. | Ensure safety states cannot be hidden through theme overrides; version token semantics and verify contrast/accessibility. Keep broker account state distinct from Airbase trading permission. | Content inspected; token implementation and visual test evidence absent. **PARTIAL** |
| 65 | `docs/frontend/DESIGN-TOKENS-COLOR-TYPOGRAPHY-ICONOGRAPHY.md` | ID AIRBASE-UX-VIS-001; version 1.0.0-proposed; status/owner missing | Token layering and visual asset provenance. | Design system, component library, build pipeline, accessibility and asset licenses. | Add metadata; validate token schema, alias cycles, contrast, theme parity, font/icon licenses and provenance through CI. Critical status must not rely on color alone. | CI validation described, not evidenced. **PARTIAL** |
| 66 | `docs/frontend/FRONTEND-IMPLEMENTATION-AND-ACCEPTANCE.md` | ID AIRBASE-UX-PLAN-001; version 1.0.0-proposed; status/owner missing | Frontend delivery sequence and evidence acceptance plan. | SRS, epics, API/event contracts, UI specs, quality/security/accessibility gates. | Require acceptance to include exact requirement IDs, tested commit, automation/manual evidence and risk-critical journey results; prevent command UI rollout before server enforcement. | Specified sequence only; no implementation evidence. **PARTIAL** |
| 67 | `docs/frontend/FRONTEND-UX-ENGINEERING-PACKAGE.md` | ID AIRBASE-UX-PKG-001; version 1.0.0-proposed; status proposed implementation baseline; owner missing | Consolidated frontend package authority/overview; explicitly non-financial authority. | UI architecture, design system, workspace, IA, screens, components, tokens, interactions, state/backend contracts. | Validate that it remains an index/derivative and does not redefine detailed UX contracts; ensure read models are source-labeled and all command actions use server-side controls. | Content inspected; implementation/usability/accessibility evidence absent. **PARTIAL** |
| 68 | `docs/frontend/INFORMATION-ARCHITECTURE-AND-USER-JOURNEYS.md` | ID AIRBASE-UX-IA-001; version 1.0.0-proposed; status/owner missing | Navigation hierarchy and operator journeys, including safety-critical interpretation. | Workspace, screen specs, API contracts, IAM, command state machine, notification and risk specs. | Add metadata and map journeys to requirement IDs and acceptance tests; include environment mismatch, stale data, unknown command outcome, emergency suspension and account preservation. | Task test plan listed; no usability/task evidence. **PARTIAL** |
| 69 | `docs/frontend/INTERACTION-RESPONSIVE-ACCESSIBILITY-SPEC.md` | ID AIRBASE-UX-INT-001; version 1.0.0-proposed; status/owner missing | UI asynchronous command state machine, responsive and accessibility rules. | API idempotency, OMS/EMS lifecycle, error envelope, design tokens, WCAG testing. | Reconcile IDLE/VALIDATING/SUBMITTING/PENDING/UNKNOWN with canonical server command states; client timeout must remain UNKNOWN and retry preserve same idempotency key/payload digest. | Automated/manual tests described; no executed evidence. **PARTIAL / HIGH RISK UX** |
| 70 | `docs/frontend/INTERACTIVE-TOOL-GUIDANCE-AND-CONTEXTUAL-HELP-SPEC.md` | ID AIRBASE-HELP-001; version 1.0.0-proposed; status engineering spec/implementation pending; domains listed; owner missing | Contextual help and operational guidance; explicitly not authorization, risk or execution control. | IAM, UI specs, command safety, observability, release gates, account preservation. | Strong account lifecycle invariant is explicit. Ensure help content is versioned against actual UI/control contracts and does not imply account closure is an Airbase emergency action. | Content inspected; help registry/runtime validation absent. **PARTIAL** |

### Batch 7 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-020 | High | 62–69 | Command Center initially mixed command-progress labels with canonical OMS order states and EMS attempt diagnostics. Separate these projections, bind every label/action to the canonical OMS/EMS table and verify idempotency/unknown-outcome behavior. A clarification is now present; full route/action coverage and consumer-contract tests remain pending. |
| DOC-REG-021 | High | 63–65, 68–70 | Establish a single semantic token and accessibility authority for critical environment, account, permission and risk states. |
| DOC-REG-022 | Critical | 62, 68–70 | UI and help content must preserve operator LIVE activation authority and broker-account lifecycle independence; test as safety-critical journey. |



## 8. Individual review records — batch 8 (candidates 71–80)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 71 | `docs/frontend/SCREEN-SPECIFICATIONS.md` | ID AIRBASE-UX-SCR-001; version 1.0.0-proposed; status/owner missing | Screen-level requirements and shared screen state contract. | Workspace, UI architecture, IAM, API contracts, OMS/EMS lifecycle, event streams. | Add metadata and map every screen route to domain owner, scopes, queries, actions, freshness, evidence and telemetry. Orders screen explicitly references canonical OMS/EMS state; ensure unresolved attempt has no retry action. | Content inspected; route registry parity and E2E evidence pending. **PARTIAL** |
| 72 | `docs/frontend/STATE-MANAGEMENT-AND-UI-BACKEND-CONTRACTS.md` | ID AIRBASE-UX-STATE-001; version 1.0.0-proposed; status/owner missing | Frontend state ownership and backend integration contract. | IAM, Account Boundary, Risk Authority, OMS/EMS, broker reconciliation, portfolio, API/events. | Align state source/freshness and client projection with canonical contracts; 202 ACCEPTED is not broker acknowledgement, acknowledgement is not fill, timeout is UNKNOWN and cannot resend. | Content inspected; generated client/schema and state contract tests absent. **PARTIAL / HIGH RISK** |
| 73 | `docs/frontend/UI-ARCHITECTURE.md` | Document ID/version/status/owner missing; describes concise screen inventory | Frontend screen inventory and high-level navigation; derivative of detailed workspace spec. | Command center, screen specs, design system, IA, API/event contracts. | Add metadata and stable screen IDs; keep as inventory only and prevent duplicate detailed behavior/permissions definitions. | Content inspected; link/route parity pending. **PARTIAL** |
| 74 | `docs/governance/AIR-DOC-AUDIT-001-COMPLETE-DOCUMENTATION-AUDIT.md` | Snapshot blob at inventory commit showed ID AIR-DOC-AUDIT-001, version 0.4.0-proposed and incomplete audit status; owner Engineering Governance/System Architecture | Repository-wide inventory and discrepancy register; audit authority for coverage and findings, not architecture decision authority. | AIR-DOC-AUDIT-002, repository Git tree, governance standard, contract registry, source research, CI. | This record is pinned to inventory snapshot commit 842da…; subsequent commits update the audit. Reconcile latest header/revision/head SHA before sign-off. Audit itself must not declare complete while per-file records and semantic validation are open. | Snapshot content inspected; latest revision reconciliation required. **PARTIAL / SELF-AUDIT** |
| 75 | `docs/governance/CLAIMS-AND-PROVENANCE.md` | ID AIR-GOV-CLAIMS-001; version 1.2.0-proposed; status proposed governance control; owner missing | Technical/product claims provenance and third-party attribution policy. | NautilusTrader source research, product charter, README, legal review, benchmark and performance evidence. | Attribute third-party architecture descriptions and avoid copying unsupported certification/performance claims; link every public technical claim to Airbase source/test/measurement evidence. Legal/product identity approval remains separate. | Content inspected; claim-by-claim external provenance review and legal approval pending. **PARTIAL** |
| 76 | `docs/governance/CONTRACT-REGISTRY.md` | ID AIRBASE-GOV-REG-001; version 1.1.0-proposed; status proposed, machine-readable artifacts/automated gates pending; owner Engineering Governance with domain owners; last reviewed 2026-12-24 | Canonical contract family registry; index, not payload definition. | API/EVENT contracts, schema, OMS/EMS state machines, interface registry, ADRs, CI. | Populate each entry with canonical path, stable contract ID/version, owner, lifecycle, compatibility rule, consumers and validation artifact; machine-readable registry is not yet implemented. | Registry content inspected; automated registry parity/compatibility pending. **PARTIAL / GOVERNANCE BLOCKER** |
| 77 | `docs/governance/DOCUMENTATION-CONSISTENCY-REVIEW-2026-12-24.md` | ID AIRBASE-GOV-AUDIT-001; version 1.0.0-proposed; status remediation in progress; owner Engineering Governance/System Architecture; baseline main SHA 1100c834… | Historical cross-domain consistency review and remediation record. | Repository baseline, requirements, architecture, broker, AI, quality, operations and CI. | Findings and inventory are tied to older main SHA and counts (143 tracked files); preserve as historical snapshot and link superseding current audit. Avoid treating old inventory as current. | Content inspected; no current-head revalidation of every historical claim. **PARTIAL / HISTORICAL** |
| 78 | `docs/governance/GLOSSARY.md` | ID AIRBASE-GOV-TERM-001; version 1.0.0-proposed; status proposed terminology baseline; owner Engineering Governance/Domain Architecture; last reviewed 2026-12-24; authority claims canonical terminology | Canonical terminology and lifecycle vocabulary. | All domain specs, UI, API/events, state machines, broker wire terms. | Add term IDs and cross-links to canonical state enums; resolve synonyms and ambiguous uses of account, permission, status, fill, position, reconciliation and ITME. Ensure broker terms remain distinct from Airbase concepts. | Glossary content inspected; repository-wide term consistency scan pending. **PARTIAL** |
| 79 | `docs/governance/INTERFACE-BOUNDARY-REGISTRY.md` | ID AIRBASE-GOV-IFACE-001; version 1.0.0-proposed; status proposed canonical classification, implementation route inventory/IAM enforcement pending; owner API Platform/System Architecture/Security; last reviewed 2026-12-24 | Trust-boundary and interface surface classification registry. | API/internal protocol, broker port, agent tools, WebSocket, IAM, service catalogue. | Every operation needs stable ID, caller/provider identity, resource scope, authority, data class, auth, rate limit and schema. Verify actual route inventory and ensure no broker account lifecycle endpoint exists. | Classification inspected; route/IAM parity and negative tests pending. **PARTIAL / SECURITY-CRITICAL** |
| 80 | `docs/governance/SEVEN-DOMAIN-TRACEABILITY.md` | ID AIRBASE-GOV-TRACE-001; version 1.0.0-proposed; status proposed, update as implementation evidence lands; owner missing | Domain-level requirement-to-contract/test/operations traceability matrix. | SRS, components, APIs/events, schema, implementation packages, tests, metrics/runbooks, release gates. | Traceability rules are strong, but all 142 docs and requirements need atomic links with exact test run/commit/artifact. Explicitly distinguish specified from executed evidence; do not equate test names with pass results. | Content inspected; full requirement atomization and evidence links incomplete. **PARTIAL / TRACEABILITY BLOCKER** |

### Batch 8 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-023 | High | 71–73 | Establish canonical screen/route/action IDs and align all UI projections with server-owned state machines. |
| DOC-REG-024 | High | 74, 77 | Maintain audit version and inventory snapshots accurately; historical reviews must not be represented as current. |
| DOC-REG-025 | Critical | 76, 79, 80 | Contract, interface and requirement traceability registries must become machine-readable/validated before claiming repository-wide governance. |
| DOC-REG-026 | High | 75, 78 | Public claims and domain terminology require provenance and canonical vocabulary enforcement. |



## 9. Individual review records — batch 9 (candidates 81–90)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 81 | `docs/governance/TRACEABILITY.md` | Document ID/version/status/owner missing | Compact requirements traceability matrix; derivative cross-domain map. | SRS, seven-domain traceability, API/event/schema, UI, verification strategy. | Add metadata and define whether this matrix is a concise view of SEVEN-DOMAIN-TRACEABILITY or a distinct mapping. Populate exact test/evidence IDs only when executed; currently SYS-FAIL tests explicitly not implemented/not verified. | Content inspected; traceability completeness not verified. **PARTIAL** |
| 82 | `docs/interfaces/API-CONTRACTS.md` | ID AIR-API-001; version 1.2.0-proposed; status proposed, transport mapping/OpenAPI generation pending; owner API Platform; last reviewed 2026-12-24 | Canonical public/client API contract. | Interface-boundary registry, IAM, event contracts, domain specs, generated OpenAPI and compatibility checker. | Strong prohibited route boundary. Need complete operation-level request/response schemas, auth scopes, error/idempotency semantics and OpenAPI artifact; verify no broker lifecycle or LIVE activation route. | Contract source inspected; OpenAPI generation and route-level tests absent. **PARTIAL / API BLOCKER** |
| 83 | `docs/interfaces/EVENT-CONTRACTS.md` | ID AIR-IF-EVENT-001; version 2.0.0-proposed; status proposed canonical taxonomy, payload schemas/compatibility automation pending; owner Event Platform/Domain Architecture; authority explicit; last reviewed 2026-12-24 | Canonical internal domain-event names, envelope, producers/consumers and version policy. | AI messaging/audit, broker adapter, Black Box, notifications, outbox/inbox, schema registry. | Event catalogue currently exceeds validator's shallow checks; define field-level JSON Schema/Protobuf, required/optional semantics, producer/consumer, ordering, idempotency, retention and state transition mapping. Raw broker events remain adapter-private. | Taxonomy inspected; payload schemas and runtime publication tests absent. **PARTIAL / EVENT BLOCKER** |
| 84 | `docs/markets/ADVANCED-CHARTING-ANALYTICS-SPEC.md` | ID AIRBASE-MKT-CHART-001; version 1.0.0-proposed; status proposed engineering baseline; owner missing | Charting and analytics workstation specification; views are not financial truth. | Market data, instrument model, portfolio accounting, execution/position events, replay, UI workspace. | Add owner and screen/feature requirement mapping; all displayed trade/position/P&L must carry source and freshness; prevent analytics projections being mistaken for broker/ledger authority. | REQ-CHT-001–012 referenced; no visual/performance/data lineage tests. **PARTIAL** |
| 85 | `docs/markets/DATA-CATALOG.md` | ID AIR-MKT-CATALOG-001; version 1.1.0-detailed-design; status proposed data contract; owner missing | Dataset catalog and ingestion provenance manifest. | Broker market data, instrument mapping, schema, replay, simulation, backtest, license/retention. | Require dataset digest, schema, unit/timezone/calendar, correction/gap report and provider license evidence; define canonical catalog schema and data quality state. | Acceptance cases listed; no dataset artifact/reload evidence. **PARTIAL** |
| 86 | `docs/markets/INSTRUMENT-MODEL.md` | ID AIR-MKT-INSTRUMENT-001; version 1.1.0-detailed-design; status extensible model, production scope broker-verified CFD instruments; owner missing | Canonical instrument identity, economic contract and capability model. | Capital.com instrument mapping, market data, financial precision, risk, order factory and schema. | Add metadata and formal field schema; effective-dated mapping, quantity units, multiplier, precision, tick/step and account eligibility must be verified per broker instrument. Unknown economics remain unsupported. | Test vectors listed; no broker instrument fixture evidence. **PARTIAL / FINANCIAL PRECISION** |
| 87 | `docs/operations/AUDIO-ALERT-CATALOG-AND-SOUND-MAPPING.md` | ID AIRBASE-OPS-NOTIFY-004; version 1.0.0-proposed; status/owner missing | Semantic sound ID catalog and accessibility mapping. | Notification architecture, event taxonomy, priority/delivery policy, asset licensing and accessibility. | Add owner/status; ensure audio never implies execution/protection/profitability beyond source facts. Validate sound asset license, hash, duration, loudness and accessible text. | Asset validation rules listed; catalog/asset tests absent. **PARTIAL** |
| 88 | `docs/operations/INTELLIGENT-NOTIFICATION-AUDIO-SPEC.md` | ID AIRBASE-OPS-NOTIFY-001; version 1.1.0-proposed; status proposed engineering baseline; owner missing | Notification/audio behavior overview and component reference. | Canonical notification event taxonomy, priority/delivery, API/preferences, audio catalog, reference component review. | Avoid duplicate taxonomy/priority definitions with NOTIFY-002/003/005; keep notifications advisory and non-blocking to risk/execution/accounting. Reference research has no executed upstream tests/SBOM/vulnerability scan. | Content inspected; implementation and operational delivery evidence absent. **PARTIAL** |
| 89 | `docs/operations/NOTIFICATION-API-AND-PREFERENCE-CONTRACTS.md` | ID AIRBASE-OPS-NOTIFY-006; version 1.0.0-proposed; status/owner missing | Notification HTTP/event/preferences contract. | API/EVENT contracts, IAM, notification architecture, inbox and channel delivery. | Generate OpenAPI and event schemas from canonical registry; reconcile route prefixes, decimal serialization, timestamp/ID formats and version rules with API/EVENT contracts. | Contract requirements present; no generated schema or compatibility tests. **PARTIAL / CONTRACT OVERLAP** |
| 90 | `docs/operations/NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md` | ID AIRBASE-OPS-NOTIFY-002; version 1.0.0-proposed; status/owner missing | Notification event ingestion, classification, durable inbox and channel fanout. | EVENT-CONTRACTS, IAM, outbox/inbox, notification APIs, delivery/escalation, audio. | Clarify canonical event taxonomy ownership versus EVENT-CONTRACTS; define transaction/idempotency and delivery states; notifications must not become synchronous dependency of Risk/OMS/EMS/accounting. | REQ-NOT-001–026 referenced; no durable inbox or delivery test evidence. **PARTIAL** |

### Batch 9 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-027 | Critical | 82, 83, 89, 90 | Canonical API/event contracts need field-level schemas and generated validation; notification-specific routes/events must be subordinate and traceable. |
| DOC-REG-028 | High | 84–86 | Instrument, dataset and analytics provenance must share stable schema/time/precision and source-authority semantics. |
| DOC-REG-029 | Medium | 87–90 | Consolidate notification taxonomy, priority, preferences and channel delivery ownership; keep all notification effects advisory. |



## 10. Individual review records — batch 10 (candidates 91–100)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 91 | `docs/operations/NOTIFICATION-PRIORITY-ESCALATION-AND-DELIVERY.md` | ID AIRBASE-OPS-NOTIFY-003; version 1.0.0-proposed; status/owner missing | Deterministic priority/severity policy, escalation and channel delivery. | Notification event taxonomy, API/preferences, audio, visual inbox, IAM and incident operations. | Define one owner for severity and priority; ensure P0/P1 delivery cannot be disabled by ordinary preference, bounded queues and no loss for critical events; provider acceptance is not human receipt. | Burst/acknowledgement tests described; no delivery evidence. **PARTIAL** |
| 92 | `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md` | Status proposed procedures; commands/thresholds/owners must bind to deployed release; ID/version/owner missing | Operations, monitoring, incident and recovery runbooks. | Observability/recovery spec, broker adapter, risk, OMS/EMS, audit, backup/DR and release gates. | Add stable runbook IDs, service owners, tested commands, environment guards and approval roles. Preserve local position/order visibility during broker outage; include emergency exposure block without broker account lifecycle actions. | Fault drills required but no executed drills claimed. **PARTIAL / OPERATIONAL BLOCKER** |
| 93 | `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md` | ID/version/owner missing; status mandatory release-control specification; explicitly does not authorize LIVE | Release state machine and real-capital authorization control. | Broker testing/deployment spec, IAM, risk approval, security, operations, artifact/config/schema digests. | Add metadata and immutable evidence schema; distinguish PRODUCTION_APPROVED from OPERATOR_ACTIVATED. Ensure operator retains final LIVE activation authority and account remains intact when permission denied/suspended/expired. | Workflow specified; no production approval/activation evidence. **PARTIAL / CRITICAL GATE** |
| 94 | `docs/operations/VISUAL-NOTIFICATION-AND-ACCESSIBILITY-SPEC.md` | ID AIRBASE-OPS-NOTIFY-005; version 1.0.0-proposed; status/owner missing | Visual notification, durable inbox and accessibility semantics. | Notification event/priority, API, UI state, IAM, source authority/freshness. | Add owner/status; ensure toast does not replace inbox and unconfirmed financial transition is not presented as fact. Deep links must reauthorize after revocation. | Accessibility/security requirements present; no implementation or test artifacts. **PARTIAL** |
| 95 | `docs/product/PRODUCT-CHARTER.md` | ID AIR-PROD-CHARTER-001; version 1.1.0-detailed-design; status proposed product charter, corporate facts need approval; owner missing | Product mission, scope, vision and success measures. | Master mandate, SRS, roadmap, claims/provenance, public README and architecture. | Distinguish aspiration from implemented capability; approve corporate/public claims and measurable success methodology. Ensure charter describes broker-connected automated CFD platform without implying implementation/live status. | Content inspected; product-owner/legal approval and measurements absent. **PARTIAL** |
| 96 | `docs/quality/BROKER-TESTING-DEPLOYMENT-SPEC.md` | ID AIRBASE-QA-BROKER-002; version 1.0.0-proposed; status proposed, broker contracts/targets require verification; owners Domain IV/V/VI; authority listed | Executable broker verification ladder and DEMO/LIVE release evidence. | Broker adapter/capability, IAM, risk, deployment, reconciliation, release gates and runbooks. | Strong explicit account-preservation emergency drill. Convert every gate to artifact-backed evidence and require exact instrument/account/region/spec revision; no paper/DEMO result is LIVE proof. | Document states no executable simulator/adapter/paper harness exists in current baseline. **PARTIAL / RELEASE BLOCKER** |
| 97 | `docs/quality/DETERMINISTIC-SIMULATION.md` | ID AIR-QA-DST-001; version 1.1.0-detailed-design; status proposed quality capability; owner missing | Deterministic scheduler/fault simulation and concurrency verification. | Clock/replay, state machines, broker adapters, risk reservations, execution, data and test harness. | Define executable simulator interfaces, seed/scheduler manifest, fault models and invariant oracles; require soak tests for total queue/pending work and no duplicate exposure. | Acceptance criteria specified; no simulator or run evidence. **PARTIAL** |
| 98 | `docs/quality/PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md` | ID AIRBASE-PERF-001; version 1.0.0-proposed; status provisional budgets, benchmark/approval pending; owner Platform Architecture/Performance Engineering/SRE | Performance, latency, throughput, reliability and recovery measurement specification. | Engine architecture, workload definitions, SLO registry, observability, reference research and ADRs. | Numeric values are hypotheses, not guarantees. Pin workloads, hardware, data, exact commit, raw histograms, tail percentiles and benchmark repeatability; require approval before accepting SLOs. | No benchmark result is established by this document. **PARTIAL** |
| 99 | `docs/quality/VALIDATION-STRATEGY.md` | ID AIR-QA-001; version 1.2.0-proposed; status proposed quality baseline; owner missing | Verification/validation layers, release evidence and safety gates. | All requirements/contracts, CI workflows, broker testing, simulation, security, performance, operations. | Separate test specification, test source, executed run and approved release evidence; tie critical acceptance to exact SHA/environment/artifact and owner. | No paper/DEMO success or CI success authorizes LIVE; no full test harness evidenced. **PARTIAL / QUALITY GATE** |
| 100 | `docs/quant/BACKTESTING-ARCHITECTURE.md` | ID AIRBASE-QUANT-BT-001; version 1.0.0-proposed; status proposed engineering baseline/implementation and independent acceptance pending; owner Trading & Quantitative Engineering | Backtesting experiment, dataset, replay and execution/cost/fill model authority. | Strategy SDK, market data catalog, replay clock, risk, OMS/EMS, portfolio accounting and performance attribution. | Strong authority separation. Define model calibration/provenance and prevent simulated fills from becoming broker facts or ledger postings; require reproducible data/config/seed manifests. | Content states status remains Specified until code/evidence exists. **PARTIAL** |

### Batch 10 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-030 | Critical | 92, 93, 96, 99 | Release and incident procedures need executable, owner-bound evidence and account-preserving emergency tests. |
| DOC-REG-031 | High | 91, 94 | Notification channel priority, acknowledgement, source authority and UI presentation need one consistent state model. |
| DOC-REG-032 | High | 97–100 | Simulation, benchmark and backtest results must remain reproducible, evidence-bound and explicitly distinct from broker execution facts. |



## 11. Individual review records — batch 11 (candidates 101–110)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 101 | `docs/quant/CAPITAL-ALLOCATION-SPECIFICATION.md` | ID AIRBASE-QUANT-ALLOC-001; version 1.0.0-proposed; status proposed/implementation and acceptance pending; owner Trading & Quantitative Engineering | Hierarchical capital/risk budget allocation and capacity transfers; not final exposure authorization. | Risk Engine, account budgets, mission/strategy, OMS, reservation ledger, Portfolio Accounting. | Explicit authority text says Risk Authority owns authorization/reservation; reconcile transfer/reservation semantics with Risk Engine so Capital Allocation cannot independently grant exposure or double-count reservations. | Contract source inspected; concurrency/reservation tests not present as executed evidence. **PARTIAL / AUTHORITY OVERLAP** |
| 102 | `docs/quant/EXECUTION-ANALYTICS-SPECIFICATION.md` | ID AIRBASE-QUANT-EXAN-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | Execution quality, slippage and latency analytics; modeled estimates distinct from confirmed facts. | OMS/EMS, broker facts, quotes, market data, Portfolio Accounting, analytics. | Define observation source and clock/sequence; ensure estimates cannot overwrite broker facts or financial postings. Include sample bias, benchmark and missing-data handling. | Specification only; no analytics pipeline or metric validation evidence. **PARTIAL** |
| 103 | `docs/quant/EXECUTION-MANAGEMENT-SPECIFICATION.md` | ID AIRBASE-QUANT-EMS-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | EMS owns dispatch attempts, routing, pacing, broker mutation boundary and execution reports. | OMS, Risk Authority, BrokerPort, reconciliation, capability registry, event contracts. | Verify pre-dispatch reservation consumption and authorization envelope; define idempotency/unknown outcome/retry state; ensure EMS cannot alter OMS intent or risk policy. | Contract only; no executable adapter/dispatch tests. **PARTIAL / HIGH RISK** |
| 104 | `docs/quant/INTELLIGENT-TRADE-MANAGEMENT-SPECIFICATION.md` | ID AIRBASE-QUANT-ITM-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | ITM assessment and management proposals for hold/protect/tighten/reduce/close/reallocation; advisory only. | Position Management, Risk Authority, OMS/EMS, portfolio, evidence and AI governance. | Overlaps with trading/RISK-ITME and position-management ITME specs. Define ITM as assessment/proposal owner only; position projection belongs to Position Management, authorization to Risk Authority, dispatch to OMS/EMS. | Source inspected; quantitative calibration/owner decisions pending. **PARTIAL / AUTHORITY OVERLAP** |
| 105 | `docs/quant/ORDER-MANAGEMENT-SPECIFICATION.md` | ID AIRBASE-QUANT-OMS-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | OMS order aggregate, idempotency, command validation and canonical order lifecycle. | ORDER-LIFECYCLE-STATE-MACHINES, EMS, Risk Authority, broker reconciliation, event/API/schema. | State-machine document must be sole transition authority; reconcile any duplicate lifecycle definitions. Specify authorization reference and atomic outbox boundary; no broker-side state inferred from local command alone. | Contract only; state-machine tests not executed. **PARTIAL / CRITICAL CONTRACT** |
| 106 | `docs/quant/PERFORMANCE-ATTRIBUTION-MODELS.md` | ID AIRBASE-QUANT-ATTR-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | Performance and risk attribution from accounting ledger and broker-confirmed execution. | Portfolio Accounting, broker facts, market valuation, execution analytics, benchmark/dataset lineage. | Attribution must consume immutable ledger snapshots and reconciled facts; distinguish fees, financing, spread, slippage, valuation and model estimates. No analytics projection becomes ledger authority. | No attribution engine or validated calculation evidence. **PARTIAL** |
| 107 | `docs/quant/POSITION-MANAGEMENT-SPECIFICATION.md` | ID AIRBASE-QUANT-POS-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | Canonical position projection and protection state from confirmed execution facts, separate from order lifecycle. | Broker reconciliation, OMS/EMS, Portfolio Accounting, risk exposure, ITM. | Position state must derive from broker-confirmed/reconciled execution evidence; clarify ownership of adjustments/manual external changes and protection reconciliation. ITM may propose but cannot mutate position authority. | Contract only; reconciliation/projection tests absent. **PARTIAL / CRITICAL AUTHORITY** |
| 108 | `docs/quant/README.md` | ID AIRBASE-QUANT-MASTER-001; version 1.0.0-proposed; status proposed package/acceptance pending; owner missing | Quant engineering package overview, index and authority summary. | All quant specs, SRS REQ-QUANT-001–019, traceability, Epic E22. | Verify package index parity and avoid duplication; maintain single authority split between Risk, Capital Allocation, OMS, EMS, Position Management, ITM and accounting. | Content inspected; index/traceability parity pending. **PARTIAL** |
| 109 | `docs/quant/RISK-ENGINE-SPECIFICATION.md` | ID AIRBASE-QUANT-RISK-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | Sole deterministic exposure-increasing decision and reservation authority. | Capital Allocation, OMS/EMS, portfolio exposure, IAM, policy version, broker account state. | Reconcile policy, reservation, override and allocation interfaces; enforce atomic reservation and account-wide concurrency; AI/strategy cannot override. Owner/approval separation and hard-stop semantics require tests. | Contract only; no runtime/atomicity tests. **PARTIAL / CRITICAL AUTHORITY** |
| 110 | `docs/quant/SIGNAL-PROCESSING-ARCHITECTURE.md` | ID AIRBASE-QUANT-SIGNAL-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | Raw market observation to normalized feature/regime/signal pipeline with lineage and no-lookahead. | Market data, instrument model, data catalog, event/time model, Strategy SDK, backtest/simulation. | Define feature versioning, event-time cutoff, lookahead prevention, late/corrected data semantics and reproducible manifests; signals are not trade authorization. | Contract only; deterministic data/feature tests absent. **PARTIAL** |

### Batch 11 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-033 | Critical | 101, 103, 109 | Capital Allocation, Risk Authority and EMS must have non-overlapping authority; risk reservation/consumption is a single atomic control. |
| DOC-REG-034 | Critical | 104, 107, 109 | ITM/Position Management/Risk responsibilities require canonical split; ITM remains proposal-only. |
| DOC-REG-035 | Critical | 105, 107, 106 | Order lifecycle, position projection and accounting postings must remain separate aggregates with traceable broker facts. |
| DOC-REG-036 | High | 102, 106, 110 | Analytics/attribution/signal data must preserve source, event-time, model and ledger provenance. |



## 12. Individual review records — batch 12 (candidates 111–120)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 111 | `docs/research/FRONTEND-TRADING-WORKSTATION-REFERENCE-REVIEW.md` | ID AIRBASE-RESEARCH-UX-001; version 1.0.0-proposed; status reference map/source pins and focused tests open; no UI adoption approved; owner missing | Comparative operator-workstation and UI pattern review. | UI architecture, design system, frontend specs, reference projects, account/risk/reconciliation semantics. | Keep pattern-only status; pin source/test paths for any referenced component, review licenses/accessibility and compare against Airbase's own state and safety model. | Content inspected; source pins/focused tests remain open. **PARTIAL / NO ADOPTION** |
| 112 | `docs/research/NAUTILUSTRADER-ARCHITECTURE-REVIEW.md` | ID AIR-RE-NT-001; version 1.1.0-detailed-design; review date 2026-12-24; status public-documentation analysis only/no code copied or dependency adopted | Historical upstream documentation-level architecture review. | AIR-NT-RE-002, compatibility spec, engine architecture, ADR-020, LGPL legal review. | Clearly superseded for source-level claims by pinned AIR-NT-RE-002. Keep historical scope explicit; do not treat docs review as source/test audit or performance/license conclusion. | Content inspected; historical documentation review only. **PARTIAL / HISTORICAL** |
| 113 | `docs/research/NOTIFICATION-REFERENCE-ENGINE-COMPONENT-REVIEW.md` | ID AIRBASE-RESEARCH-NOTIFY-001; review date 2026-12-24; status preliminary source review/no dependency adoption; version/owner missing | Notification/eventing reference component analysis. | Notification specs, upstream event/queue/persistence source, licenses, security, tests. | Add version/owner and exact commit/source/test references per component; distinguish inspected tests from executed tests; no dependency adoption without ADR/SBOM/security/legal evidence. | Review says no upstream tests/SBOM/vulnerability scan claimed. **PARTIAL / NO ADOPTION** |
| 114 | `docs/research/PERFORMANCE-REFERENCE-ENGINE-RESEARCH.md` | ID AIRBASE-RE-PERF-001; version 1.0.0-proposed; status research plan, comparative benchmark execution pending; owner missing | Comparative performance/reliability reverse-engineering plan. | Performance SLO spec, engine architecture, source review, benchmark harness, license/security. | Require exact upstream commit, workloads, environment, raw histograms and reproducible commands; no project popularity or upstream benchmark comment is Airbase evidence. | Plan only; new comparative benchmark not executed. **PARTIAL** |
| 115 | `docs/research/PRODUCTION-ENGINEERING-REFERENCE-RESEARCH.md` | ID AIRBASE-RE-ENG-001; version 1.0.0-proposed; status research protocol/evidence map, not adoption approval; owner missing | Component-level reference research protocol for NautilusTrader, LEAN, Freqtrade and Hummingbot. | Production engineering standard, component specs, source/test/benchmark/license/security reviews. | Add explicit evidence status for every candidate; require executed tests, benchmark, legal/security and ADR before adoption. Keep Airbase contracts and invariants authoritative. | Protocol inspected; complete evidence bundle absent. **PARTIAL** |
| 116 | `docs/research/QUANT-REFERENCE-COMPONENT-MAPPING.md` | ID AIRBASE-RESEARCH-QUANT-001; version 1.0.0-proposed; status preliminary mapping/exact pinned-source test audit pending; no adoption; owner missing | Quant strategy/indicator/execution/backtest component mapping across reference engines. | Quant specs, SDK, source/test paths, licensing, security, operational complexity and ADRs. | Every mapped candidate needs immutable commit and corresponding test path, executed result, license/SBOM/security and Airbase interface spike; unknown remains OPEN. | Source/test audit pending; adoption none. **PARTIAL / NO ADOPTION** |
| 117 | `docs/research/REFERENCE-ENGINE-ANALYSIS.md` | ID AIR-ENG-REF-001; version 1.2.0-proposed; status candidate analysis plan/no third-party code imported; owner missing | High-level reference-engine register and method. | Reference evaluation, source review, implementation plan, claims/provenance, legal and security. | Maintain as historical index/plan; ensure current pinned source review and evidence matrix supersede generic candidate descriptions. Avoid treating root license labels as full dependency clearance. | Content inspected; source links mutable and per-candidate current checks remain. **PARTIAL** |
| 118 | `docs/research/REFERENCE-ENGINE-EVALUATION.md` | ID AIRBASE-RESEARCH-ENG-001; version 1.0.0-proposed; status initial desk review, pinned-source/spikes pending; owner missing | Comparative engine evaluation framework and initial desk review. | NautilusTrader, LEAN, Freqtrade, Hummingbot; technology ADR, benchmarks, tests, license/security. | Distinguish observed, inferred and hypothesized claims; refresh exact versions and dependencies for adoption; benchmark only equivalent workloads. | Initial desk review only; not adoption or production suitability. **PARTIAL / HISTORICAL BASELINE** |
| 119 | `docs/research/REFERENCE-ENGINE-SOURCE-REVIEW-2026-12-24.md` | ID AIRBASE-RESEARCH-ENG-002; version 1.0.0-proposed; status preliminary source inspection/full pinned-commit test audit pending; no adoption | Dated historical source inspection; blob SHAs explicitly not repository commit SHAs. | Current pinned source research, upstream licenses, tests, dependencies and security advisories. | Preserve distinction between blob and commit SHAs; supersede findings with commit-pinned source audit and exact test paths. No source/test execution inferred. | Historical preliminary review; not complete source audit. **PARTIAL / HISTORICAL** |
| 120 | `docs/research/REVERSE-ENGINEERING-IMPLEMENTATION-PLAN.md` | ID AIR-RE-PLAN-002; version 1.2.0-proposed; status engineering plan/no third-party code imported; owners Engine Architecture, Execution, Quant Research, Security, Release Engineering | Work plan converting reference research into Airbase-owned implementation work. | Reference evaluations, technology ADR, compatibility specs, source/test/license/security, account preservation and broker verification. | Keep implementation gated by approved Airbase contracts and ADRs; distinguish third-party product claims from Airbase facts; preserve VERIFY_AGAINST_BROKER_SPEC. No source adoption or implementation authorization from this plan. | Plan inspected; implementation spikes/adoption remain open. **PARTIAL** |

### Batch 12 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-037 | High | 111–120 | Consolidate overlapping research plans and historical reviews into one provenance index with exact revision, source, test, execution, license and security evidence status. |
| DOC-REG-038 | High | 112, 114, 118, 119 | Distinguish documentation review, source inspection, test-source inspection, executed tests and benchmark evidence; never promote one evidence class into another. |
| DOC-REG-039 | Critical | 115–120 | No upstream code/dependency adoption until mapped ownership, compatibility, tests, license, security/SBOM and approved ADR are complete. |



## 13. Individual review records — batch 13 (candidates 121–130)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 121 | `docs/roadmap/ENGINEERING-EPICS-AND-ACCEPTANCE.md` | ID AIRBASE-DELIVERY-001; version 1.0.0-proposed; status proposed delivery baseline; purpose stated; owner missing | Ordered implementation epics, dependencies and acceptance gates. | SRS, seven-domain architecture, contracts, validation strategy, release gates, engineering standards. | Validate each epic's requirement links, dependency graph, owner, acceptance evidence and gate status; avoid using backlog definition as evidence of implementation. E29 clarifies no account lifecycle operations or LIVE authorization. | Backlog inspected; epic execution/evidence not proven. **PARTIAL** |
| 122 | `docs/roadmap/ROADMAP.md` | Document ID/version/status/owner missing | High-level dependency-driven implementation roadmap and LIVE gates. | Epics, architecture foundation, engineering substrate, broker DEMO, release/security/risk evidence. | Add metadata and stable milestone IDs; keep dates subordinate to evidence gates; explicitly preserve DEMO/LIVE separation and operator activation authority. | Content inspected; roadmap completion not evidenced. **PARTIAL** |
| 123 | `docs/security/SUPPLY-CHAIN-RELEASE.md` | ID AIR-SEC-SUPPLY-001; version 1.1.0-detailed-design; status proposed controls/certification not achieved; owner missing | Build integrity, dependency/license/SBOM, signing and release assurance. | CI/CD, production standards, dependency manifests, threat model, release gates, vulnerability disclosure. | Define control owners and tooling; generate actual SBOM/signature/provenance and vulnerability scan artifacts before claiming controls achieved. Certification explicitly not achieved. | Controls described; no SBOM/signing/scan drill evidence. **PARTIAL / SECURITY GATE** |
| 124 | `docs/security/THREAT-MODEL.md` | Document ID/version/owner missing; status initial threat model, update against actual implementation/deployment | Security threat model for assets, boundaries, attack paths and incident severity. | IAM, deployment, broker adapter, AI safety, supply chain, operations, account-preservation invariant. | Add metadata, stable threat/control IDs, trust-boundary diagrams and owner/test mapping; update from actual deployment only after implementation exists. Verify account existence independent of Airbase suspension. | Initial model inspected; no penetration/red-team execution evidence. **PARTIAL / SECURITY-CRITICAL** |
| 125 | `docs/trading/EXECUTION.md` | Document ID/version/status/owner missing | Concise OMS/EMS/broker adapter/position/risk responsibility split and execution/reconciliation overview. | OMS/EMS detailed specs, canonical state machines, broker adapter, Risk Authority, Position Management, reconciliation. | Add metadata and state clearly as overview/derivative; ensure no competing state transitions and all unknown outcomes remain unresolved until broker reconciliation. Never fabricate missing fills. | Content inspected; full state-machine crosswalk pending. **PARTIAL / AUTHORITY OVERLAP** |
| 126 | `docs/trading/ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md` | ID AIRBASE-TRD-ITME-002; version 1.0.0-proposed; status proposed addendum/calibration and architecture acceptance required; authority extends ITME-001/RISK-ITME; owner Domain V; domains II/III/IV/V/VII | Pre-trade assessment, active position management, exit proposals and opportunity reallocation. | Position Management ITME, Risk Authority, Capital Allocation, OMS/EMS, market intelligence, portfolio. | Must not supersede referenced authority; resolve overlaps and ensure ITME only proposes, Risk authorizes, OMS/EMS dispatch. Quantitative calibration requires independent validation. | Content inspected; calibration and owner approval pending. **PARTIAL / AUTHORITY OVERLAP** |
| 127 | `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md` | ID AIRBASE-TRD-STATE-001; version 1.0.0-proposed; status proposed canonical design/approval and tests pending; owner OMS and EMS; last reviewed 2026-12-24; authority explicitly canonical | Canonical separate OMS Order and EMS ExecutionAttempt state machines. | OMS/EMS specs, API/events, broker mapping, UI state, schema and reconciliation. | Treat as sole lifecycle transition authority. Validate every event, command, timeout, partial fill, correction, cancellation and unknown outcome against schema and tests. Versioned projections must not redefine state. | State-machine source inspected; domain-owner approval/contract generation/tests pending. **PARTIAL / CRITICAL CONTRACT** |
| 128 | `docs/trading/PORTFOLIO-ACCOUNTING.md` | Document ID/version/owner missing; status proposed financial-domain spec; broker semantics/accounting policy need independent review | Internal ledger, valuation, broker reconciliation and P&L/accounting boundary. | SCHEMA-SPECIFICATION, broker executions/transactions, position management, risk ledger, performance attribution. | Add metadata and define posting/correction immutability, journal balancing, source fact linkage, FX/financing/fees, precision and reconciliation. Broker facts remain external truth; internal ledger records Airbase accounting treatment, not substitute facts. | Golden fixtures listed; no independent accounting-policy approval or calculation evidence. **PARTIAL / CRITICAL FINANCIAL** |
| 129 | `docs/trading/POSITION-MANAGEMENT-ITME-SPEC.md` | ID AIRBASE-TRD-ITME-001; version 1.0.0-proposed; status proposed/quantitative validation and architecture review required; owner Domain V; collaborators II/III/IV/VII | Position aggregate, thesis/protection and ITME management proposal semantics; companion extends this baseline. | Position Management spec, ITME addendum, broker reconciliation, Risk Authority, OMS/EMS, accounting. | Distinguish aggregate ownership from decision logic; position closure requires broker confirmation; strategy quarantine must not stop position management/reconciliation. ITME cannot route orders or replace risk. | Checklist inspected; quantitative validation/architecture review pending. **PARTIAL** |
| 130 | `docs/trading/RISK-ITME.md` | Document ID/version/status/owner missing | Concise financial risk authority and ITME overview with sizing formula and safety checks. | Risk Engine, Capital Allocation, Position Management ITME, broker capability/precision, accounting. | Add metadata and declare overview/derivative role. Formula only valid for verified linear instruments; CFD financing, spread, margin, FX and gap risk require instrument-specific model. Risk Authority remains sole decision/reservation owner. | Formula/validation plan inspected; broker limits/precision and sizing tests not verified. **PARTIAL / AUTHORITY OVERLAP** |

### Batch 13 cross-record findings

| Finding ID | Severity | Affected records | Required disposition |
|---|---|---|---|
| DOC-REG-040 | High | 121–124 | Convert roadmap/security controls into owner-bound, artifact-backed gates; do not infer achieved status from specification. |
| DOC-REG-041 | Critical | 125–130 | Reconcile OMS/EMS lifecycle, ITME proposal, position authority, risk reservations and portfolio ledger into one non-overlapping authority map. |
| DOC-REG-042 | Critical | 127–130 | Financial state, broker-confirmed executions, accounting postings and risk reservations require canonical field-level schema and independent domain approval. |



## 14. Additional per-document records — deferred inventory paths (review records 131–140)

These files were present in the pinned 142-candidate inventory but were not included in the earlier batches because the review sequence followed thematic groups rather than strict tree order. They are now individually recorded; their record IDs continue the register sequence.

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 131 | `docs/quant/SIMULATION-SPECIFICATION.md` | ID AIRBASE-QUANT-SIM-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | Simulation environments for unit/scenario, replay, paper, fault injection and DEMO with explicit fidelity labels. | Deterministic simulation, backtest, Strategy SDK, broker testing, risk, OMS/EMS. | Define simulator interfaces, fidelity taxonomy and side-effect barriers; simulated/paper fills must never become broker-confirmed facts or authorize LIVE. | Specification only; no simulator harness/run evidence. **PARTIAL** |
| 132 | `docs/quant/STRATEGY-LIFECYCLE-SPECIFICATION.md` | ID AIRBASE-QUANT-LIFE-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | Strategy artifact and runtime lifecycle from authoring/deploy through pause, quarantine, recovery and retirement. | Strategy SDK, artifact registry, IAM, fleet orchestration, risk, audit, release gates. | Define immutable artifact attestation, transition guards and restart/rollback; worker quarantine must not stop independent risk, position supervision or broker reconciliation. | Specification only; no runtime lifecycle tests. **PARTIAL** |
| 133 | `docs/quant/STRATEGY-SDK-SPECIFICATION.md` | ID AIRBASE-QUANT-SDK-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | Broker-neutral strategy authoring/runtime API; strategies emit typed proposals only. | Trade Intent, engine runtime, sandbox, market data, position view, Risk Authority, OMS/EMS. | Enforce no broker credentials/network/order endpoints; align StrategyContext and output schemas with canonical intent contract; do not copy upstream order-submission authority. | Contract only; no SDK implementation/sandbox evidence. **PARTIAL / SECURITY-CRITICAL** |
| 134 | `docs/quant/STRATEGY-VALIDATION-PROCEDURES.md` | ID AIRBASE-QUANT-VAL-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | Strategy validation stages and promotion criteria. | Backtesting, simulation, data catalog, risk, model evaluation, release/strategy lifecycle. | Require holdout/walk-forward/robustness evidence, dataset lineage, leakage controls, independent reviewer and rollback; validation approval must not grant trading or LIVE permission. | Procedures only; no executed validation artifact. **PARTIAL** |
| 135 | `docs/quant/TRADE-INTENT-CONTRACTS.md` | ID AIRBASE-QUANT-INTENT-001; version 1.0.0-proposed; status proposed/acceptance pending; owner Trading & Quantitative Engineering | Immutable proposal contract from strategy/AI to deterministic domain authorities. | Strategy SDK, AI proposals, Risk Authority, OMS, event/schema, evidence references. | Maintain strict distinction intent/order/approval/reservation/fill; version fields and expiry/revision semantics; reject untrusted sizing/protection hints unless validated. | Contract only; schema and compatibility tests absent. **PARTIAL / CRITICAL CONTRACT** |
| 136 | `docs/requirements/ENGINE-REQUIREMENTS.md` | ID AIR-SRS-ENG-001; version 1.2.0-proposed; parent SRS; status proposed, owners/tests to be assigned | Engine/research/release requirements supplement. | SRS, engine architecture, clock/replay, FFI, test strategy, traceability. | Add owner and requirement-level acceptance/test IDs; ensure Rust/Python implementation language is not treated as approved while technology ADR remains open. | Requirements specified; tests not assigned/executed. **PARTIAL** |
| 137 | `docs/requirements/SRS.md` | Version 1.3.0-proposed; status proposed baseline; document ID/owner missing | Primary system requirements specification. | Product charter, mandate, architecture, domain contracts, traceability, epics and validation strategy. | Add stable document ID/owner/review date; atomize all requirements with owner, rationale, shall statement, acceptance, canonical contract, test ID, evidence and release gate. Verify every requirement reference. | SRS content inspected; requirement atomization and end-to-end traceability incomplete. **PARTIAL / PRIMARY REQUIREMENTS GAP** |
| 138 | `docs/research/AI-INTEGRATION-REFERENCE-REVIEW.md` | ID AIRBASE-RESEARCH-AI-001; version 1.0.0-proposed; status architecture mapping, upstream source/test audit open; pattern references only/no dependency adoption; owner missing | Safe AI integration pattern review across trading engine references. | AI governance, tool permission matrix, strategy interfaces, event/context, simulation, execution boundary. | Pin exact source/test evidence per candidate; distinguish source/test inspection from execution and don't attribute Airbase AI governance capabilities to upstream projects. | Preliminary review; immutable source/test audit open. **PARTIAL / NO ADOPTION** |
| 139 | `docs/research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md` | Current canonical branch report v0.5.0-source-rc11; pinned v2.0.0rc11 commit `94490f6e9c61db83253c19a082f45c4ab1079772`; upstream exact-commit CI runs 49192654128/53940/54058 succeeded; tag unsigned/unverified | Current pinned source-level NautilusTrader v2 RC11 investigation. | Compatibility spec, engine architecture, queue/node/trader, financial objects, persistence, FFI, tests, CI, license and provenance. | Complete remaining subsystem/test coverage; verify stable release/tag/provenance, licensing and legal; design Airbase differential tests and execute in authorized environment. Do not equate upstream CI with Airbase compatibility. | Source/test-source inspection and upstream CI verified; no Airbase differential tests; component-level source review remains partial. **PARTIAL / PRERELEASE** |
| 140 | `docs/research/BROKER-ADAPTER-REFERENCE-COMPONENT-REVIEW.md` | ID AIRBASE-RESEARCH-BRK-001; version 1.0.0-proposed; status component map/source pins/test execution/adoption open; pattern-only/no source reuse; owner missing | Broker adapter reference-component reverse-engineering review. | BrokerPort, adapter spec, Capital.com capability verification, upstream test/license/security reviews. | Add exact upstream commit and test path for each candidate; execute tests/benchmarks before adoption; root license label is not sufficient. Capital.com official spec remains authoritative for broker wire facts. | Preliminary component map; no dependency adoption. **PARTIAL / NO ADOPTION** |

## 15. Final two baseline inventory records (review records 141–142)

| # | Repository path | Source metadata (observed) | Role and authority | Dependencies / cross-references | Findings and required corrections | Verification / disposition |
|---:|---|---|---|---|---|---|
| 141 | `docs/trading/TRADING-MODE-ORCHESTRATION-SPEC.md` | ID AIRBASE-TRD-MODE-001; version 1.0.0-proposed; status proposed engineering baseline; owner missing | Manual/Assisted/Autonomous mode and command authority contract. | Risk Authority, OMS/EMS, AI governance, IAM, autonomous operations, release gates, account boundary. | Strongly preserves broker account lifecycle and operator suspension semantics. Add owner and machine-readable mode-transition schema; prove every exposure-increasing action uses the same Risk/OMS/EMS path in all modes. | Requirements REQ-MOD-001–010 referenced; no mode transition tests. **PARTIAL / SAFETY-CRITICAL** |
| 142 | `docs/visual/COMPLETE-VISUAL-DESIGN-AND-ARCHITECTURE.md` | ID AIRBASE-VIS-001; version 1.0.0-proposed; status engineering specification/Figma authoring pending access approval; owner missing | Visual source package and logical architecture diagrams; not authority for contracts/deployment. | C4, design system, frontend specs, API/events, risk, OMS/EMS, IAM and Figma assets. | 13 TODO markers were previously observed; re-count and close every TODO. Assign stable diagram IDs, canonical source per view, owner/revision and render checks; ensure no visual contradicts account-preservation or authority boundaries. | Figma authoring and QA pending; diagrams not fully validated. **PARTIAL / VISUAL GOVERNANCE** |

### Post-snapshot register artifact

`docs/governance/AIR-DOC-AUDIT-002-PER-DOCUMENT-REVIEW-REGISTER.md` was created after the pinned 142-candidate baseline snapshot. It is an audit artifact and not one of the original 142 candidates. It must be included in future recursive inventory snapshots and governed by the same metadata, review and validation standard. Its own current metadata is ID AIR-DOC-AUDIT-002, version 0.1.0-proposed; status partial evidence register; owner Engineering Governance (proposed).

## 16. Register completion boundary

The register now has 142 unique record IDs mapped to the 142 paths in the pinned baseline inventory. This completes **inventory and first-pass record coverage only**. It does not complete the full substantive audit of all 142 documents. Deep review of complete content, all references/diagrams/contracts and dependency impacts remains required, alongside discrepancy closure and owner approval. Any row status such as PARTIAL or INSPECTED records the first-pass evidence available and must not be interpreted as full-document sign-off.



## 17. Discrepancy disposition update

This section records only closure supported by changes already present on the branch. It does not infer closure from a proposed recommendation.

| Finding ID | Current disposition | Evidence / reason | Residual work |
|---|---|---|---|
| DOC-REG-018 | PARTIALLY RESOLVED | AIR-NT-COMPAT-001 header/revision history metadata has been reconciled to v0.6.0-proposed; AIR-NT-RE-002 now records source/test evidence at v0.7.0-proposed. | Direct Strategy/ExecutionAlgorithm order-submission capability remains a compatibility mismatch. Airbase intent-only strategy boundary and adapter enforcement still require approved architecture and differential tests. |
| DOC-REG-024 | RESOLVED — inventory/version control only | AIR-DOC-AUDIT-001 v0.8.0-proposed distinguishes the original 142-candidate baseline from the 143-candidate current branch inventory; AIR-DOC-AUDIT-002 maps all 142 original paths with zero omissions/extras. Historical reviews are explicitly identified as historical. | Semantic discrepancies and content corrections in other findings remain separate and open. |
| DOC-REG-001–017, DOC-REG-019–023, DOC-REG-025–043, DOC-REG-046–048, DOC-REG-050–054 | OPEN | No complete correction/evidence/owner-acceptance bundle has been recorded for these findings. | Resolve affected source documents and dependents, validate machine-readable contracts/diagrams/state transitions, and record accountable owner acceptance. |
| DOC-REG-044, DOC-REG-045, DOC-REG-049 | RESOLVED — formatting only | Corrected source files were re-fetched from the PR branch; the documented literal escaped-newline defects are absent at the corrected locations. | These dispositions close only the named formatting defects. Complete semantic review of affected documents and repository-wide escaped-newline scanning remain open. |

**Disposition totals:** 4 resolved (limited scope), 1 partially resolved, 49 open. The 54 findings are DOC-REG-001 through DOC-REG-054. Resolved findings are DOC-REG-024 (inventory/version control only), DOC-REG-044 (Portfolio Accounting formatting), DOC-REG-045 (operations-document formatting), and DOC-REG-049 (notification-document formatting); DOC-REG-018 is partially resolved. The remaining 49 findings are open. These row-level findings overlap the 15 earlier audit-level discrepancy themes and must remain cross-mapped before final sign-off.

**Closure rule:** A finding may move to RESOLVED only when (a) canonical source is corrected, (b) all dependent documents are updated or explicitly declared derivative, (c) automated/static/contract tests appropriate to the finding pass on the exact commit, (d) evidence is linked, and (e) the accountable owner accepts the disposition. Findings that require architecture decisions remain blocked until source verification is complete and the ADR is approved.


## 18. Mandatory scope clarification — first-pass screening is not full audit completion

**Disposition register coverage:** Section 17 enumerates DOC-REG-001 through DOC-REG-054. The 54-row total is reconciled as 4 limited-scope resolved, 1 partially resolved and 49 open. A resolved formatting finding closes only the exact formatting defect described; it does not approve the affected document or close its substantive review.

The 142 records were populated from the pinned source files, but the review workflow in this revision primarily screened document metadata, purpose/authority, selected representative sections and visible dependencies. It did not perform a line-by-line semantic review of every file or exhaustively validate every embedded table, code block, diagram, reference, requirement and contract.

Accordingly:
- **Complete:** 142/142 baseline paths have a unique first-pass register record; path parity is exact. This is first-pass screening coverage only.
- **Incomplete:** exhaustive per-document content review; full dependency/cross-reference validation; complete discrepancy correction; contract/schema/state-machine/diagram semantic checks; independent owner review.
- **Not claimed:** document approval, implementation correctness, broker verification, passing tests or architecture sign-off.

The next audit pass must deepen each record using complete file content and record exact source ranges or section identifiers supporting each material finding. Where the file is too large for a single pass, use bounded sections and preserve continuation tracking. Do not convert first-pass status to APPROVED without owner evidence.



## 19. Deep-review evidence pass 1 — primary requirements and trading contracts

**Baseline source snapshot:** `842da3333ec5d3618e89fb57b01bc10d49d0d744`. The following ten files received a deeper section/contract review beyond the initial metadata screening. The findings below are limited to the inspected sections and do not constitute approval.

| File | Inspected extent | Positive consistency evidence | Remaining discrepancy / verification |
|---|---|---|---|
| `docs/requirements/SRS.md` | 421 lines; purpose, actors, invariants, functional requirements, modes, NFRs, addenda through performance requirements | Requirement catalogue is extensive; includes command, market, fleet, risk, execution, ITME, AI, broker, UX, backend, quant and performance families. | No document ID/owner in header. Multiple addenda create traceability/precedence risk. Combined SRS + ENGINE-REQUIREMENTS contain 246 unique REQ identifiers with zero duplicate identifiers; this does not prove atomicity, complete definition/reference closure or test traceability. |
| `docs/requirements/ENGINE-REQUIREMENTS.md` | 53 lines; engine, replay, model and data requirements | Distinct supplement ID family; no duplicate requirement identifiers across SRS and this supplement in the pinned snapshot. | Parent/additive relationship is stated but requirement ownership and acceptance/test links remain incomplete. Rust/Python implementation requirements depend on unapproved technology/FFI decision. |
| `docs/architecture/SAD.md` | 71 lines; all 12 sections | Explicit modular-core-first strategy; strategy/AI direct broker access prohibited; separate planes and failure semantics; broker account preservation explicit. | Rust-native engine direction remains a preference subject to benchmark and FFI safety spike; control-plane language and hosting remain open. SAD lacks stable document ID/owner metadata. |
| `docs/architecture/DOMAIN-MODEL.md` | 28 lines; full responsibility matrix, authority boundaries, aggregates and context map | Explicit Risk Authority sole exposure authorization; broker external facts; ITME proposal-only; Black Box evidence-only; AI permission-bounded. | No document metadata or stable aggregate/service IDs. Capital Allocation appears under Command & Control while Risk/Reservation Ledger appears under Defense & Risk; precise allocation-vs-risk budget ownership needs canonical command/schema crosswalk. |
| `docs/architecture/COMPONENT-SPECS.md` | 59 lines; full responsibility matrix, dependency graph, interface and acceptance rules | Explicitly assigns Account Boundary, Risk Authority, OMS, EMS, Broker Adapter, Reconciliation, Position Management, ITME and Black Box boundaries. It explicitly forbids account disable/delete/deactivate and direct strategy/AI broker execution. | Component IDs and event names need registry parity; no per-component schema or generated API/event mapping. Deployment section describes a proposed target, not deployed topology. |
| `docs/data/SCHEMA-SPECIFICATION.md` | 133 lines; entities, sizing, transactional invariants, migration and canonical ownership | Logical schema separates risk reservations, orders, attempts, broker execution facts, position projection, reconciliation and audit events. It preserves broker truth and no cascade deletion of account evidence. | Physical migration root is absent; schema is proposed. Field-level definitions, FKs, indexes, RLS, journal balancing and migration rollback remain incomplete. Linear sizing formula is explicitly non-universal and requires payoff adapters. |
| `docs/interfaces/API-CONTRACTS.md` | 101 lines; policy, complete public endpoint inventory, TradeIntent/RiskDecision examples, OMS/EMS states, error taxonomy and security | Public routes are read/intent/command-request surfaces; direct broker mutation APIs are explicitly private. Financial JSON values are decimal strings. Account discovery is protected/read-only. | OpenAPI generation and complete field-level request/response schemas remain pending. Exact OMS and EMS state vocabulary matches the canonical state-machine state vocabulary in the inspected inventory; generated schema parity is not yet automated. |
| `docs/interfaces/EVENT-CONTRACTS.md` | 181 lines; envelope, 37 event catalogue IDs, transition payload rules, legacy mapping, delivery/recovery and compatibility | 37 unique AIR-EVT identifiers; no duplicate event IDs in this file. Envelope includes schema version and aggregate sequencing concepts. | Status explicitly says payload schemas and compatibility automation pending. Producer/consumer completeness, field-level schemas and runtime publication evidence are not established. |
| `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md` | 324 lines; aggregate identities, OMS/EMS states, transitions, Mermaid state diagrams, fill/cancel/correction semantics, verification matrix | Separate OMS Order and EMS ExecutionAttempt aggregates; explicit unknown submission and reconciliation-first states; API state vocabulary matches inspected canonical state vocabulary. | Proposed only; domain approval, generated contract and executable transition tests pending. Need check diagram transitions against table definitions and broker capability limits. |
| `docs/quant/RISK-ENGINE-SPECIFICATION.md` | 102 lines; authority, lifecycle, invariants, interfaces, persistence, security and verification | Sole deterministic exposure-increasing authority; atomic approval/reservation; no broker dispatch; explicit account preservation and stale/unknown fail-closed behavior. | Must be reconciled with Capital Allocation, risk ITME overview and position ITME. Reservation concurrency/atomicity tests and approved physical schema are absent. |
| `docs/quant/ORDER-MANAGEMENT-SPECIFICATION.md` | 100 lines; order aggregate, lifecycle, invariants, contracts, persistence, security and verification | OMS owns internal intent/lifecycle only; lifecycle state machine is expressly canonical; EMS owns attempts; broker facts and accounting remain separate. | Need verify full parent/child/OCO/cancel/replace transitions against state-machine tables and capability evidence; no executable tests or physical migration evidence. |

### 19.1 Static consistency checks executed on the pinned text

| Check | Result | Interpretation |
|---|---|---|
| Unique REQ identifiers across SRS + ENGINE-REQUIREMENTS | 246 unique identifiers; zero duplicates | Identifier uniqueness only; does not establish requirement completeness or atomicity. |
| Unique AIR-EVT identifiers in EVENT-CONTRACTS | 37 unique identifiers; zero duplicates | Event ID uniqueness only; does not establish payload correctness or producer/consumer completeness. |
| OMS/EMS state tokens in API-CONTRACTS vs ORDER-LIFECYCLE-STATE-MACHINES | Exact token-set parity for the inspected public OMS and EMS vocabularies | Positive lexical consistency; does not validate transition graph semantics or generated API schema. |
| Metadata | SRS, SAD and DOMAIN-MODEL lack full document metadata headers | Governance correction remains required. |
| Implementation evidence | Schema migrations, OpenAPI generation, payload schemas and transition tests are not present in these documents as executed artifacts | Specification maturity must remain distinct from implemented/verified maturity. |

**Review status:** This deep pass improves evidence quality for ten critical documents. It does not close the corresponding architecture, schema, event, state-machine or requirement traceability discrepancies.


## 20. Deep-review evidence pass 2 — broker adapter and Capital.com boundary

**Baseline source snapshot:** `842da3333ec5d3618e89fb57b01bc10d49d0d744`. Seven broker-facing documents were reviewed across their complete section structure and key protocol, authority, retry, synchronization and verification rules. No broker endpoint or capability is promoted to verified by this review.

| File | Inspected extent | Positive consistency evidence | Remaining discrepancy / verification |
|---|---|---|---|
| `docs/broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md` | 559 lines; broker-neutral port, environment/auth, account/instrument discovery, market data, order/protection, reports, retries, reconciliation, security and acceptance | Evidence rule requires every endpoint/field/quota/order semantic to remain VERIFY_AGAINST_BROKER_SPEC until pinned and DEMO-tested. Port explicitly excludes broker account disable/delete/deactivate/close. Emergency actions operate on Airbase permission/exposure. | Contains documented numeric/session/stream claims (e.g. 10-minute idle validity, 40 subscriptions, endpoint paths) that remain unverified. Official source register must pin exact current OpenAPI/docs revision, retrieval date and fixture digest; no broker DEMO execution evidence is established. |
| `docs/broker/CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md` | 131 lines; endpoint inventory, envelopes, order example, errors, schema governance and acceptance | Distinguishes local session DELETE from account lifecycle; order/position mutation is EMS-only; preserves raw wire evidence and decimal string semantics. | Documentation-derived map; official OpenAPI field-level schemas and golden fixtures not yet verified. Timeout-before/after-write, unknown enum and response drift cases remain proposed. |
| `docs/broker/CAPITAL-COM-AUTHENTICATION-SESSION-SPEC.md` | 104 lines; auth flow, session state machine, secret rotation, errors, read-only phase and tests | Explicit UNKNOWN authentication state; no automatic account switch; session invalidation is not account closure; mutations suspend on auth failure. | Encryption algorithm, key format, timestamp unit, token expiry, exact quotas and session response semantics require exact official revision and vectors. Broker keys may have trading privileges, so read-only behavior must be enforced inside Airbase. |
| `docs/broker/CAPITAL-COM-CAPABILITY-MATRIX.md` | 48 lines; 16 capability rows, adapter ports, execution semantics, account preservation and evidence record | All listed capabilities are explicitly VERIFY_AGAINST_BROKER_SPEC; unknown capability blocks dependent operations; DEMO mutation testing is a separate approval phase. | No capability has evidence fields populated with official spec revision, account type/region, instrument, test_run_id and reviewer. No execution approval. |
| `docs/broker/CAPITAL-COM-ERROR-RATE-LIMIT-RECOVERY-SPEC.md` | 91 lines; error taxonomy, retry matrix, numeric quota baseline, throttler, WebSocket recovery, recovery gate and fault tests | No blind retry of order submission; ambiguous mutation after request write remains SUBMISSION_UNKNOWN; reconciliation traffic receives reserved capacity; account lifecycle preserved during recovery. | Numeric quota/endpoint/session claims and streaming close-code behavior need source pinning and current fixture verification. Fault-injection cases are specified, not executed. |
| `docs/broker/CAPITAL-COM-EXECUTION-AND-POSITION-SYNC-SPEC.md` | 93 lines; pre-dispatch authorization, dispatch, EMS attempt, unknown outcome, position sync, protection, reservation and tests | Clear authority split: OMS internal order, EMS dispatch, broker facts, reconciliation convergence, accounting postings. A close request is not flatness; protection values distinguish internal from broker-held. | Broker confirmation, partial-close/deal behavior, protection amendments and exact reconciliation surfaces are unverified. No DEMO evidence or adapter implementation. |
| `docs/broker/CAPITAL-COM-INSTRUMENT-AND-MARKET-DATA-SPEC.md` | 80 lines; instrument identity, mapping lifecycle, quote, bars, streaming, freshness and tests | Requires instrument-specific precision, quantity step, margin/financing, sessions, source digest and verified_at; unknown critical bound makes instrument non-tradable. | Current 1,000-bar and 40-subscription limits, stream semantics, timezones, instrument metadata and recovery/backfill must be verified against the exact broker API revision and selected account. |

### 20.1 Broker boundary checks

- The broker abstraction lists session/account/instrument/market/order/position operations but excludes account lifecycle mutation methods. Account close/disable/delete/deactivate are explicitly forbidden; closing a *position* remains a separate trading action subject to authorization and broker confirmation.
- The API endpoint map includes `DELETE /session` only as local API-session termination. It must never be described as broker account closure.
- Capital.com session credentials may carry trading privileges; an Airbase read-only discovery phase therefore requires internal method allowlists, restricted egress/proxy policy where feasible and negative mutation tests.
- An ambiguous order submission is never blindly retried. The exact broker state must be resolved using confirmation, open orders, transactions and position evidence before re-dispatch.
- Broker facts remain raw and immutable; internal position projections and accounting treatment remain separate.
- No broker capability is verified by these documents alone. Official source and controlled DEMO fixture evidence are mandatory.

**Deep-review status:** Seven broker documents reviewed in depth at the specification level. All broker capability and wire claims remain unverified; no broker tests were run and no account or adapter was modified.


## 21. Deep-review evidence pass 3 — OMS/EMS state-machine table-to-diagram consistency

**Source:** `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md` at baseline snapshot `842da3333ec5d3618e89fb57b01bc10d49d0d744`.

A direct comparison of the canonical OMS transition table and Mermaid diagram found one explicit transition present in the diagram but absent from the allowed-transition table:

| Aggregate | Source range | Table / diagram comparison | Disposition |
|---|---|---|---|
| OMS Order | Allowed transitions table, lines 77–112; OMS Mermaid diagram, lines 147–192 | Diagram contains `REQUIRES_REAUTHORIZATION --> RISK_PENDING`; no corresponding table row exists. The state is classified non-terminal in the state definitions, but the allowed transition table does not define its exit. | **OPEN — DOC-REG-043** |
| EMS ExecutionAttempt | Allowed-next-state table, lines 118–134; EMS Mermaid diagram, lines 194–227 | The inspected diagram edges are represented by the table's allowed-next-state lists, including `WORKING/PARTIALLY_FILLED/CANCEL_PENDING --> RECONCILING`. | No mismatch found in this comparison. |

**DOC-REG-043 — High severity:** The OMS transition table and Mermaid diagram are not fully equivalent. The intended reauthorization path must be confirmed by the OMS and Risk Authority owners. If valid, add the guarded transition (fresh intent digest, current risk decision and new reservation); if invalid, remove the diagram edge. Do not silently choose one representation. The transition validator should compare table and diagram edge sets automatically.

This is a real cross-document consistency defect discovered during deeper review. It remains open and blocks state-machine sign-off until canonical source and generated diagram are reconciled.



## 22. Documentation formatting discrepancy — disposition

**DOC-REG-044 — Markdown escaped line break in Portfolio Accounting**

- **Affected file:** `docs/trading/PORTFOLIO-ACCOUNTING.md`
- **Baseline evidence:** At baseline blob `caedf54c9cb7595101a139596d5444f4407f51cd`, line 20 contained literal characters `\\n\\n` between the section heading and paragraph. This caused the heading and body to be rendered as a single Markdown line rather than a heading followed by a paragraph.
- **Correction:** Replaced the literal escape sequence with actual Markdown line breaks.
- **Correction commit:** `a790c215c46983668f5546dee55c7e1674543653`
- **Verification:** Updated file re-fetched from the PR branch and the literal escaped sequence was confirmed absent at the corrected section.
- **Disposition:** RESOLVED — formatting defect only. Document metadata and financial-domain semantic review remain open under the relevant existing findings.

This correction does not change accounting semantics, schema authority or financial behavior.



## 23. Additional Markdown formatting discrepancy — operations documents

**DOC-REG-045 — Literal escaped newline sequences in section headings**

- **Affected files:** `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md` and `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md`.
- **Baseline evidence:** The release-gates file contained literal `\\n\\n` between the “Release evidence package” heading and its paragraph; the runbooks file contained the same literal sequence between “Ambiguous order submission” and its cross-reference paragraph. Both caused heading/body concatenation in Markdown.
- **Corrections:** Replaced literal escape sequences with actual line breaks.
- **Correction commits:** `629a802f5257228d44d03bf1525628e64fed1401` (release gates); `d3d44782682eb2031018e0bce6f9b56b1fc6de22` (runbooks).
- **Verification:** Updated branch files re-fetched; corrected section separators no longer contain literal escaped newline sequences.
- **Disposition:** RESOLVED — formatting only. Release-control semantics and operational runbook correctness remain subject to the existing substantive audit gates.

**Scope limitation:** This finding closes the two confirmed occurrences. A repository-wide escaped-newline scan has not yet been completed; do not infer that no other files contain this defect.


## 24. Deep-review evidence pass 4 — IAM, AI permissions, security and operational release controls

**Baseline source snapshot:** 842da3333ec5d3618e89fb57b01bc10d49d0d744. Six security/operations documents received a deeper review of authority, account/environment isolation, approval, incident and release semantics.

| File | Inspected extent | Positive consistency evidence | Remaining discrepancy / verification |
|---|---|---|---|
| docs/backend/IAM-AUTHORIZATION-AND-CONFIGURATION-SPECIFICATION.md | 64 lines; identity, RBAC+ABAC, scope binding, environment isolation, secrets, configuration lifecycle, emergency controls and tests | Deny-by-default; service-side reauthorization; separate DEMO/LIVE identities and secrets; no environment switching/fallback; mutations_enabled is insufficient authority; emergency suspension revokes Airbase grants only and preserves broker accounts. | No machine-readable authorization decision/grant schema artifact or execution evidence. Roles/permissions, revocation linearization, step-up and separation-of-duty rules require executable policy tests and security owner approval. |
| docs/ai/AI-TOOL-PERMISSION-MATRIX.md | 60 lines; agent capability matrix, grant schema, dispatch algorithm, revocation races and negative tests | All agent classes denied direct broker/order API, account disable/delete/close, LIVE activation, secret reads, risk-policy mutation and audit deletion. Agent outputs are proposal-only; revocation is checked at dispatch. | Matrix and grant schema are prose-only; machine-readable policy, decision logs, revocation race tests and tool gateway negative tests are not evidenced. |
| docs/security/THREAT-MODEL.md | 83 lines; objectives, assets, trust boundaries, threat scenarios, mandatory controls, verification and incident priority | Covers credential theft, environment confusion, agent escalation, strategy compromise, supply-chain compromise, insider misuse, exfiltration and recovery corruption; explicitly keeps broker account existence independent from Airbase suspension. | No stable threat/control IDs or owner/test crosswalk across all controls; no implementation/deployment-specific attack paths or executed penetration/red-team evidence. |
| docs/security/SUPPLY-CHAIN-RELEASE.md | 37 lines; build integrity, pipeline, unsafe Rust/FFI, assurance levels, incident and acceptance | Requires pinned actions/dependencies, SBOM, license/vulnerability/secret scans, artifact signing/provenance, FFI fuzz/leak/panic containment; explicitly forbids claiming assurance without exact evidence. | No actual SBOM, signing, provenance, Miri, FFI fuzz, vulnerability scan or restore-drill artifacts were supplied by this document. Legal/license review remains open. |
| docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md | 73 lines; release state machine, hard conditions, evidence package, G1–G11, staged activation, rollback, jurisdiction and operator workflow | Explicit state separation from PRODUCTION_APPROVED to OPERATOR_ACTIVATED; AI/UI/model cannot activate LIVE; operator approval binds exact account/environment/artifact/policy/scope; rollback preserves broker accounts and financial evidence. | Gate definitions are not linked to actual signed evidence artifacts/owners. Jurisdiction, broker eligibility, account type and operator-specific regulatory review remain open. Two Markdown escaped-newline defects were corrected under DOC-REG-045. |
| docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md | 82 lines; service operating contract, SLIs, incident lifecycle, broker disconnect, unknown submit, emergency suspension, stale data, credential compromise, audit/database failure, deployment failure and drills | Runbooks explicitly preserve local position/order visibility during broker outage, block new exposure on risk/OMS/audit failure, require broker reconciliation before resume and forbid broker-account deactivation. | Numeric SLO/RPO/RTO, per-service owner, command/version binding and tested drill evidence are incomplete. One escaped-newline defect was corrected under DOC-REG-045. |

### 24.1 Cross-document authority check

The inspected IAM, AI permission, threat-model, release-gate and runbook documents are mutually consistent on the key safety invariant: Airbase can restrict its own trading authorization and new exposure, but must not disable/delete/deactivate/close the broker DEMO or LIVE account. The release approval path separates production approval from operator activation. AI agents cannot grant LIVE, mutate risk policy or directly invoke broker operations.

This is specification-level consistency only. The policy engine, gateway, network egress, secrets provider, account boundary and emergency controls have not been demonstrated by implementation/test evidence.

**Deep-review status:** Six security/operations documents reviewed in depth. Implementation, penetration, supply-chain and operational drill evidence remain pending.


## 25. Deep-review pass 5 — additional cross-domain authority discrepancies

The following discrepancies were identified by comparing complete sections of the Capital Allocation, Risk Engine, Position Management, ITME, API and event contracts. No architecture correction is made here; each requires an explicit owner decision before reconciliation.

### DOC-REG-046 — Capital Allocation reservation versus Risk Authority reservation

- **Sources:** CAPITAL-ALLOCATION-SPECIFICATION.md lines 9–23; RISK-ENGINE-SPECIFICATION.md lines 9–23.
- **Observed:** Capital Allocation declares AllocationReservation as one of its domain contracts and describes allocation lifecycle buckets/reservation transfers. The same document explicitly says Risk Authority owns authorization and capacity reservation. Risk Engine separately declares RiskReservation and owns its lifecycle.
- **Discrepancy:** The documents do not explicitly define whether AllocationReservation represents a budget earmark/capacity envelope distinct from an exposure authorization reservation, or whether the two terms overlap.
- **Required owner decision:** Define distinct aggregate identity, lifecycle, ledger and invariant for allocation-budget commitment versus risk exposure reservation. Only Risk Authority may authorize exposure and reserve risk capacity. Allocation may allocate budget ceilings but must not independently grant order capacity.
- **Status:** OPEN — HIGH severity.

### DOC-REG-047 — Position lifecycle versus ITME position-state vocabulary

- **Sources:** POSITION-MANAGEMENT-SPECIFICATION.md lines 15–23; POSITION-MANAGEMENT-ITME-SPEC.md lines 145–167.
- **Observed:** Position Management defines PENDING_OPEN, OPEN_PARTIAL, OPEN, REDUCTION_PENDING, CLOSE_PENDING, FLAT_PENDING_CONFIRMATION and CLOSED_CONFIRMED. The ITME baseline defines OPEN_UNPROTECTED, OPEN_PROTECTED, PROTECTION_PENDING, PROTECTION_REJECTED, MANAGEMENT_PENDING, PARTIALLY_REDUCED, EXIT_PENDING, CLOSED and RECONCILIATION_REQUIRED as “Position states”.
- **Discrepancy:** Both documents appear to define state for the same position aggregate, but no explicit mapping or dimension split is provided. Some ITME states represent protection/management overlays rather than position lifecycle.
- **Required owner decision:** Decide one canonical Position lifecycle state machine and model protection/management as independent orthogonal state dimensions or explicitly mapped overlays. Define a single generated state vocabulary and event contract.
- **Status:** OPEN — CRITICAL state/aggregate authority.

### DOC-REG-048 — ITME API/event additions absent from canonical public API/event registries

- **Sources:** ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md lines 325–350; API-CONTRACTS.md lines 15–41 and 75–101; EVENT-CONTRACTS.md lines 65–109.
- **Observed:** ITME addendum proposes portfolio reallocation and capacity API routes and additional ITME event names (including position evaluation/protection changes). The canonical public API inventory does not list all proposed routes, and the canonical event catalogue does not list all proposed ITME event types.
- **Discrepancy:** An additive domain specification introduces interface/event candidates without a traceable canonical registry change or an explicit “proposal only/not exposed” status.
- **Required owner decision:** Reconcile every ITME route and event with API-CONTRACTS, EVENT-CONTRACTS and INTERFACE-BOUNDARY-REGISTRY. Decide public versus internal-only; assign IDs, schemas, producers/consumers, authorization and versioning. Do not treat addendum examples as enabled endpoints.
- **Status:** OPEN — HIGH contract governance.



## 26. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-proposed | 2026-12-25 | Created 142 first-pass records for the pinned baseline inventory and recorded initial discrepancy findings. |
| 0.2.0-proposed | 2026-12-25 | Clarified first-pass versus exhaustive review; added deep reviews for primary contracts, broker integration, security/operations and cross-domain state/authority discrepancies; recorded formatting fixes and evidence-based dispositions. |
| 0.3.0-proposed | 2026-12-25 | Added substantive core requirements/contract review pass 9 and findings DOC-REG-055/056; recorded 99.16% grouped traceability coverage for the 237 unique SRS requirement/NFR identifiers. |
| 0.3.1-proposed | 2026-12-25 | Re-reviewed DOC-REG-053 against exact OMS/API sources and closed it as a false positive; corrected the register's earlier incorrect assertion. |
| 0.4.0-proposed | 2026-12-25 | Added trading-contract/schema review pass 10, DOC-REG-057 and DOC-REG-058, and exact re-fetch verification of four formatting corrections. |
| 0.4.1-proposed | 2026-12-25 | Corrected the Capital Allocation illustrative schema_version to SemVer 1.0.0 and recorded resolved DOC-REG-059. |
| 0.4.2-proposed | 2026-12-25 | Extended DOC-REG-059 to the broker endpoint-map example and added DOC-REG-060 for missing pinned broker-source provenance. |
| 0.4.3-proposed | 2026-12-25 | Added independent NautilusTrader v2 RC11 and v1.231.0 source/test-source re-fetch evidence; execution remains explicitly not performed. |
| 0.4.4-proposed | 2026-12-25 | Added substantive AI/security review pass 12 and expanded DOC-REG-054 to cover role aliases as well as missing permission profiles. |
| 0.4.5-proposed | 2026-12-25 | Added frontend/backend review pass 13, clarified DOC-REG-020 UI state projection, and extended DOC-REG-059 to the UI command schema example. |
| 0.4.6-proposed | 2026-12-25 | Expanded DOC-REG-059 to 13 selected illustrative contract envelopes and corrected each to SemVer 1.0.0. |
| 0.4.7-proposed | 2026-12-25 | Added DOC-REG-061 for seven unregistered position-event mappings and clarified their proposed-only status in Notification Architecture. |
| 0.4.8-proposed | 2026-12-25 | Added exact-commit upstream NautilusTrader CI results and corrected the current AIR-NT-RE-002 register metadata to v2.0.0rc11. |
| 0.4.9-proposed | 2026-12-25 | Added quality/market/data/operations review pass 14 and resolved DOC-REG-062 formatting defects in two quality specifications. |
| 0.5.0-proposed | 2026-12-25 | Added architecture/governance review pass 15, corrected stale AIR-NT-COMPAT version metadata and expanded DOC-REG-006 with C4 boundary clarification. |


## 27. Additional Markdown formatting discrepancy — notification architecture

**DOC-REG-049 — Literal escaped newline in notification architecture**

- **Affected file:** docs/operations/NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md.
- **Baseline evidence:** Section 3 heading and its explanatory paragraph were joined by literal backslash-n characters rather than actual Markdown line breaks.
- **Correction commit:** 6106a35fff5f522f6d7cf9fa37d794226fb9adb6.
- **Verification:** Updated file was re-fetched from the PR branch; the section heading and paragraph now have actual line separation.
- **Disposition:** RESOLVED — formatting only. Notification event authority, taxonomy and generated schema remain under the substantive contract audit.

This is a fourth confirmed formatting correction. A complete repository-wide scan for additional escaped-newline defects remains pending.


## 28. Deep-review pass 6 — frontend command projection and notification API authority

### DOC-REG-050 — Notification API routes are absent from canonical public API inventory

- **Sources:** NOTIFICATION-API-AND-PREFERENCE-CONTRACTS.md lines 1–34; API-CONTRACTS.md lines 15–41 and 75–101.
- **Observed:** Notification API proposes public GET/POST/PUT routes for inbox listing/detail, acknowledgement, snooze, preferences, sound catalog/preview, streaming and deep-link resolution. API-CONTRACTS declares itself the sole public client REST inventory and does not list these routes.
- **Discrepancy:** The notification contract calls its paths “logical contracts” and defers deployment prefix/auth to an API gateway ADR, but does not explicitly classify every route as public, internal-only or future/proposed in the canonical API registry.
- **Required correction:** Reconcile every route with API-CONTRACTS and INTERFACE-BOUNDARY-REGISTRY. Add stable operation IDs, auth scopes, schemas, idempotency/concurrency semantics, versioning and generated OpenAPI; alternatively mark routes not exposed and remove any public-route implication.
- **Status:** OPEN — HIGH contract governance.

### Additional evidence for DOC-REG-020 — UI command state projection

- **Sources:** INTERACTION-RESPONSIVE-ACCESSIBILITY-SPEC.md lines 5–22; COMMAND-CENTER-AND-WORKSPACE-SPEC.md lines 161–178; API-CONTRACTS.md lines 75–101; ORDER-LIFECYCLE-STATE-MACHINES.md lines 50–146.
- **Observed:** Frontend interaction states use IDLE/VALIDATING/SUBMITTING/ACCEPTED/PENDING/CONFIRMED/REJECTED/UNKNOWN; the command-center spec also lists AUTHORIZED/DISPATCHED/BROKER_ACKNOWLEDGED/PARTIALLY_FILLED/FILLED/REJECTED/CANCELLED/UNKNOWN. The canonical API separates OMS Order state from EMS ExecutionAttempt diagnostics.
- **Disposition:** The frontend docs correctly state that 202 is not broker acknowledgement and acknowledgement is not fill, but no explicit total mapping from local command lifecycle to OMS and EMS aggregates is present. Extend DOC-REG-020; do not merge these vocabularies into a single order state machine.
- **Status:** OPEN — HIGH UX/contract consistency.



## 29. Deep-review pass 7 — AI governance, audit and model lifecycle

**Baseline source snapshot:** 842da3333ec5d3618e89fb57b01bc10d49f9fc. Ten AI documents were reviewed for authority boundaries, agent isolation, model lifecycle, audit provenance, API/message contracts, evaluation and safety.

| File | Inspected extent | Positive consistency evidence | Remaining discrepancy / verification |
|---|---|---|---|
| docs/ai/AI-GOVERNANCE.md | 74 lines; component authority, capability classes, lifecycle, trading boundaries, evaluation, privacy | Models produce proposals only; deterministic services own risk/reservations/orders/broker facts; prompts are not security boundaries; provider outage leaves deterministic operation available. | AI audit event taxonomy needs canonical registry mapping; acceptance remains unchecked and no runtime tool-gateway evidence exists. |
| docs/ai/AI-SYSTEM-ARCHITECTURE.md | 104 lines; trust boundaries, proposal flow, deployment, SLOs and failure modes | Explicit no broker credentials/routes, no DB write access to trading aggregates, no environment switch, no direct OMS/EMS; audit outage blocks consequential side effects. | Architecture remains target design; actual network/IAM isolation and failure tests absent. |
| docs/ai/AI-AGENT-SPECIFICATIONS.md | 89 lines; immutable manifests, roles, lifecycle, runtime isolation, delegation and continuity | Manifest digests, bounded capabilities, no implicit permission inheritance, untrusted output, separate strategy-code sandbox and no arbitrary shell/Python/SQL/browser/network access. | Manifest signature/attestation and sandbox enforcement not evidenced; environment scope examples are illustrative and need approved policy mapping. |
| docs/ai/AI-DECISION-AUDIT-SPECIFICATION.md | 52 lines; 20 required audit event types, envelope, provenance, integrity, reconstruction, retention | Separates source facts, model claims, tool authorization, side effects, broker facts and accounting postings; no hidden chain-of-thought; transactional outbox and append-only integrity. | Its 20 named event types (AI_TASK_ACCEPTED through EVALUATION_COMPLETED) are not individually represented in the 37-event canonical EVENT-CONTRACTS catalogue or separately versioned in the contract registry. Requires an explicit mapping/subtype registry. **DOC-REG-051**. |
| docs/ai/CONTEXT-AND-MEMORY-ARCHITECTURE.md | 74 lines; context snapshots, retrieval, ACL, memory, injection, privacy and retention | Permission filtering before retrieval/ranking; memory stores summaries/evidence rather than hidden reasoning; no secrets or risk grants; deletion/retention audited. | Context snapshot schema, ACL-before-ranking implementation and deletion propagation tests absent. |
| docs/ai/AI-SAFETY-CONTROLS.md | 59 lines; threat model, defense layers, hard prohibitions, trading guardrails, failure and human oversight | Explicitly prohibits raw broker API, risk override, account lifecycle mutation, LIVE activation and audit rewrite; emergency quarantine affects AI only. | No executed red-team, SSRF/egress, secret-canary, grant-revocation or existing-position observation drills. |
| docs/ai/MODEL-INTEGRATION-SPECIFICATION.md | 48 lines; model registry, adapter, routing, data protection, lifecycle and reproducibility | Requires immutable revision where available, provider data terms, pre-approved fallback, bounded retries, no permission inheritance and reproducibility class. | Model lifecycle state sequence differs from the evaluation procedure sequence; an explicit state/gate crosswalk is needed. |
| docs/ai/MODEL-EVALUATION-PROCEDURES.md | 55 lines; evaluation stages, dataset governance, metrics, trading-domain tests, red-team, shadow/canary, report | Temporal leakage controls, task-specific metrics, no reward leakage, independent reviewer, human approval and no authority grant from evaluation. | Evaluation sequence PROPOSED→DATA_AND_THREAT_REVIEW→OFFLINE_EVALUATION→RED_TEAM→SHADOW→CANARY→APPROVED_SCOPE differs from model registry lifecycle sequence. Clarify whether these are separate state machines and define guarded mapping. **DOC-REG-052**. |
| docs/ai/INFERENCE-API-CONTRACTS.md | 62 lines; API surface, task request/response, errors, idempotency, security | No order submission/risk-policy/account lifecycle/LIVE endpoints; idempotency binds principal/endpoint/request digest; task cancellation/deadline persisted. | Routes are proposed and OpenAPI generation pending; reconcile with canonical API and AI service route registry. |
| docs/ai/AGENT-COMMUNICATION-CONTRACTS.md | 63 lines; envelope, message families, delivery/order, schema evolution, trust and failures | At-least-once delivery, dedupe, partition ordering, replay without side effects, ACL validation, bounded retries and dead-letter quarantine. | Message schemas and producer/consumer registrations remain prose-only; distinguish agent messages from canonical domain events and register schemas. |

### 29.1 AI-specific cross-record findings

**DOC-REG-051 — AI audit event registry gap (High):** AI Decision Audit defines 20 named event types. Canonical EVENT-CONTRACTS has a single audit/evidence event family entry and 37 event catalogue IDs, while CONTRACT-REGISTRY does not explicitly list the AI-specific audit event family. Decide whether these are subtypes of AIR-EVT-AUD-001 or separately versioned internal audit events. Bind payload schemas, producers, retention classes and reconstruction queries.

**DOC-REG-052 — Model lifecycle versus evaluation state mismatch (High):** Model Integration and Model Evaluation define different state sequences and ordering of approval/shadow/canary/active. Confirm separate registry lifecycle and promotion-evaluation state machines, or align them. Provide explicit transition guards, owner approvals and tests.

**Deep-review status:** Ten AI documents received a deeper authority/contract review. No AI service, policy engine, inference provider, agent sandbox, memory store or audit pipeline was implemented or tested by this review.


## 30. Deep-review pass 8 — backend services, persistence and streaming boundaries

**Baseline source snapshot:** 842da3333ec5d3618e89fb57b01bc10d49f9fc. Four backend contracts were reviewed in depth.

| File | Inspected extent | Positive consistency evidence | Remaining discrepancy / verification |
|---|---|---|---|
| docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md | 69 lines; decomposition policy, 24-service catalogue, module architecture, critical commands, health/lifecycle and failure taxonomy | Stable service IDs and ownership; modular-core-first; Risk Authority sole reservation/authorization; OMS/EMS separate; broker adapter private; process liveness explicitly distinct from trading permission; graceful shutdown cannot close broker positions. | Service registry parity and deployment topology not demonstrated; service IDs, contracts, SLOs and runbooks require machine-readable registry/owner evidence. |
| docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md | 140 lines; store authority, global conventions, logical entities, illustrative DDL, transaction rules and migration ownership | Clearly derivative of SCHEMA-SPECIFICATION; broker is external financial authority; cache is not sole risk/order/fill/audit authority; immutable broker facts, outbox/inbox, risk reservation, OMS/EMS and ledger entities separated. | DDL explicitly incomplete/non-deployable; physical migration root absent; full FKs/RLS/indexes/ledger and restore/concurrency tests pending. |
| docs/backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md | 59 lines; private BrokerPort, auth envelope, outcome semantics, ambiguous submit, quotas, internal messages, capabilities and security | EMS-only broker mutation; read/discovery separated; no broker-account lifecycle methods; ACCEPTED is acknowledgement, UNKNOWN is ambiguous; no blind retry; events registered and command envelope separate. | Official Capital.com details remain unverified; complete BrokerPort operation schema and signed authorization contract tests absent. |
| docs/backend/WEBSOCKET-AND-STREAMING-SPECIFICATION.md | 54 lines; stream lifecycle, frame envelope, client messages, topics, replay/backpressure, security and acceptance | WebSocket is read/update only, not command authorization; durable REST/event sources remain authority; scope derived server-side; best-effort delivery requires snapshot+cursor replay; critical events cannot be silently dropped. | Initial DOC-REG-053 concern rechecked against the exact pinned OMS state table and API vocabulary; EXECUTION_PENDING is canonical and the example transition is allowed. Closed as a false positive; full WebSocket schema/contract validation remains pending. |

### DOC-REG-053 — WebSocket example OMS state (re-review disposition)

- **Sources:** WEBSOCKET-AND-STREAMING-SPECIFICATION.md lines 13–34; ORDER-LIFECYCLE-STATE-MACHINES.md lines 50–112; API-CONTRACTS.md lines 75–101.
- **Original assertion:** The example's `EXECUTION_PENDING` state was reported as absent from the canonical OMS vocabulary.
- **Re-verification:** The exact pinned OMS state table explicitly defines `EXECUTION_PENDING` (state-machine line 61), and its allowed-transition table explicitly permits `EXECUTION_PENDING → WORKING` (line 91). API-CONTRACTS also lists `EXECUTION_PENDING` as an OMS Order state. The WebSocket example therefore uses a canonical state and legal transition.
- **Disposition:** RESOLVED — false positive; no source correction is required for this state pair. This does not validate the complete WebSocket payload against a machine-readable schema; that broader contract check remains pending.



## 31. AI role-to-permission matrix coverage discrepancy

**DOC-REG-054 — Agent inventory roles are not fully mapped to tool-permission matrix**

- **Sources:** AI-AGENT-SPECIFICATIONS.md lines 36–49; AI-TOOL-PERMISSION-MATRIX.md lines 11–31; AI-GOVERNANCE.md lines 23–32.
- **Observed:** Agent specification defines ten standard roles: Market Intelligence, Strategy Research, Strategy Assistant, Risk Explainer, Position Analyst, Portfolio Analyst, Execution Analyst, Operations Assistant, Engineering Agent and Supervisor/Orchestrator. The tool-permission matrix defines six columns: Market analyst, Strategy assistant, Risk explainer, Position analyst, Ops assistant and Engineering agent.
- **Discrepancy:** Strategy Research, Portfolio Analyst, Execution Analyst and Supervisor/Orchestrator have no explicit matrix column or mapping to a permission class. The near-name pairs Market Intelligence / Market analyst and Operations Assistant / Ops assistant also lack stable role IDs or an explicit alias mapping. Deny-by-default prevents implicit access, but the intended approved capabilities and tool denials for these roles are not explicit.
- **Required correction:** Add a one-to-one immutable role-ID mapping from agent manifest to permission profile, including explicit aliases for the two near-name pairs. For every omitted role, explicitly state either DENY_ALL/no tool access or its scoped capabilities and prohibited operations. Validate the mapping against the Tool Gateway's machine-readable policy registry.
- **Status:** OPEN — HIGH security governance.



## 32. Deep-review pass 9 — core requirements, architecture, API, event, schema and governance

**Pinned baseline:** `842da3333ec5d3618e89fb57b01bc10d49d0d744`. Ten core artifacts and seven supporting control artifacts received substantive content review. Exact source SHAs, static checks and scope limitations are recorded in [AIR-DOC-AUDIT-006](AIR-DOC-AUDIT-006-CORE-REQUIREMENTS-AND-CONTRACT-REVIEW.md).

### DOC-REG-055 — Conflicting risk authorization latency budgets

- **Sources:** SRS lines 97 and 218; ARCHITECTURE-IMPLEMENTATION-BASELINE.md line 293; PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md lines 58 and 70.
- **Observed:** SRS NFR-LAT-001 and the architecture implementation baseline / PERF-SLO-005 specify risk decision p99 ≤20 ms. SRS NFR-ARCH-009 instead specifies p99 ≤50 ms. Performance specification explicitly instructs reconciliation.
- **Required correction:** Requirements, Architecture and Performance owners must determine whether these are the same boundary. If identical, normalize NFR-ARCH-009 to ≤20 ms and reference NFR-LAT-001/PERF-SLO-005. If distinct, define separate start/end events and rationale. All values remain provisional until benchmarked.
- **Status:** OPEN — HIGH requirement consistency; owner decision and benchmark evidence pending.

### DOC-REG-056 — UX workstation requirements absent from traceability matrices

- **Sources:** SRS lines 114–115; COMMAND-CENTER-AND-WORKSPACE-SPEC.md Section 4; TRACEABILITY.md; SEVEN-DOMAIN-TRACEABILITY.md.
- **Observed:** REQ-UX-020 defines 20 workstation modules and REQ-UX-021 defines validated trading/monitoring presets. The Command Center specification enumerates the 20 modules. Neither inspected traceability matrix contains an explicit mapping for REQ-UX-020 or REQ-UX-021.
- **Required correction:** Add individual mappings for module registry/navigation/read-model/accessibility/E2E coverage and for preset ownership, validation, and negative tests proving presets cannot mutate permissions, risk policy, account/environment scope or LIVE authorization.
- **Status:** OPEN — MEDIUM traceability; Frontend, Command & Control and Risk owner mapping pending.

### Static review summary

- 237 unique requirement/NFR identifiers were found in the pinned SRS.
- After expanding explicit numeric ranges and abbreviated comma/range notation, 235/237 (99.16%) are represented in the two traceability matrices; the only uncovered identifiers are REQ-UX-020 and REQ-UX-021.
- API-CONTRACTS contains 19 public route rows; no duplicate method/path pairs or missing corresponding entries in INTERFACE-BOUNDARY-REGISTRY were detected.
- EVENT-CONTRACTS contains 37 unique catalogue IDs; no duplicate contract IDs were detected.
- SCHEMA-SPECIFICATION contains 19 unique logical entity rows in the inspected table.
- The canonical physical migration root is absent and is correctly declared pending.
- No test, build, benchmark, broker DEMO run or repository validation script execution is claimed.

**Deep-review status:** This pass is substantive content review for the scoped artifacts only. It does not complete the remaining baseline-document audit or close either finding.


## 33. Deep-review pass 10 — trading contracts, accounting schema and imported-document quality

This pass reviewed the canonical OMS/EMS state machine, Position Management/ITME, Portfolio Accounting, Risk Engine, Capital Allocation, Broker Abstraction/Capital.com integration, broker execution/position synchronization and real-capital release gates. Supporting schema, event, WebSocket and documentation artifacts were cross-checked. Detailed evidence and exact blob SHAs are in [AIR-DOC-AUDIT-006](AIR-DOC-AUDIT-006-CORE-REQUIREMENTS-AND-CONTRACT-REVIEW.md).

### DOC-REG-057 — Portfolio Accounting references ledger entities absent from canonical schema

- **Sources:** PORTFOLIO-ACCOUNTING.md line 63; SCHEMA-SPECIFICATION.md complete text; DATABASE-AND-DATA-MODEL-SPECIFICATION.md line 37.
- **Observed:** Portfolio Accounting stated that `ledger_account`, `ledger_transaction` and `ledger_entry` are defined in SCHEMA-SPECIFICATION. The complete canonical schema document contains no such entities. The backend database guide has only a derivative illustrative row and cannot override the canonical schema.
- **Correction applied:** Portfolio Accounting v1.1.3-proposed now states that these entities are required but absent from the canonical schema and require an owner-approved schema addition before implementation. No schema entities or migrations were fabricated.
- **Required closure:** Data and Accounting owners approve entity definitions, keys, currency balancing constraints, immutability/correction semantics, ownership and migration mapping; update canonical schema and dependents; run accounting golden fixtures and migration validation when implemented.
- **Status:** OPEN — HIGH financial data-model completeness.

### DOC-REG-058 — Escaped-newline defects reintroduced by selected imports

- **Sources:** Notification Architecture, Operations Runbooks, Release Gates and Portfolio Accounting on the canonical branch after PR #20 candidate import.
- **Observed:** Each file contained one literal `\\n\\n` sequence joining a Markdown heading and body; these were not actual line breaks.
- **Correction:** Replaced all four sequences with actual blank-line separation and updated document versions/change histories. Corrected versions: Notification Architecture 1.1.1-proposed; Operations Runbooks 1.0.1-proposed; Release Gates 1.0.1-proposed; Portfolio Accounting 1.1.3-proposed.
- **Verification:** All four files were re-fetched from the canonical branch; each had zero literal backslash-n sequences.
- **Status:** RESOLVED — formatting only. Repository-wide scan for any further occurrences remains pending.

### DOC-REG-053 — Corrected false-positive disposition

Re-verification confirmed that `EXECUTION_PENDING` is a canonical OMS state and `EXECUTION_PENDING → WORKING` is an allowed transition. The WebSocket example is valid for this state pair. DOC-REG-053 is closed as a false positive; no source change to the state pair was required. Full machine-readable WebSocket payload validation remains pending.

**Deep-review status:** This pass records source-level document checks only. No broker DEMO, runtime, build, accounting golden fixture, migration or release gate was executed.

| Register metric after pass 10 | Count |
|---|---:|
| Row-level discrepancy records | 58 |
| Limited-scope resolved (includes false-positive closure and formatting corrections) | 6 |
| Partially resolved | 1 |
| Open | 51 |



## 34. Contract-example correction — Capital Allocation schema version

### DOC-REG-059 — Illustrative command envelope used non-SemVer schema version

- **Sources:** Capital Allocation; Capital.com API Endpoint Map; Frontend State Management; Backtesting Architecture; Execution Analytics; Intelligent Trade Management; Performance Attribution; Signal Processing; Simulation; Strategy Validation; Trade Intent; Strategy SDK; and Notification API/Preference contracts. Canonical version policy is in DOCUMENTATION-GOVERNANCE and EVENT-CONTRACTS.
- **Observed:** Thirteen selected illustrative contract envelopes used the non-SemVer string `"1.0"` in `schema_version` or `schemaVersion`; peer Risk/OMS/EMS contracts and the canonical versioning policy use `1.0.0`.
- **Correction:** All thirteen affected documents were advanced to v1.0.1-proposed and their illustrative fields now use the string `1.0.0`; each records the correction in change history. The full list is recorded in AIR-DOC-AUDIT-006 section 14.
- **Verification:** Corrected file re-fetched from canonical branch; exact value confirmed.
- **Status:** RESOLVED — illustrative contract example only; no runtime schema or implementation changed.

**Current register metric after DOC-REG-059:** 59 row-level records; seven limited-scope resolved; one partially resolved; 51 open. The open count is unchanged because DOC-REG-059 is a resolved correction.


## 35. Broker specification provenance and verification gap

### DOC-REG-060 — Broker-specific endpoint, quota and session facts lack exact pinned source evidence

- **Sources:** CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md; CAPITAL-COM-AUTHENTICATION-SESSION-SPEC.md; CAPITAL-COM-ERROR-RATE-LIMIT-RECOVERY-SPEC.md; BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md; CAPITAL-COM-CAPABILITY-MATRIX.md.
- **Observed:** Endpoint/mutation mappings, the 10-minute idle-session statement, endpoint quotas, WebSocket/OHLC subscription limits and session/close-code behavior are presented as documentation snapshots. The source register provides public documentation URLs and a review date, but not an exact official API revision/retrieval fingerprint and per-claim endpoint/account/environment evidence.
- **Correction applied:** The endpoint map, authentication and error/rate-limit documents now explicitly label broker-specific facts `VERIFY_AGAINST_BROKER_SPEC`. They state that snapshots do not authorize production throttle settings or broker mutations.
- **Required closure:** Pin source URL and exact revision/retrieval fingerprint/date; map every claim to endpoint and account/environment/instrument scope; retain sanitized fixture digests, reviewer and controlled DEMO test run; verify account/region eligibility.
- **Status:** OPEN — HIGH broker contract provenance and operational safety.

**Current register metric after DOC-REG-060:** 60 row-level records; seven limited-scope resolved; one partially resolved; 52 open.


## 36. Pinned NautilusTrader source/test-source re-fetch — pass 11

AIR-NT-RE-002 and AIR-NT-RE-003 were extended with independent pinned-source re-fetch records. The RC11 report now records exact blob SHA and inspected assertions for ten additional upstream source/test files, including execution-algorithm risk routing, TWAP precision/sizing, Python callback guards, event-store durability/backpressure, verifier corruption detection, sealed-run replay, backtest callback panic isolation, reconciliation and RiskEngine source. The v1.231.0 report records the exact enqueuer and live execution/risk test blobs, with the producer-task cancellation gap explicitly bounded to inspected source/test evidence.

**Verification boundary:** Exact Git blob identities were re-fetched and selected test assertions were inspected. Upstream GitHub Actions at the exact pinned commits subsequently reported successful build/test/security jobs (RC11 runs 49192654128/53940/54058; v1.231.0 runs 30745762719/62716/62756/62725). The Airbase audit did not execute local tests, targeted queue-saturation tests or Airbase differential tests. Both tags remain unsigned/unverified; v2.0.0rc11 is a prerelease and v1.231.0 is a historical comparison. Upstream CI success does not establish Airbase compatibility or dependency approval.

**Open source-review work remains:** Full coverage of every pinned subsystem/test, final stable release/provenance review, test execution in an authorized research environment, Airbase differential-test design/implementation, license/security review and owner disposition.



## 37. Deep-review pass 12 — AI governance, role permissions, audit and supply-chain controls

Ten AI/security artifacts received substantive review. Exact current branch blob SHAs:

| Artifact | Blob SHA | Review result |
|---|---|---|
| `docs/ai/AI-AGENT-SPECIFICATIONS.md` | `5fd320abcfd16fea8e011ef934bc0b30e23b9f4c` | Ten roles, immutable manifests, lifecycle, sandboxing and delegation; role-to-permission mapping gap remains DOC-REG-054 |
| `docs/ai/AI-TOOL-PERMISSION-MATRIX.md` | `5fc72207eb94390e032c733407cbba558d9b65ae` | Tool Gateway is sole enforcement point; direct broker/order, account lifecycle, LIVE activation and audit rewrite are denied |
| `docs/ai/AI-DECISION-AUDIT-SPECIFICATION.md` | `ad62e745aa0604e07f0e3868dde4b5639272b9c3` | Twenty named AI audit event types; registry/schema mapping remains DOC-REG-051 |
| `docs/ai/AI-GOVERNANCE.md` | `4a68fa2019831d88ab966203f716f66c1e2bf29b` | Deterministic authority boundaries, capability classes, lifecycle and provider/privacy controls |
| `docs/ai/AI-SAFETY-CONTROLS.md` | `9286d8122fd906933dae66503e5bf01df40af2e4` | Threat controls, prompt/tool safety, data and environment isolation |
| `docs/ai/AI-SYSTEM-ARCHITECTURE.md` | `8c5b4046296e66ab6bc619230ecd89897b4cf37c` | Gateway/orchestrator/context/inference/tool/audit/evaluation separation and failure behavior |
| `docs/ai/MODEL-INTEGRATION-SPECIFICATION.md` | `4b7e22bddd82502f07fc685f295a86a9aeb360d8` | Provider-neutral model registry, data classification, routing and reproducibility |
| `docs/ai/MODEL-EVALUATION-PROCEDURES.md` | `bd15a27d483fc687184ac464e6a2b17827f4417b` | Offline/red-team/shadow/canary gates, holdout and trading-domain evaluation |
| `docs/security/THREAT-MODEL.md` | `7a8b577b198255666d129a119aafeaaa9d815ef5` | Threat assets, trust boundaries, hostile input, egress and authorization tests |
| `docs/security/SUPPLY-CHAIN-RELEASE.md` | `51912bec6cfcb133fe6ac779fb076c0715ed2d9c` | Build pinning, SBOM/provenance/signing and evidence maturity boundaries |

**Cross-document conclusions:**
- AI components are advisory/proposal-only. Risk Authority, OMS/EMS, broker adapter, reconciliation and accounting retain deterministic authority.
- Agent prompts and model refusals are not security controls; tool authorization is enforced by the server-side Tool Gateway.
- Agent workers have no broker credentials, broker network route or trading-aggregate write path.
- Provider/model/prompt/tool/data changes trigger re-evaluation; model owners cannot self-approve promotion.
- AI audit unavailability blocks consequential tool side effects; hidden chain-of-thought is not an audit requirement.
- Model lifecycle and agent lifecycle are not yet mapped to one canonical state vocabulary (DOC-REG-052); AI audit event names are not yet mapped to canonical event IDs/schemas (DOC-REG-051).
- Four agent roles lack permission-profile mapping, and two near-name pairs lack explicit stable alias mapping (expanded DOC-REG-054).

No implementation, penetration test, prompt-injection test, provider review, supply-chain attestation, SBOM, signature verification or CI run was executed in this documentation pass. These controls remain proposed/unverified until exact implementation and evidence exist.


## 38. Deep-review pass 13 — frontend, backend, state projection and IAM contracts

Ten UI/backend artifacts received substantive review. The current branch versions and source identities are recorded below.

| Artifact | Blob SHA | Review focus |
|---|---|---|
| `docs/frontend/STATE-MANAGEMENT-AND-UI-BACKEND-CONTRACTS.md` | `c50b7bba552d439d90c0fdf510c204ae3c807513` | Frontend state ownership, command envelope, 202/unknown semantics, event replay and canonical OMS/EMS projection |
| `docs/frontend/SCREEN-SPECIFICATIONS.md` | `c6eeeb99e721d24a8738a37e7419a2f917c9349a` | Screen state taxonomy, actions, permission and freshness requirements |
| `docs/frontend/COMMAND-CENTER-AND-WORKSPACE-SPEC.md` | `6d6e2eb585cbcb196821840ae72ed77105212825` | 20 modules, five workspace presets, command confirmation and LIVE activation UX |
| `docs/frontend/UI-ARCHITECTURE.md` | `1fbf5dd2f21eb06e89c657e635a06b8ea04d4e40` | Concise 20-screen inventory and five preset summary; explicitly derivative of detailed workspace spec |
| `docs/backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md` | `a6a898cecec2ac1efa5deddc196a890b1c4ea097` | REST/gRPC/event/WebSocket protocol selection and command envelope |
| `docs/backend/WEBSOCKET-AND-STREAMING-SPECIFICATION.md` | `97bc8d791e17577816130e50404369fb8a963f5a` | Read-only stream semantics, scope, replay/backpressure and event-state example |
| `docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md` | `7a7144d010a7964950c1ed24506af303f91f06ee` | 24-service ownership catalogue and forbidden authority boundaries |
| `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` | `91f7a988e8d592927e3a88364f64a7d85ae73d35` | Derivative DDL, logical entity overview, store authority and migration status |
| `docs/backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md` | `db1153d86084c46ca568a24de3d70abbdeb9a99d` | Adapter-private BrokerPort, EMS mutation boundary, ambiguous outcomes and capability evidence |
| `docs/backend/IAM-AUTHORIZATION-AND-CONFIGURATION-SPECIFICATION.md` | `4dce26d3d4b84162d858c9dcf53003856617d87a` | RBAC/ABAC, environment/account binding, immutable config, emergency suspension and no account lifecycle operations |

### DOC-REG-020 — Frontend command and order-state projection

**Re-review evidence:** The canonical OMS state machine defines the authoritative OMS labels and separately defines EMS diagnostic states. The State Management specification explicitly requires server-projected OMS state and separately authorized EMS diagnostics. The Command Center initially listed `PENDING`, `AUTHORIZED`, `DISPATCHED`, `BROKER_ACKNOWLEDGED`, fill and terminal labels in one sequence, which could be misread as one order state machine.

**Correction applied:** Command Center v1.0.1-proposed now separates command-processing labels from canonical OMS state and EMS attempt diagnostics, and explicitly states that broker acknowledgement is not a working order or fill. State Management v1.0.1-proposed also aligns its illustrative `schemaVersion` to SemVer `1.0.0`.

**Status:** PARTIAL — wording is clarified, but the full UI route/action/state mapping, generated client contract and consumer-driven tests remain pending. DOC-REG-020 remains open.

### DOC-REG-059 — SemVer consistency scope extended

The Frontend State Management illustrative envelope was also found to use `"schemaVersion": "1.0"`. It was corrected to `"schemaVersion": "1.0.0"` in v1.0.1-proposed. DOC-REG-059 now covers three examples: Capital Allocation, Capital.com API Endpoint Map and Frontend State Management. All three corrected files were re-fetched; no runtime contract was changed.

**Pass 13 conclusion:** The reviewed UI/backend artifacts consistently preserve server-side authorization, broker-account lifecycle immutability, OMS/EMS separation and unknown-outcome handling. No new row-level finding was opened in this pass. The register remains at 60 records: seven limited-scope resolved, one partially resolved and 52 open.


## 39. DOC-REG-059 scope expansion — 13 illustrative contract examples

The SemVer example correction was extended after scanning the selected quant, frontend, broker and notification contracts. Thirteen illustrative envelopes now use `1.0.0` rather than `1.0`: Capital Allocation; Capital.com API Endpoint Map; Frontend State Management; Backtesting Architecture; Execution Analytics; Intelligent Trade Management; Performance Attribution; Signal Processing; Simulation; Strategy Validation; Trade Intent; Strategy SDK; and Notification API/Preference contracts. Each affected document was advanced to v1.0.1-proposed, corrected, and re-fetched. This is a scoped set of examples, not a claim that every repository document has been scanned. DOC-REG-059 remains RESOLVED for these examples; repository-wide schema-version validation remains pending.


## 40. Notification position-event registry gap

### DOC-REG-061 — Seven position event mappings are absent from canonical EVENT-CONTRACTS

- **Sources:** NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md lines 14, 160–167; EVENT-CONTRACTS.md complete catalogue.
- **Observed:** Notification Architecture states that source event type and schema version MUST be registered in EVENT-CONTRACTS and that it does not define a competing domain event catalogue. Its table lists AIR-EVT-POS-001 through AIR-EVT-POS-008. The canonical event contract contains AIR-EVT-POS-001 / `position.reconciled`, but does not contain AIR-EVT-POS-002 through AIR-EVT-POS-008 or their seven source event types.
- **Correction applied:** Notification Architecture v1.1.2-proposed now explicitly labels POS-002..008 as proposed notification mappings only, not approved source contracts or assumed emitted events. Only POS-001 is identified as currently registered.
- **Required closure:** Position and Event Platform owners define/approve stable IDs, event schemas, producer/consumer ownership, payload/version policy and compatibility tests; register all approved source contracts in EVENT-CONTRACTS; verify notification consumers only accept registered types.
- **Status:** OPEN — HIGH event contract consistency.

**Current register metric after DOC-REG-061:** 61 row-level records; seven limited-scope resolved; one partially resolved; 53 open.


## 41. Deep-review pass 14 — quality, market-data, instrument and operations contracts

Ten quality/data/market/operations artifacts received substantive review. Exact source blob SHAs:

| Artifact | Blob SHA | Review result |
|---|---|---|
| `docs/quality/VALIDATION-STRATEGY.md` | `8bfa0680105daf26fa1305fc3fc2b978468eb094` | Verification layers, financial safety, broker DEMO, quantitative validation, release gates and failure-injection matrix; no executed evidence inferred |
| `docs/quality/BROKER-TESTING-DEPLOYMENT-SPEC.md` | `372db30e96baf6d6291302f3b0453653cf51cf12` | DEMO/LIVE isolation, immutable environment, BrokerPort/OMS/EMS, test ladder, operator authorization and evidence dossier; broker claims remain source-bound |
| `docs/quality/DETERMINISTIC-SIMULATION.md` | `7b724f97f63a034465bc92aeb1d15a65326caadf` | Deterministic seed/scheduler/clock, financial race/failure scenarios and CI tiers |
| `docs/quality/PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md` | `ef5fea59a369d92083ea86897d83fc951ed7009c` | Stage measurement boundaries, provisional SLOs, workload methodology, backpressure, degradation and broker-aware limits |
| `docs/markets/ADVANCED-CHARTING-ANALYTICS-SPEC.md` | `4cca3e6f98387999bb01d3d74865062fa75e9a46` | Analytics/read-model boundary, provenance, freshness and display semantics |
| `docs/markets/DATA-CATALOG.md` | `ec390915f7dac6e0eb526f520612fa5b17a3e963` | Dataset lineage, units, quote/volume semantics, corrections, completeness and licensing |
| `docs/markets/INSTRUMENT-MODEL.md` | `8625d3844777ba0e0216d385d6c41bed8937a608` | Canonical identity vs broker mapping; unknown economics/capabilities are unsupported, not guessed |
| `docs/data/DATA-ARCHITECTURE.md` | `9751a7718d23e66c22e1efc33f9679b140461458` | Broker facts vs projections, event/outbox, ledger and cache authority; explicitly derivative of SCHEMA-SPECIFICATION |
| `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md` | `9a3283de4102058f66c8c53b64bbcfcdfca2e5eb` | Independent G0–G11 gates, operator-only LIVE activation, account preservation and rollback boundaries |
| `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md` | `e4aa2564a10e26751d574bf00d99a1f4ce4cc8ad` | Broker outage, ambiguous submit, risk suspension, stale data, credential compromise, DB/audit failure and rollback runbooks |

**Positive consistency:** These documents consistently preserve broker-account existence/configuration, separate Airbase trading authorization from broker account lifecycle, prohibit blind retry after ambiguous submit, require broker-confirmed facts for fills/positions, distinguish analytical projections from financial truth, and require explicit operator LIVE authorization after independent approvals.

### DOC-REG-062 — Escaped-newline formatting defects in quality specifications

- **Sources:** VALIDATION-STRATEGY.md section 4 heading and DETERMINISTIC-SIMULATION.md Financial Scenarios heading.
- **Observed:** Each file contained a literal `\\n\\n` sequence inside a Markdown heading line; the section title and body were not separated by actual Markdown newlines.
- **Correction:** Validation Strategy advanced to v1.2.1-proposed and Deterministic Simulation to v1.1.1-detailed-design; both sequences were replaced with actual blank lines and change history was added.
- **Verification:** Both corrected files were re-fetched; each contained zero literal backslash-n sequences.
- **Status:** RESOLVED — formatting only. Repository-wide escaped-newline scan remains pending.

**Pass 14 conclusion:** No new trading-authority or broker-account lifecycle contradiction was found in this scoped set. Numeric performance targets remain provisional; no benchmark, broker DEMO, restore drill, fault-injection test, or production release gate was executed. Current register: 62 records; eight limited-scope resolved; one partial; 53 open.


## 42. Deep-review pass 15 — architecture, governance and registry consistency

Ten architecture/governance artifacts received substantive review. Exact source blob SHAs:

| Artifact | Blob SHA | Review result |
|---|---|---|
| `docs/architecture/AUTONOMOUS-OPERATIONS-SPEC.md` | `71d372991bd5bb400ee367b88345b8dda483dc75` | Seven-domain authority flow, mission lifecycle, fleet, intent gateway, capital allocation and failure behavior |
| `docs/architecture/C4.md` | `8687328717bc2aaba9f60417c604f9d3146f8dda` | Context/container/sequence/deployment/trust-boundary target diagrams; explicitly not deployment evidence |
| `docs/architecture/COMPONENT-SPECS.md` | `cb68b3665ee5893bf43ba270fe30ccd6a1745aec` | Single write-owner rules and 36 event names across component responsibilities |
| `docs/architecture/DEPLOYMENT-AND-ENVIRONMENTS.md` | `6a6e157482a03bbe9282fdcff2f94777fc5f91e8` | Research/replay/simulation/DEMO/LIVE trust domains, immutable environment and operator-gated promotion |
| `docs/architecture/REPOSITORY-STRUCTURE.md` | `496d0597a164f44e601b44b18eacc459fbd9d500` | Proposed monorepo package boundaries and incremental modular-core layout |
| `docs/governance/CLAIMS-AND-PROVENANCE.md` | `c6162c377d054c61351a350e35d778501ecc70ce` | Product claims, source provenance, evidence classes and release/publication boundary |
| `docs/governance/CONTRACT-REGISTRY.md` | `c91f07248ecebc4bc28db5e5830e978926cd2031` | Canonical API/event/schema/state-machine authorities and machine-readable registry requirements |
| `docs/governance/DOCUMENTATION-CONSISTENCY-REVIEW-2026-12-24.md` | `fb813dab9371bed877d6bb1971174912df56039f` | Historical discrepancy baseline; superseded only where later pinned audit evidence explicitly corrects it |
| `docs/governance/GLOSSARY.md` | `64d204d483ba03de01a8b7720ad1d425f870557f` | Canonical terms for risk, broker facts, order, fill, position projection and emergency suspension |
| `docs/governance/INTERFACE-BOUNDARY-REGISTRY.md` | `49efd14005b9a6836e14a9e1e7e18dc104f83a44` | Eight surface classifications, 19 public route families/operations and trust boundaries |

### Static cross-checks

- The 36 event names listed in COMPONENT-SPECS all appear in EVENT-CONTRACTS.
- The 19 public API route entries remain present in INTERFACE-BOUNDARY-REGISTRY.
- Autonomous Operations and Deployment specifications consistently preserve Risk Authority, OMS/EMS, adapter-private BrokerPort, separate DEMO/LIVE identities and broker-account lifecycle immutability.
- C4 is explicitly target-state, not deployed topology. Its container view groups “OMS and Position / ITME” in one box, while Component Specs defines separate OMS, Position Management and ITME ownership. This is recorded under DOC-REG-006 as a diagram-boundary clarification: identify them as separate modules within the modular core or explain the deliberate deployment grouping; do not imply a shared authority.
- The current AIR-NT-COMPAT-001 header and revision history both record `0.4.0-rc11-source-verified`; the earlier inventory row describing a 0.1.0/0.2.0 mismatch was stale and has been corrected. No Airbase conformance test is claimed as passed.

**Pass 15 conclusion:** No new row-level discrepancy was opened. Current discrepancy register remains 62 records: eight limited-scope resolved, one partially resolved and 53 open. Owner review, C4 clarification, full traceability, implementation and exact-head CI remain pending.
