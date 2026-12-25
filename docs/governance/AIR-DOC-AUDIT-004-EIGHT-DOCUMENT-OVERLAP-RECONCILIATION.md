# AIR-DOC-AUDIT-004 — Eight-Document Branch Overlap Reconciliation

**Document ID:** AIR-DOC-AUDIT-004  
**Version:** 1.2.0-proposed  
**Status:** Comparative review recorded; eight candidate versions integrated on the canonical branch; owner approval and cross-contract validation pending  
**Owner:** Engineering Governance with Architecture, Engine, Operations and Accounting owners (approval pending)  
**Repository:** `hossam-airbase/AirbaseTrader`  
**Compared branches:** PR #20 head `846408db0262547536662e44728411e518a14ffb`; PR #21 head `9f36ef9007db5f46f151c1f3de7c1a87ff43fffb`  
**Review method:** Both complete source files retrieved at the pinned PR heads; document structure, metadata, normative boundaries, additions and conflicting reference baselines compared. Blob SHAs below identify the exact compared versions.  
**Scope:** Documentation-only comparison. No architecture, runtime, trading, broker or production behavior is approved by this record.

## 1. Executive disposition

All eight shared paths have been compared. The branches are not equivalent alternatives: PR #20 generally contains the more complete current specification text and NautilusTrader v2 research, while PR #21 contains the row-level audit governance artifacts and a separate v1.231.0 source investigation. The proposed integration is a controlled synthesis, not a blanket preference for one branch.

No overlapping file is marked APPROVED by this record. The decisions below are proposed integration dispositions and require the named domain owners to validate cross-document references and accept the resulting integration commit.

## 2. File-by-file reconciliation

### OVL-001 — Documentation index

**Path:** `docs/README.md`  
**PR #20 blob:** `c12f5a0881b8d1a1ffbfbabc9bff8ec1b8974257` (105 lines)  
**PR #21 blob:** `a422ef799c8c3a972e56ce8b77a802b9be1d24bb` (91 lines)

**Observed difference:** PR #20 provides document identity/version/status/owner metadata, a broader index of engineering artifacts and additional navigation for the position lifecycle, database/ledger, differential testing, backend and frontend packages. PR #21 adds direct links to AIR-DOC-AUDIT-001 and AIR-DOC-AUDIT-002 under `docs/governance/`, but its index is shorter and omits some of PR #20's package navigation.

**Proposed disposition:** Use PR #20 as the content base, preserve its metadata and full navigation, and add links to the canonical governance audit documents and AIR-DOC-AUDIT-003/004. Correct the audit link paths to match the integration branch's final file locations. Validate every relative link and anchor against the final tree.

**Owner validation:** Documentation Governance; all index links and authority labels.

### OVL-002 — Architecture decision records

**Path:** `docs/architecture/ADRs.md`  
**PR #20 blob:** `5abd91c5baed885a71aff29fa052f34e986481d5` (141 lines)  
**PR #21 blob:** `b987d8fc235e6887db699130ca35b05c283adaf7` (134 lines)

**Observed difference:** Both contain proposed ADR material but disagree on the NautilusTrader research baseline. PR #20 frames v2.0.0rc11 as the current investigation candidate and emphasizes Airbase boundaries, no automatic dependency adoption, and unsigned-prerelease provenance. PR #21 uses v1.231.0 as the pinned source baseline and includes its own source/license review rationale.

**Proposed disposition:** Reconcile ADR-020 into one decision record with explicit status and scope: v2.0.0rc11 is the primary current investigation candidate; v1.231.0 is retained as historical comparison evidence. Neither is an approved runtime dependency. Preserve the no-copy/no-adoption boundary and require legal/provenance review before any reuse. The ADR remains PROPOSED until Architecture, Engine and Legal owners approve it.

**Owner validation:** Architecture, Engine, Security and Legal.

### OVL-003 — NautilusTrader compatibility specification

**Path:** `docs/engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md`  
**PR #20 blob:** `7834698b6411538d57a984b2ddd3c5794d5de83b` (243 lines)  
**PR #21 blob:** `04b794cb2650fa632e43179e74a3f35a7697ab13` (219 lines)

**Observed difference:** PR #20 maps the v2.0.0rc11 investigation to Airbase's explicit boundaries: separate EngineKernel and durable ledger/Risk Authority, typed bus, rebuildable cache, distinct data/execution ports, separate OMS/EMS, broker-authoritative facts, portfolio projection versus accounting authority, constrained strategy/AI permissions, and DEMO/LIVE account lifecycle preservation. PR #21 maps v1.231.0 and includes useful source-level compatibility observations, but its release baseline differs.

**Proposed disposition:** Use the PR #20 structure as the current compatibility candidate. Retain PR #21's v1.231.0 findings only as explicitly version-scoped historical comparison evidence where source claims remain independently verified. Do not mark any subsystem COMPATIBLE; the differential matrix is a test specification, not execution evidence.

**Owner validation:** Engine, Architecture, Risk, OMS/EMS, Data, Accounting and Security.

### OVL-004 — Notification architecture and event taxonomy

**Path:** `docs/operations/NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md`  
**PR #20 blob:** `a10a883ce5e7a7022d8e743a127c1f371e3f8219` (174 lines)  
**PR #21 blob:** `675d39d8af61573a05ba4af7f97955abcc38b8d6` (148 lines)

**Observed difference:** PR #20 adds position notification mappings AIR-EVT-POS-001 through AIR-EVT-POS-008 and explicitly states that canonical event type/schema ownership remains in `docs/interfaces/EVENT-CONTRACTS.md`; this document owns notification classification, routing and delivery, not a competing event catalogue. PR #21 contains the shorter parent taxonomy without those position mappings.

**Proposed disposition:** Use PR #20's notification additions only after verifying all eight IDs, payload versions, producers, source authority and consumer mappings against EVENT-CONTRACTS and the position lifecycle specification. Keep notification delivery advisory and failure-isolated; it must not mutate trading, risk, broker or accounting state.

**Owner validation:** Event Platform, OMS/EMS, Position Management, Operations and Security.

### OVL-005 — Operations and incident runbooks

**Path:** `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md`  
**PR #20 blob:** `f8c318166da82b1bf5f30515a23823661930127e` (88 lines)  
**PR #21 blob:** `d3af92f38057ac138ee038f304c28951bcc17e12` (84 lines)

**Observed difference:** PR #20 adds explicit document metadata and a direct reference from ambiguous order submission to the canonical OMS/EMS lifecycle state machine. Both versions keep commands, thresholds and owners unbound pending deployment-specific evidence.

**Proposed disposition:** Use PR #20's metadata and lifecycle reference. Preserve the operational-use restriction: no command, threshold, owner, readiness claim or recovery action is executable until bound to a deployed release and tested runbook. Verify that incident actions block new exposure without disabling, deleting, deactivating, closing or changing the existence/configuration of DEMO or LIVE broker accounts.

**Owner validation:** SRE/Operations, OMS/EMS, Risk and Broker Integration.

### OVL-006 — Release and real-capital gates

**Path:** `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md`  
**PR #20 blob:** `aa61e527383b3a0ff5bcc5cbcf3e0f3c6849e6e1` (79 lines)  
**PR #21 blob:** `02d14e0ea5adae3d17cbedce5ee289e0f18dacb1` (75 lines)

**Observed difference:** PR #20 adds explicit OMS/EMS lifecycle evidence requirements and requires broker-specific claims to identify the official specification revision and controlled DEMO evidence. PR #21 contains the shorter release state/gate description.

**Proposed disposition:** Use PR #20's additional evidence requirements. Ensure release gates distinguish artifact build, software verification, integration testing, DEMO validation, security/risk/operations approval and explicit operator LIVE activation. Documentation approval or green documentation CI must never be interpreted as LIVE authorization.

**Owner validation:** Release Engineering, Risk, Security, Operations and Broker Integration.

### OVL-007 — NautilusTrader source-level reverse engineering

**Path:** `docs/research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md`  
**PR #20 blob:** `acae4ec886ac4f4b6cc797e1158bb640088bdbcb` (384 lines)  
**PR #21 blob:** `f9d11a8c2aa0063ac8cdcb034d55c2d69fa80ef6` (847 lines)

**Observed difference:** PR #20 is a v2.0.0rc11 source investigation with 28 major source paths compared against rc9, source blob evidence, RC11-specific deltas and explicit S1/S2/S3/OPEN evidence classes. PR #21 is a substantially longer v1.231.0 investigation with additional component, lifecycle, queue/backpressure, event-store, Python binding, streaming, metrics, clock and selected upstream test-source analysis. The source revisions are different and cannot be blended into one undifferentiated claim.

**Proposed disposition:** Keep the two source investigations as separate version-pinned evidence records. The v2.0.0rc11 report is the current investigation candidate; the v1.231.0 report is historical comparative evidence. Retain the full v1 source report under a clearly versioned historical path rather than overwriting or concatenating it into the v2 report. Every assertion must cite a source path/blob at its own pin. Test source inspection must remain explicitly distinct from test execution. Neither tag is represented as signed/verified, and neither release is approved as a dependency.

**Owner validation:** Engine Architecture, Rust Engineering, Security and Legal.

### OVL-008 — Portfolio accounting

**Path:** `docs/trading/PORTFOLIO-ACCOUNTING.md`  
**PR #20 blob:** `41e128fb2f095e477e2aaebf57e9637364f76d23` (75 lines)  
**PR #21 blob:** `a199740505024c19ce06afed3ba09778c495d2eb` (55 lines)

**Observed difference:** PR #20 adds canonical position identity/lifecycle references, immutable broker evidence, double-entry invariants, explicit prohibition on treating synthetic reconciliation fills as broker facts, compensating corrections, external broker balances/margin, and separation of portfolio projections from ledger authority. PR #21 retains the shorter accounting baseline.

**Proposed disposition:** Use PR #20 as the proposed accounting content base after validating every entity and key against SCHEMA-SPECIFICATION and AIR-DB-001, and every event reference against EVENT-CONTRACTS. Preserve broker-originated evidence separately from inferred/reconstructed projections; do not create synthetic broker facts. Require golden fixture execution and Accounting/Data/Risk approval before marking the specification approved.

**Owner validation:** Accounting, Data, Risk, Broker Integration and OMS/EMS.

## 3. Cross-document invariants that must survive integration

1. **Risk authority:** Centralized deterministic Risk Authority remains the only authority for exposure authorization and reservation. Strategy and AI workers remain proposal/intent-only.
2. **OMS/EMS separation:** OMS business intent and aggregate lifecycle remain distinct from EMS external dispatch attempts and broker transport outcomes.
3. **Broker truth:** Broker-confirmed facts remain distinct from local intent, inferred reconstruction and derived projections. Unknown submission outcomes are not reclassified as rejection.
4. **Accounting:** Immutable financial postings and compensating corrections remain distinct from mutable projections and broker snapshots.
5. **Notifications:** Notification delivery is advisory and cannot become a synchronous trading dependency.
6. **Account preservation:** DEMO and LIVE broker accounts must never be disabled, deleted, deactivated, closed or have their existence/configuration altered. Emergency controls may restrict Airbase trading authorization and exposure while preserving account existence/configuration and safe management/visibility of existing positions.
7. **NautilusTrader:** Reference-only until separate architecture, legal, security and test gates pass. No source reuse or dependency adoption is implied.
8. **Evidence discipline:** Source inspection, CI success, test-source inspection, test execution, broker DEMO evidence and owner approval are separate evidence classes.

## 4. Required closure checks

| Check | Required evidence | Current disposition |
|---|---|---|
| Relative links and anchors | Exact-head relative target check for the eight selected documents plus five audit/governance documents and two release-pinned research records | Relative path targets verified for 15 scoped documents at commit `b8eb11f455a0794b597e22fdaf50ecec6d0e3d5e`; zero missing targets after correcting four stale references. Anchor-fragment validation and repository-wide link validation remain pending |
| ADR status and release pin | Owner-approved ADR with both pins clearly scoped | Pending |
| Compatibility matrix | Source-backed mapping and executed Airbase differential tests | Pending; no compatibility certification |
| Event mapping | Exact event IDs/payload schemas/producers/consumers from canonical registry | Pending |
| Runbook operationalization | Version-bound commands, thresholds, owners and exercise evidence | Pending |
| LIVE gates | Exact artifact evidence, broker DEMO validation, independent approvals and operator authorization | Pending |
| NautilusTrader source claims | Source blob citations and independent provenance/license review | Pending |
| Accounting invariants | Schema/ledger/event cross-check and executed golden fixtures | Pending |

## 5. Review conclusion

The eight comparisons are complete at the pinned file-version level and proposed dispositions are recorded. The eight selected PR #20 document versions have now been copied into the canonical integration branch as proposed candidates; this is a branch-level integration, not an approval or merge to `main`. NautilusTrader v2.0.0rc11 evidence remains in AIR-NT-RE-002, while the v1.231.0 record is preserved separately as AIR-NT-RE-003. The cross-document checks and owner approvals in Section 4 remain open. This record must not be cited as evidence that the full 142-document audit or NautilusTrader verification is complete.

## 6. Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0-proposed | 2026-12-25 | Recorded exact-head comparison evidence and proposed integration disposition for all eight overlapping paths. |


## 7. Canonical-branch integration evidence

The proposed source versions listed below were integrated on `docs/airbase-canonical-integration-2026-12-25`. The imports preserve their source release pins and proposed status; they do not establish owner acceptance.

| Path | Selected source | Source blob SHA | Integration disposition |
|---|---|---|---|
| `docs/README.md` | PR #20 head `846408db0262547536662e44728411e518a14ffb` | `c12f5a0881b8d1a1ffbfbabc9bff8ec1b8974257` | Integrated; audit index links appended |
| `docs/architecture/ADRs.md` | PR #20 head | `5abd91c5baed885a71aff29fa052f34e986481d5` | Integrated; proposed ADRs remain unaccepted |
| `docs/engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md` | PR #20 head | `7834698b6411538d57a984b2ddd3c5794d5de83b` | Integrated; v2.0.0rc11 prerelease only; conformance unexecuted |
| `docs/operations/NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md` | PR #20 head | `a10a883ce5e7a7022d8e743a127c1f371e3f8219` | Integrated; registry mapping pending |
| `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md` | PR #20 head | `f8c318166da82b1bf5f30515a23823661930127e` | Integrated; operationalization pending |
| `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md` | PR #20 head | `aa61e527383b3a0ff5bcc5cbcf3e0f3c6849e6e1` | Integrated; approval gates remain mandatory |
| `docs/research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md` | PR #20 head | `acae4ec886ac4f4b6cc797e1158bb640088bdbcb` | Integrated as v2.0.0rc11 research record |
| `docs/trading/PORTFOLIO-ACCOUNTING.md` | PR #20 head | `41e128fb2f095e477e2aaebf57e9637364f76d23` | Integrated; schema/event/golden-fixture checks pending |

The separate v1.231.0 historical evidence was imported from PR #21 source blob `f9d11a8c2aa0063ac8cdcb034d55c2d69fa80ef6` and assigned the distinct record ID AIR-NT-RE-003. No claim is made that either upstream test suite or Airbase differential tests were executed.


## 8. Scoped link validation evidence

At canonical integration branch commit `b8eb11f455a0794b597e22fdaf50ecec6d0e3d5e`, the Markdown relative-link target check covered the eight selected overlapping documents, AIR-DOC-AUDIT-001 through AIR-DOC-AUDIT-005, and the two release-pinned NautilusTrader research records (15 files total). Four stale target paths were identified in the imported README/accounting content and corrected to existing canonical authorities. The final scoped pass reported zero missing relative-path targets. This check did not validate heading anchors, external URL reachability, rendered Markdown, or links in the remaining repository documents; those remain open.


## 9. Expanded scoped relative-link validation — 2026-12-25

At canonical branch commit `7b266c7e66699f26301fc33af3881d54c0672954`, the path-target checker was expanded to 20 documents: the eight selected overlapping documents, AIR-DOC-AUDIT-001 through AIR-DOC-AUDIT-006, both pinned NautilusTrader research records, the canonical OMS state-machine document, Capital Allocation and three Capital.com endpoint/authentication/rate-limit documents.

- Relative Markdown links inspected: 145.
- Missing relative path targets: 0.
- Literal escaped-newline defects in the operational documents corrected in pass 10: 0 remaining in the four corrected files.
- Eight literal backslash-n sequences in the two audit records are intentional quoted examples describing the formatting defect; they are not malformed headings.

This check resolves path existence only. It does not validate heading anchors, external URL reachability, rendered Markdown, reference correctness, or links in the rest of the repository.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-25 | Expanded scoped relative-link validation to 20 documents and 145 relative links; zero missing path targets. |


## 10. Latest relative-link check at canonical head 5021e0e

At canonical integration branch head `5021e0edc6e5528e40d3710f1c8c17f55c4a7e9f`, a refreshed path-target check covered 20 documents and 142 relative Markdown links. Result: zero missing relative path targets. The set included the documentation index, six audit records, both NautilusTrader reports, Notification Architecture, UI state/Command Center, three Capital.com broker specs, Capital Allocation, Trade Intent, Strategy SDK, Notification API and Operations Runbooks.

This is still a path-only check. It does not validate heading anchors, external URLs, rendered Markdown, link semantics or the remaining repository documents.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.2.0-proposed | 2026-12-25 | Refreshes the scoped relative-link check at canonical head 5021e0e: 20 documents, 142 links, zero missing path targets. |
