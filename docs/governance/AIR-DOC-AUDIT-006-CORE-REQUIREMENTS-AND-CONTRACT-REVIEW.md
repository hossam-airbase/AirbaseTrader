# AIR-DOC-AUDIT-006 — Core Requirements and Contract Review

**Document ID:** AIR-DOC-AUDIT-006  
**Version:** 1.0.0-proposed  
**Status:** Substantive review recorded for the scoped core artifacts; two findings remain open; owner disposition, broader audit and runtime evidence pending  
**Owner:** Engineering Governance / Requirements / Architecture / API / Event / Data owners (approval pending)  
**Repository:** `hossam-airbase/AirbaseTrader`  
**Baseline snapshot:** `842da3333ec5d3618e89fb57b01bc10d49d0d744`  
**Canonical integration branch:** `docs/airbase-canonical-integration-2026-12-25`  
**Review type:** Pinned-source content review and cross-document static comparison  
**Authority:** Audit evidence only; this document does not approve requirements, architecture, contracts or implementation.

## 1. Scope and method

This pass reviewed ten core artifacts in full or by their complete retrieved text and inspected the relevant sections of seven supporting governance/contract artifacts. The pinned baseline blob SHAs are recorded below. Seven core artifacts were independently re-fetched from the canonical integration branch and matched the pinned baseline blob SHA exactly; five control documents (SRS, architecture implementation baseline, performance specification, TRACEABILITY and SEVEN-DOMAIN-TRACEABILITY) were also checked for exact baseline/current blob identity.

The review checked:
- requirement identity and grouped traceability coverage;
- risk, OMS/EMS, broker, AI and account-authority boundaries;
- API route uniqueness and classification;
- event contract ID/type uniqueness;
- logical schema entity uniqueness and ownership;
- stated implementation/verification boundaries;
- cross-document numerical and semantic consistency.

This was a static documentation review. No application build, runtime test, broker DEMO test, performance benchmark or automated repository script execution is claimed.

## 2. Source inventory and identity

| Artifact | Baseline blob SHA | Review scope / result |
|---|---|---|
| `docs/product/PRODUCT-CHARTER.md` | `302eb8df9495987e3ec55939505314966c5f4c0f` | Product purpose, scope, claims policy and corporate-fact publication boundary |
| `docs/requirements/SRS.md` | `05fba39d7ac8fdf6a6ce1d9438962caa3d4eccaf` | Functional requirements, account/risk/execution invariants, UX/backend/AI/broker/notification addenda and provisional NFRs |
| `docs/architecture/SAD.md` | `5f5303e574c9ad44472154b8d968a1a283a0f730` | Logical planes, command path, event/time, recovery, trust boundaries and open technology decisions |
| `docs/architecture/DOMAIN-MODEL.md` | `e7d4816bfa9cf56a1711e2022e2096960a7a3d05` | Domain ownership, aggregates and context map |
| `docs/architecture/TECHNOLOGY.md` | `3fdd88a3163919f6b36f5e057243e6863208befc` | Candidate technology matrix, benchmark plan and qualification gate |
| `docs/engine/ENGINE-ARCHITECTURE.md` | `7335c9b66932549b5e96f23e2677250013072710` | Runtime ownership, message taxonomy, lifecycle, cache, FFI and failure semantics |
| `docs/interfaces/API-CONTRACTS.md` | `54063aa7d4ea2f101a59353a32b36aed8410944f` | Public API inventory, OMS/EMS projection, security and surface classification |
| `docs/interfaces/EVENT-CONTRACTS.md` | `8756c2ae57b2208d6a02e4ea499df4b6d992d021` | Event envelope, 37-entry catalogue, state transition payloads and delivery policy |
| `docs/data/SCHEMA-SPECIFICATION.md` | `0e39a28340bdd68f21f1f96aac9a0b732bd17a58` | Logical entities, financial precision, transactional invariants and migration policy |
| `docs/engineering/DOCUMENTATION-GOVERNANCE.md` | `d986f3f1e37f7873efed51a54b628b0ecea89c7f` | Authority hierarchy, traceability, registries, validation stages and definition of done |
| `docs/architecture/ARCHITECTURE-IMPLEMENTATION-BASELINE.md` | `e77f7a3cf610a6b2b279ffe5721449798efedcd7` | Cross-check of architecture NFR-ARCH-009 |
| `docs/quality/PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md` | `ef5fea59a369d92083ea86897d83fc951ed7009c` | Stage-specific SLO budgets and explicit reconciliation instruction |
| `docs/governance/TRACEABILITY.md` | `9782a6020881384d08a999653cd7b0faa3576930` | Requirement matrix, range semantics and end-to-end record requirements |
| `docs/governance/SEVEN-DOMAIN-TRACEABILITY.md` | `235a7bd056858abd10ae8646a1e197cfd43cf7bb` | UX, AI, broker, notification and cross-domain grouped mappings |
| `docs/governance/CONTRACT-REGISTRY.md` | `c91f07248ecebc4bc28db5e5830e978926cd2031` | API/event/schema/state-machine ownership and open reconciliation items |
| `docs/governance/INTERFACE-BOUNDARY-REGISTRY.md` | `49efd14005b9a6836e14a9e1e7e18dc104f83a44` | Public/internal/worker/AI/event/WebSocket/BrokerPort classification |
| `docs/frontend/COMMAND-CENTER-AND-WORKSPACE-SPEC.md` | `209d304dd5bf55f18dc6a9e5e022059871769d25` | 20 primary workstation modules and UI authority boundaries |

The seven artifacts independently re-fetched on the canonical branch and confirmed byte-identical by Git blob SHA to the baseline are Product Charter, SAD, Domain Model, API Contracts, Event Contracts, Schema Specification and Documentation Governance. SRS, Architecture Implementation Baseline, Performance Specification, TRACEABILITY and SEVEN-DOMAIN-TRACEABILITY were also independently confirmed identical to their pinned baseline blobs.

## 3. Static validation results

| Check | Result | Interpretation |
|---|---:|---|
| Unique SRS requirement/NFR identifiers | 237 | Count of unique IDs in the pinned SRS text |
| IDs covered by TRACEABILITY and SEVEN-DOMAIN-TRACEABILITY after expanding explicit numeric ranges and abbreviated comma/range notation | 235 / 237 (99.16%) | Two SRS requirements remain unmapped |
| Unmapped requirement IDs | `REQ-UX-020`, `REQ-UX-021` | Open finding DOC-REG-056 |
| Public API inventory rows | 19 | No duplicate method/path pair detected |
| API inventory entries absent from interface boundary registry | 0 | All 19 routes were present in the inspected registry |
| Canonical event contract IDs | 37 | 37 unique IDs; no duplicate contract ID detected |
| Logical schema entity rows | 19 | 19 unique entity names in the inspected table |
| Canonical migration root | Absent | Physical migration implementation remains explicitly pending |

Grouped traceability ranges were expanded before computing coverage. A range is accepted as a group-level mapping only for this coverage diagnostic; the governance standard still requires an individual end-to-end record for every requirement before implementation acceptance.

## 4. Open findings

### DOC-REG-055 — Conflicting risk authorization latency budgets

**Severity:** High — requirement/NFR consistency  
**Status:** OPEN — owner decision required  
**Evidence:**
- SRS `NFR-LAT-001` specifies risk authorization p99 ≤20 ms (SRS line 97).
- SRS `NFR-ARCH-009` specifies internal risk-decision p99 ≤50 ms (SRS line 218).
- Architecture Implementation Baseline `NFR-ARCH-009` specifies p99 ≤20 ms (line 293).
- Performance Specification `PERF-SLO-005` specifies p99 ≤20 ms for validated request through committed deterministic decision and atomic reservation (line 58).
- Performance Specification line 70 explicitly directs reconciliation of `NFR-ARCH-009` so the risk budget is not weaker or ambiguous.

**Discrepancy:** The SRS contains two conflicting budgets under different NFR identifiers, and its architecture addendum conflicts with the architecture baseline and performance specification.

**Proposed disposition:** Requirements and Performance owners should decide whether `NFR-ARCH-009` is a duplicate aggregate target or a separate measurement boundary. If it is the same risk-decision boundary, normalize it to p99 ≤20 ms and reference `NFR-LAT-001` / `PERF-SLO-005`. If it is a distinct boundary, define its start/end events and explain why 50 ms is not weaker than the 20 ms decision target. Do not change the normative SRS without owner approval.

**Required closure evidence:** Approved decision; synchronized SRS/architecture/performance wording; exact measurement boundaries; benchmark workload and sample methodology before any target is represented as an accepted SLO. These are provisional hypotheses, not achieved performance.

### DOC-REG-056 — UX workstation requirements missing from traceability matrices

**Severity:** Medium — requirement traceability  
**Status:** OPEN — owner mapping required  
**Evidence:**
- SRS `REQ-UX-020` (line 114) requires the 20 primary workstation modules defined in the Command Center specification, with consistent navigation and permission-aware read models.
- SRS `REQ-UX-021` (line 115) requires validated scalping, intraday momentum, discretionary and autonomous monitoring presets that do not change execution permissions or risk policy.
- The Command Center specification enumerates 20 primary modules in Section 4.
- Neither TRACEABILITY nor SEVEN-DOMAIN-TRACEABILITY contains an explicit mapping for `REQ-UX-020` or `REQ-UX-021`.

**Proposed disposition:**
- Map `REQ-UX-020` to Frontend Platform / Command Center ownership, the 20-module screen/module registry, permission-aware read-model contracts, route inventory, accessibility coverage and per-module E2E/authorization tests.
- Map `REQ-UX-021` to Frontend Product / Trading UX ownership and the canonical mode/preset policy. Define each preset's allowed presentation/configuration effects, and explicitly prohibit it from changing trading permissions, risk limits, account/environment scope or LIVE authorization. Add validation and negative tests proving presets cannot mutate those authorities.

**Required closure evidence:** Individual rows in both traceability views (or a single canonical detailed record referenced by both), stable owner, API/event/data contract or explicit N/A rationale, screen IDs, test IDs and exact CI/evidence references. Preset behavior must be reviewed by Risk and Command & Control owners.

## 5. Positive consistency evidence and scope boundaries

The reviewed artifacts consistently state that:
- Capital.com DEMO and LIVE account existence/configuration is preserved; Airbase may restrict its own trading authorization and exposure.
- Central deterministic Risk Authority owns exposure-increasing authorization and atomic reservations.
- OMS Order and EMS ExecutionAttempt are separate aggregates and state machines.
- Broker-confirmed financial facts are distinct from local intent, acknowledgement, projections and estimates.
- Ambiguous broker submission is not blindly retried; reconciliation is required.
- AI/strategy workers are proposal/intent-only and cannot bypass Risk Authority, OMS/EMS or broker authorization.
- API, event and schema baselines are proposed; machine-readable payload schemas and runtime compatibility tests remain pending.
- NautilusTrader and other reference engines are research inputs, not implicit dependencies or certifications.
- Performance figures are hypotheses and must not be represented as achieved SLOs.

Additional known issues already tracked elsewhere remain open and are not duplicated as new findings here: notification API route classification (DOC-REG-050), UI command-to-OMS/EMS state projection (DOC-REG-020), AI audit event registry (DOC-REG-051), AI model lifecycle/evaluation mapping (DOC-REG-052), WebSocket example state vocabulary (DOC-REG-053), and AI role-to-permission mapping (DOC-REG-054).

## 6. Required follow-up

1. Obtain Requirements, Performance, Architecture and Frontend owner dispositions for DOC-REG-055 and DOC-REG-056.
2. Update the canonical SRS and traceability matrices only through reviewed, attributable changes.
3. Extend the same substantive review method to the remaining baseline documents, including detailed cross-contract, diagram, link, authority and metadata checks.
4. Validate the actual repository scripts and workflows on the exact integration head; this report does not claim they were executed.
5. Bind all automated results to exact commit SHA, workflow run, environment, command and artifact.
6. Keep all source PRs and the canonical integration branch unmerged until audit closure, exact-head CI, required approvals and final integration review.

## 7. Safety and release boundary

This audit pass changes documentation only. It does not authorize implementation, trading behavior changes, broker integration, production configuration, account lifecycle operations or LIVE trading. Capital.com DEMO and LIVE account existence/configuration must remain untouched. Emergency controls may restrict Airbase trading authorization and exposure only, while preserving visibility and safe management of existing positions.

## 8. Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0-proposed | 2026-12-25 | Recorded substantive review of core requirements, architecture, API, event, schema and governance artifacts; identified two cross-document findings. |
