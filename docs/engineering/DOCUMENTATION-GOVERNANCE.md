# Documentation Governance and Cross-Artifact Consistency Standard

**Document ID:** AIRBASE-GOV-DOC-001  
**Version:** 1.2.0-proposed  
**Status:** Proposed governance standard; adoption and enforcement evidence pending  
**Owner:** Engineering Governance / System Architecture  
**Last reviewed:** 2026-12-24  
**Applicable baseline:** Airbase Trader Pro engineering baseline 1.x  
**Applies to:** All requirements, architecture, diagrams, services, APIs, events, schemas, state machines, UI specifications, tests, runbooks, research, generated artifacts and AI-assisted contributions.

## 1. Purpose and governing principle

Airbase Trader Pro is governed as one integrated engineering system, not as a collection of independently authored documents. Every normative definition has one canonical owner. Other artifacts reference that definition by stable identifier and version; they do not redefine it.

A document is not authoritative merely because it is newer, longer, or linked from an index. Authority is assigned by this standard and the registry. If two artifacts conflict, contributors must stop the affected implementation, record the conflict, perform impact analysis, and resolve it through the owning authority and (where architectural) an approved ADR.

This standard supplements, and does not override, the system safety invariants, approved ADRs, production engineering standard, broker verification requirements, or real-capital release gates.

## 2. Normative language and artifact status

The terms MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are normative.

Every controlled artifact MUST declare: title, stable document ID, semantic version, artifact status, owner, last-reviewed date, canonical authority (if derivative), applicable product/release baseline, and change history or Git history reference. A capability specification or document making implementation/operational claims MUST also declare capability maturity and link evidence; this is separate from artifact status.

Allowed statuses:
- **Draft:** incomplete and not approved for implementation.
- **Proposed:** reviewable design; not yet accepted.
- **Approved:** accepted by the accountable owner and required reviewers.
- **Implemented:** corresponding code/configuration exists at a named commit.
- **Verified:** required tests/evidence passed and are linked.
- **Deprecated:** replacement is identified; consumers are migrating.
- **Retired:** no longer valid; retained for historical traceability.

Status is not inferred from a green CI run. A specification can be Approved without being Implemented; implementation can exist without being Verified.

### 2.1 Capability maturity (independent of artifact status)

Capability maturity describes the state of the product capability, not the review lifecycle of the document:
- **Specified:** requirements, interfaces, state transitions and acceptance criteria are documented; no implementation claim is implied.
- **Implemented:** code/configuration exists at a named commit; no test-success claim is implied.
- **Tested:** identified automated tests executed and passed against the named commit/build; test run and environment are linked.
- **Integrated:** required services/adapters/contracts are connected and integration/contract tests passed; evidence is linked.
- **Operational:** deployed in a named supported environment with health, monitoring, recovery and runbook evidence.
- **Production-approved:** all applicable release gates passed with independent Engineering, Risk, Security and Operations approval and explicit operator LIVE activation where applicable.

Maturity MUST NOT be promoted by document approval, a green documentation-only CI run, a planned test, a test name found in third-party source, or an unverified broker statement. The highest claimed maturity is limited by the weakest mandatory dependency and evidence gate.

## 3. Source-of-truth hierarchy

The following hierarchy defines ownership, not permission to contradict safety constraints:

| Concern | Canonical authority | Derivative artifacts |
|---|---|---|
| Product intent and scope | `docs/product/PRODUCT-CHARTER.md` | README, roadmap, user help |
| Functional/non-functional requirements | `docs/requirements/SRS.md` and `ENGINE-REQUIREMENTS.md` | Traceability, architecture, tests |
| System architecture and boundaries | `docs/architecture/SAD.md` | C4, deployment, component and service views |
| Architecture decisions | `docs/architecture/ADRs.md` | All affected specifications |
| Domain language | `docs/governance/GLOSSARY.md` | All prose, schemas and UI labels |
| Service/module ownership | `docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md` | C4, API/event producer/consumer maps |
| Public/internal API | `docs/interfaces/API-CONTRACTS.md` plus machine-readable contract artifacts when introduced | SDKs, frontend clients, API help |
| Event envelope/catalogue | `docs/interfaces/EVENT-CONTRACTS.md` plus machine-readable schemas when introduced | Producers, consumers, audit, replay |
| Persistence model/migrations | `docs/data/SCHEMA-SPECIFICATION.md` | ORM models, migration scripts, data catalog |
| Domain state machines | Owning domain specification; central index in this standard | API, event, UI and runbook descriptions |
| UI behavior and routes | `docs/frontend/SCREEN-SPECIFICATIONS.md` and owning UX specifications | Help, screenshots, interaction tests |
| Verification and acceptance | `docs/quality/VALIDATION-STRATEGY.md` and relevant test specifications | CI reports, release evidence |
| Operational procedures | `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md` | UI operational guidance, release plans |
| LIVE authorization | `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md` | Deployment and operator instructions |

Safety invariants in the Master Engineering Mandate and Production Software Engineering Standards are cross-cutting constraints. No lower-level artifact can weaken them. Where authorities appear to conflict, the conflict is unresolved until the accountable owners record a decision.

## 4. Artifact identity, naming and versioning

Finding identifiers are scoped to their owning register. A finding ID MUST NOT be reused across independent audit registers. Repository-wide inventory findings use the `AIR-AUD-NNN` namespace; the historical consistency review retains its own `DOC-NNN` identifiers. References MUST include the owning register or full identifier; unqualified `DOC-00x` references outside the owning review are prohibited. New registers MUST declare their identifier namespace and crosswalk any historical findings they supersede.

### 4.1 Document and service naming

- Use product name **Airbase Trader Pro** in user-facing and normative material.
- Use stable IDs such as `AIRBASE-<DOMAIN>-<TYPE>-NNN`; IDs MUST NOT be reused after retirement.
- Service names use lowercase kebab-case in deployment and telemetry identifiers; domain/module names use singular business concepts; API paths use plural resource nouns.
- Event names use lowercase dot-separated past-tense facts, e.g. `broker.execution.confirmed`. Commands use imperative verbs and are not named as events.
- Database tables use lowercase snake_case; primary keys are `id`; foreign keys are `<aggregate>_id`; timestamps carry explicit UTC semantics.
- Acronyms must be defined in the glossary before becoming normative.

### 4.2 Independent version streams

Documents, APIs, events, database schemas, and deployable artifacts have independent versions. A document version MUST NOT be used as a proxy for an API or database schema version.

Use semantic versioning for released contract families:
- **MAJOR:** incompatible meaning, removal/rename, required field or transition change.
- **MINOR:** backward-compatible additive capability.
- **PATCH:** clarification or compatible correction with no wire/storage semantic change.

Each contract instance also declares a stable contract ID, version, owner, lifecycle status, compatibility policy, producer/consumer or caller/provider, and effective release. Event envelope `schema_version` versions the event payload contract; it is not the platform release number. Database migrations are immutable, ordered, checksummed and forward/rollback behavior is explicitly documented. Destructive production migrations require a separately reviewed recovery plan.

### 4.3 Compatibility

Compatibility MUST be evaluated against all supported consumers and persisted data, not only the producer. Breaking changes require a migration plan, dual-read/write or translation strategy where appropriate, consumer rollout order, deprecation window, rollback limits and evidence. Never silently reinterpret an existing field or state.

## 5. Contract and state-machine registries

The contract registry in `docs/governance/CONTRACT-REGISTRY.md` is the index of record. It MUST identify the canonical definition and version/status of every API, event family, schema and external adapter contract.

Each service MUST declare one owner, bounded context, authoritative aggregates/data, APIs, emitted/consumed events, persistence ownership, dependencies, permission boundary, failure behavior, SLO, runbook and recovery test.

Each state machine MUST document:
1. Aggregate and authoritative owner.
2. States and terminal/non-terminal classification.
3. Allowed transitions and rejected transitions.
4. Transition actor/command and guard conditions.
5. Side effects and emitted events.
6. Timeout, retry, duplicate and out-of-order behavior.
7. Persistence/versioning and recovery/reconciliation rules.
8. UI representation and operator actions.
9. Unit, property, contract, integration and failure-injection tests.

Initial critical state-machine authorities:
- Order lifecycle: OMS; canonical API contract and execution specifications.
- Execution attempt/submission uncertainty: EMS/Broker Adapter; broker integration and execution contracts.
- Position lifecycle/protection: Position Management/ITME; position and ITME specifications.
- Risk reservation/authorization: Risk Authority; risk specification and database schema.
- Strategy/worker lifecycle: Strategy Fleet; fleet and strategy lifecycle specifications.
- Mission lifecycle: Command & Control; autonomous operations specification.
- Broker session: Broker Adapter; Capital.com authentication/session specification.
- Account reference: Account Boundary; account preservation invariant and broker integration specification.

The broker's own state is external fact. Airbase MUST NOT fabricate broker transitions or treat local command acceptance as broker confirmation.

## 6. Requirements traceability

Every normative requirement MUST have a stable requirement ID and map to:
- Product objective and requirement source.
- Owning domain, bounded context, service/module and accountable owner.
- Architecture component and relevant C4/deployment diagram.
- API command/query, event, schema and version (or explicit N/A rationale).
- Implementation package/file and target release (or not-yet-implemented status).
- UI route/screen and interaction (or explicit N/A rationale).
- Unit, property, contract, integration, end-to-end, security and failure tests as applicable.
- User/operator documentation and runbook.
- Acceptance criteria, evidence artifact, commit, CI run, environment and reviewer.
- Dependencies, risks, assumptions and unresolved decisions.

The existing `docs/governance/TRACEABILITY.md` and `SEVEN-DOMAIN-TRACEABILITY.md` remain the traceability authorities. Extend them rather than creating competing matrices. N/A is permitted only with a written rationale. A document link or test name alone is not evidence that implementation or verification occurred.

## 7. Change control and impact analysis

Any change to a requirement, architecture boundary, service responsibility, API, event, schema, state machine, permission, broker capability, UI action or operational procedure MUST include a change-impact record in its PR.

The author MUST identify:
- Change ID, reason, origin, owner and affected requirement IDs.
- Before/after behavior and compatibility classification.
- ADRs and architectural views affected.
- Services/modules, APIs, events, schemas/migrations and producers/consumers affected.
- State machines, risk invariants, IAM grants and failure modes affected.
- UI routes, help/manuals, alerts, dashboards and runbooks affected.
- Tests, fixtures, benchmarks, migration/replay and security reviews required.
- Rollout order, backfill/dual-version window, rollback/forward-fix limits.
- Assumptions, broker facts requiring verification, open decisions and approvals.

A change is not complete until all affected artifacts are updated in the same PR or explicitly sequenced dependent PRs with blocking references. No undocumented interface or hidden dependency may be introduced.

### 7.1 Mandatory review triggers

An ADR and architecture-owner review are required for changes to bounded contexts, service ownership, trust boundaries, consistency model, authoritative data, runtime topology, language/runtime, execution path, risk authority or recovery semantics.

Contract-owner review is required for API/event/schema/state-machine changes. Risk and security review are required for exposure, authorization, secrets, account/environment isolation or emergency-control changes. UI owner review is required when screen behavior or operator confirmation changes.

## 8. Diagrams, drawings and generated artifacts

Every diagram MUST declare an ID, title, view type (C4 context/container/component/deployment, sequence, state, ERD, data flow or UX flow), owner, source artifact, version/status and last-reviewed date. Diagrams are normative only when explicitly designated; otherwise they are explanatory views derived from canonical text/contracts.

Prefer text-based, diffable sources (Mermaid, PlantUML, DOT) stored in the repository. Exported SVG/PNG files MUST be reproducible from an identified source and MUST NOT become a second authority. Every architecture or contract change must trigger diagram impact review. Diagram nodes and edges must match service registry names, trust boundaries and data-flow permissions.

## 9. Cross-document consistency validation

CI MUST evolve in stages from presence/link checks to machine-checkable governance:
1. Required metadata and stable document IDs.
2. Internal links, anchors and unique IDs.
3. Registry references resolve to canonical documents and declared versions.
4. Requirement IDs are unique and traceability references resolve.
5. Service names, event names, API paths and schema IDs conform to naming rules.
6. Machine-readable OpenAPI/JSON Schema/AsyncAPI/DDL validation once those artifacts exist.
7. API/event compatibility checks against the last released contract.
8. Migration ordering/checksum and schema drift checks.
9. State-transition tables and event catalog cross-reference checks.
10. Diagram source/render consistency where automation is feasible.
11. Security invariant scans and forbidden account-lifecycle operation checks.
12. Evidence links and release-gate completeness checks.

CI MUST report what it actually validates. Until a check is implemented, the registry marks it **manual/pending**; do not imply it is automated. Warnings and waivers require owner, rationale, expiry and tracked issue. Critical safety or contract failures are blocking.

## 10. Testing, validation and acceptance baseline

Every production component MUST have risk-based validation across:
- Unit and property-based tests for domain rules, arithmetic, invariants and transition guards.
- Integration tests for persistence, outbox/inbox, transport and service boundaries.
- API/event contract tests for schema, compatibility, authorization and idempotency.
- End-to-end tests for operator, strategy, risk, OMS, broker and UI workflows.
- Broker adapter tests against verified official specifications and controlled DEMO fixtures.
- Market-data integrity tests for provenance, precision, gaps, staleness, duplicates, reordering and clock skew.
- State-machine/order lifecycle tests for every allowed/rejected transition.
- Risk authorization and concurrent exposure/reservation tests, including bypass attempts.
- Failure injection, crash/restart, recovery, replay, backup/restore and reconciliation tests.
- Security tests for identity, permissions, secret isolation, supply chain and threat mitigations.
- Performance/load/soak tests with named workloads, hardware, sample sizes and p50/p95/p99/max.
- UI interaction, accessibility, responsive, permission and visual regression tests.
- AI evaluations for groundedness, tool permission denial, prompt injection, unavailable models, auditability and safe fallback.
- Historical backtesting, walk-forward, simulation and paper-trading validation with immutable datasets, costs and reproducible seeds.

### 10.1 Mandatory critical scenarios

Acceptance suites MUST cover broker disconnect during submit; duplicate and out-of-order execution messages; delayed acknowledgements; partial fills; cancel/replace races; market-data interruption; incorrect/stale position state; concurrent strategy orders; risk limit breach; strategy crash; AI outage; emergency suspension failure; database/transport outage; restart and recovery; and reconciliation disagreement.

For ambiguous broker submission, the order enters `SUBMISSION_UNKNOWN`; no blind retry is allowed. Duplicate facts must be idempotent. Position truth remains broker-confirmed and reconciliation-driven. Stale or unavailable risk authority blocks new exposure.

## 11. Real-capital release prohibition

No real-money autonomous deployment may be approved until the applicable G0–G10 gates in `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md` pass with attributable evidence and independent engineering, risk, security and operations sign-offs. LIVE activation is a separate explicit operator action bound to the exact account, environment, release/configuration digest, strategy/instrument scope and risk limits.

This governance standard does not authorize LIVE trading, broker mutation, or account lifecycle operations. Capital.com DEMO and LIVE account existence/configuration MUST be preserved at all times. Emergency controls restrict Airbase-originated trading authorization only.

## 12. Review cadence and history

Owners review critical contracts, risk invariants, state machines and runbooks on every material change and at least once per release. All other normative documents are reviewed at least annually or when impacted. Git history is the immutable change record; material decisions and compatibility changes are summarized in the artifact's change history.

## 13. Definition of done for documentation changes

A documentation PR is complete only when:
- Canonical owner and authority are clear.
- IDs, versions, statuses and terminology are valid.
- No conflicting duplicate definition is introduced.
- Impacted architecture, contracts, schemas, events, states, diagrams, UI, tests, help and runbooks are updated or explicitly N/A.
- Traceability links requirement through implementation and verification.
- Assumptions and unresolved decisions are explicit.
- Local links and governance checks pass; manual checks are recorded.
- Reviewers and evidence are recorded; no release-readiness claim exceeds the evidence.

## 14. Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0-proposed | 2026-12-24 | Initial integrated documentation governance framework. |


## 9.1 Initial CI enforcement status

The initial static enforcement is introduced in `scripts/check_docs.py` and `scripts/check_doc_impact.py`:
- Required-document and local-link integrity.
- Controlled metadata fields and unique controlled document IDs.
- Unique requirement definitions at their source documents.
- Unique event contract IDs/types and event schema SemVer format.
- Unique canonical lowercase kebab-case service IDs and public REST method/path pairs.
- PR-base compatibility checks for public API route changes, event type/schema versions and logical database entity changes, enforcing SemVer major/minor rules.
- Canonical OMS/EMS state-machine references and required state/event identifiers.
- Canonical schema entity presence and explicit derivative/non-deployable backend DDL.
- PostgreSQL migration filename/sequence checks when the approved migration root exists.
- Structured change-impact fields on engineering pull requests.

The following remain explicitly **pending**, not passed: OpenAPI request/response payload compatibility; JSON Schema/AsyncAPI payload compatibility; physical migration root, migration checksums/runner/schema drift; generated diagram conformance; model-checked state transition consistency; runtime producer/consumer contract tests. The checks report these gaps instead of silently treating absent artifacts as success.

**Current acceptance:** CI must pass the implemented static checks on the latest PR head. Domain-owner approval and implementation/runtime evidence remain separate gates.

| 1.1.0-proposed | 2026-12-24 | Establishes finding-ID namespace isolation and cross-register traceability requirements. |
| 1.2.0-proposed | 2026-12-24 | Separates artifact lifecycle status from evidence-backed capability maturity and defines promotion criteria. |
