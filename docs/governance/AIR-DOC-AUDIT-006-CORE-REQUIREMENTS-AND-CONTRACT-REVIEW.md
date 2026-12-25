# AIR-DOC-AUDIT-006 — Core Requirements and Contract Review

**Document ID:** AIR-DOC-AUDIT-006  
**Version:** 1.5.0-proposed  
**Status:** Substantive review recorded for the scoped core and trading/broker artifacts; DOC-REG-055, 056, 057, 060 and 061 remain open; owner disposition, broader audit and runtime evidence pending  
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

Additional issues tracked elsewhere include notification API route classification (DOC-REG-050), UI command-to-OMS/EMS state projection (DOC-REG-020), AI audit event registry (DOC-REG-051), AI model lifecycle/evaluation mapping (DOC-REG-052), and AI role-to-permission mapping (DOC-REG-054). DOC-REG-053 was re-reviewed and closed as a false positive: EXECUTION_PENDING is canonical and EXECUTION_PENDING → WORKING is an allowed OMS transition.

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
| 1.1.0-proposed | 2026-12-25 | Added trading/accounting schema, broker source-provenance and NautilusTrader source/test-source verification findings; corrected false-positive and formatting/contract examples. |
| 1.2.0-proposed | 2026-12-25 | Expanded DOC-REG-059 to 13 selected contract examples and recorded re-fetch verification. |
| 1.3.0-proposed | 2026-12-25 | Added DOC-REG-061 for seven unregistered position-event mappings and recorded the notification taxonomy correction. |


## 9. Additional findings from trading-contract and imported-document review

### DOC-REG-057 — Portfolio Accounting references ledger entities absent from canonical schema

**Severity:** High — financial data-model completeness  
**Status:** OPEN — Data and Accounting owner decision required

**Evidence:**
- `docs/trading/PORTFOLIO-ACCOUNTING.md` previously stated that posted financial transactions use `ledger_account`, `ledger_transaction` and `ledger_entry` “from SCHEMA-SPECIFICATION.md”.
- The complete current `docs/data/SCHEMA-SPECIFICATION.md` contains no definitions or mentions of those three entities.
- `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` contains a derivative illustrative row for ledger account/transaction/entry, but that document explicitly is not the canonical schema authority.

**Correction applied:** Portfolio Accounting v1.1.3-proposed now accurately states that these logical entities are required but are not yet present in the canonical schema; field definitions, keys, constraints and ownership require an owner-approved addition before ledger implementation. No schema entity or physical migration was invented.

**Required closure evidence:** Data and Accounting owners approve the logical journal model, including chart-of-accounts semantics, transaction/entry keys, currency balance constraints, immutable posting/correction behavior, ownership, indexes and migration mapping; update SCHEMA-SPECIFICATION and all dependent artifacts in one reviewed change set; validate golden fixtures and migration tests when implementation exists.

### DOC-REG-058 — Escaped-newline formatting defects reintroduced by selected document imports

**Severity:** Low — Markdown presentation integrity  
**Status:** RESOLVED — formatting correction applied and re-fetched

**Evidence:** The imported PR #20 versions of Notification Architecture, Operations Runbooks and Release Gates each contained one literal `\\n\\n` sequence joining a section heading to its body. Portfolio Accounting contained the same defect in its Financial Event Fields section. These were not actual Markdown line breaks.

**Correction:** Replaced the four literal escaped-newline sequences with actual blank-line separation and updated document versions/change history:
- Notification Architecture → `1.1.1-proposed`, blob `615a1fbcecd1693e9ac6257375c8b88394968df8`
- Operations Runbooks → `1.0.1-proposed`, blob `e4aa2564a10e26751d574bf00d99a1f4ce4cc8ad`
- Release Gates → `1.0.1-proposed`, blob `9a3283de4102058f66c8c53b64bbcfcdfca2e5eb`
- Portfolio Accounting → `1.1.3-proposed`, blob `4424aceb5c427d319432723cba1f2ab6c9be851c`

**Verification:** Each of the four files was re-fetched from the canonical branch and contained zero literal backslash-n sequences. This closes only the four observed formatting defects; a repository-wide scan remains required.

## 10. Trading-contract review observations

The scoped review reconfirmed:
- OMS Order and EMS ExecutionAttempt are separate aggregates with separate states and ownership.
- The canonical OMS table defines `EXECUTION_PENDING`, and explicitly permits `EXECUTION_PENDING → WORKING`; the WebSocket example is valid for that state pair (DOC-REG-053 false-positive closure).
- Position-management and accounting projections remain distinct from broker-confirmed execution facts.
- Risk Authority remains the sole exposure-increasing authorization and reservation authority; Capital Allocation is a separate budget hierarchy, with its cross-ledger lifecycle still unresolved under DOC-REG-046.
- A close request is not flatness; unknown submit retains conservative reservation; broker-confirmed cancellation and reconciliation are required before release.
- Real-capital gates require independent engineering, risk, security, operations and explicit operator authorization. No account lifecycle operation is permitted.

This pass is source-document review only. No broker endpoint, Capital.com CFD behavior, test suite, build, performance target or release gate was executed or verified at runtime.


## 11. Additional contract-example correction

### DOC-REG-059 — Capital Allocation command envelope used non-SemVer schema version

**Severity:** Low — illustrative contract consistency  
**Status:** RESOLVED — example corrected

**Evidence:** Thirteen selected illustrative contract envelopes across Capital Allocation, broker API mapping, Frontend State Management, quant, strategy and notification specifications used the non-SemVer string `"1.0"` in `schema_version` or `schemaVersion`, while canonical contract policy and peer Risk/OMS/EMS examples use `1.0.0`.

**Correction:** All thirteen affected documents are now v1.0.1-proposed and use the string `1.0.0` in the illustrative schema-version field. No runtime contract or implementation was changed.

**Verification:** The corrected file was re-fetched from the canonical branch; the schema_version example is exactly `1.0.0`.


## 12. Broker specification provenance gap

### DOC-REG-060 — Broker-specific endpoint, quota and session facts lack exact pinned source evidence

**Severity:** High — external contract provenance / broker safety  
**Status:** OPEN — Broker Integration owner verification required

**Evidence:**
- `CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md` lists broker endpoint paths and mutation semantics but does not bind the table to an exact official OpenAPI revision or retained fixture digest.
- `CAPITAL-COM-AUTHENTICATION-SESSION-SPEC.md` includes a 10-minute idle-session statement without an exact official document revision or account/session applicability record.
- `CAPITAL-COM-ERROR-RATE-LIMIT-RECOVERY-SPEC.md` lists endpoint quotas, 40-instrument WebSocket/OHLC limits, keepalive/session behavior and close-code claims, but its source provenance is a documentation snapshot rather than a pinned revision and per-claim evidence record.
- The broker abstraction source register links to the public API documentation and Postman collection and records a review date, but does not provide the exact API revision/date/ETag or per-endpoint source mapping required by the broker verification procedure.

**Correction applied:** The endpoint map, authentication specification and error/rate-limit specification now explicitly label their broker-specific statements `VERIFY_AGAINST_BROKER_SPEC` and state that no production throttle configuration or integration authorization follows from these snapshots.

**Required closure evidence:** For each endpoint/field/quota/session/stream behavior, record official source URL, exact revision or retrieval fingerprint/date, endpoint and account/environment scope, instrument/epic where relevant, sanitized fixture digest, reviewer and controlled DEMO test run. Confirm that broker account selection and current regional/account eligibility apply. Do not configure production limits or enable broker mutations from documentation snapshots alone.


## 14. DOC-REG-059 expanded verification — 13 selected contract envelopes

The following documents were re-fetched after correction; each illustrative envelope now uses string SemVer `1.0.0`:

1. `docs/quant/CAPITAL-ALLOCATION-SPECIFICATION.md`
2. `docs/broker/CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md`
3. `docs/frontend/STATE-MANAGEMENT-AND-UI-BACKEND-CONTRACTS.md`
4. `docs/quant/BACKTESTING-ARCHITECTURE.md`
5. `docs/quant/EXECUTION-ANALYTICS-SPECIFICATION.md`
6. `docs/quant/INTELLIGENT-TRADE-MANAGEMENT-SPECIFICATION.md`
7. `docs/quant/PERFORMANCE-ATTRIBUTION-MODELS.md`
8. `docs/quant/SIGNAL-PROCESSING-ARCHITECTURE.md`
9. `docs/quant/SIMULATION-SPECIFICATION.md`
10. `docs/quant/STRATEGY-VALIDATION-PROCEDURES.md`
11. `docs/quant/TRADE-INTENT-CONTRACTS.md`
12. `docs/quant/STRATEGY-SDK-SPECIFICATION.md`
13. `docs/operations/NOTIFICATION-API-AND-PREFERENCE-CONTRACTS.md`

Each affected document's version was advanced to `1.0.1-proposed` and its change history records the example-only correction. No implementation contract or runtime schema was changed. This is a scoped scan of selected contract examples; repository-wide automated SemVer validation remains pending.


## 15. Notification position-event registration finding

The notification taxonomy lists eight position event identifiers, but the canonical EVENT-CONTRACTS catalogue contains only `AIR-EVT-POS-001` / `position.reconciled`. Seven listed mappings are absent. Notification Architecture v1.1.2-proposed was corrected to mark POS-002..008 as proposed mappings only, pending Position and Event Platform owner approval and canonical event registration. This does not authorize producers or consumers to emit/accept the unregistered event types. DOC-REG-061 remains open.


## 16. Quality and operational review note

The quality, market-data, instrument and operations review pass 14 found no new trading-authority or account-lifecycle contradiction in the scoped ten documents. Performance budgets remain provisional, broker capability evidence remains unverified pending exact official source pins and DEMO runs, and release/restore/fault-injection gates remain planned rather than executed. DOC-REG-062 was closed after correcting escaped-newline formatting in Validation Strategy and Deterministic Simulation. No runtime, broker, benchmark or release-gate test was run in this documentation pass.


## 17. Architecture and governance review note

Pass 15 rechecked the seven-domain authority flow, deployment/environment isolation, component event vocabulary, public route classification, canonical glossary and provenance rules. The 36 event names in COMPONENT-SPECS are present in EVENT-CONTRACTS, and all 19 public API route entries are present in INTERFACE-BOUNDARY-REGISTRY.

C4 is target-state only. Its container diagram's combined “OMS and Position / ITME” box requires a clear label explaining distinct bounded-context ownership inside a modular core or an explicit deployment grouping; DOC-REG-006 remains open for that and related diagram identity/authority checks. The current AIR-NT-COMPAT-001 version header and history match at 0.4.0-rc11-source-verified; the older baseline register note was stale and corrected.
