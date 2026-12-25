# Canonical Interface, Schema and State-Machine Registry

**Document ID:** AIRBASE-GOV-REG-001  
**Version:** 1.8.0-proposed  
**Status:** Proposed; machine-readable contract artifacts and automated compatibility gates pending  
**Owner:** Engineering Governance with domain contract owners  
**Last reviewed:** 2026-12-24  
**Applicable baseline:** Airbase Trader Pro engineering baseline 1.x

## 1. Purpose

This registry identifies the authoritative home, owner, lifecycle status and version policy for each contract family. It is an index, not a second definition of payloads or semantics. The canonical contract document remains the source of field-level truth.

## 2. Contract version policy

Use independent semantic versions per contract family. MAJOR denotes incompatible semantic/wire/storage change; MINOR denotes compatible additive change; PATCH denotes compatible correction/clarification. Each contract MUST record a stable ID, version, status, owner, consumers, compatibility policy and evidence. Proposed versions are not production release guarantees.

Machine-readable OpenAPI, JSON Schema, AsyncAPI and migration artifacts SHOULD be added alongside the human-readable definitions as implementation begins. Until present, registry entries explicitly remain human-reviewed/proposed.

## 3. API contract registry

Interface classification and caller/provider trust boundaries are indexed in [INTERFACE-BOUNDARY-REGISTRY.md](INTERFACE-BOUNDARY-REGISTRY.md).

| Contract family | Canonical authority | Current declared baseline | Owner | Status / required validation |
|---|---|---|---|---|
| Client and internal HTTP API | `docs/interfaces/API-CONTRACTS.md` | `AIR-API-001 / 1.3.0-proposed`; route prefix `/api/v1` | API Platform | Proposed; OpenAPI generation and compatibility tests pending |
| Backend internal protocols | `docs/backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md` | See owning document | Backend Platform | Proposed; protocol-to-canonical mapping review required |
| Broker adapter port | `docs/backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md` and `docs/broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md` | See owning documents | Broker Integration | Proposed; adapter contract tests and broker verification required |
| Capital.com REST/WebSocket mapping | `docs/broker/CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md` and capability/session specifications | Broker revision must be recorded per evidence | Broker Integration | VERIFY_AGAINST_BROKER_SPEC; never infer live capability from this registry |
| AI inference and agent communication | `docs/ai/INFERENCE-API-CONTRACTS.md`, `AGENT-COMMUNICATION-CONTRACTS.md` | See owning documents | AI Platform | Proposed; permission, schema and provider-failure tests pending |
| Notification API | `docs/operations/NOTIFICATION-API-AND-PREFERENCE-CONTRACTS.md` | See owning document | Operations Platform | Proposed; consumer compatibility and delivery tests pending |
| UI/backend state | `docs/frontend/STATE-MANAGEMENT-AND-UI-BACKEND-CONTRACTS.md` | See owning document | Frontend Platform | Proposed; route/action/permission contract tests pending |

## 4. Event contract registry

| Event family | Canonical authority | Declared envelope baseline | Owner | Required controls |
|---|---|---|---|---|
| Platform event envelope and core catalogue | `docs/interfaces/EVENT-CONTRACTS.md` | `AIR-IF-EVENT-001 / 2.3.0-proposed`; per-event `schema_version: 1.0.0-proposed` baselines | Event Platform | Proposed taxonomy; machine-readable schemas and compatibility CI pending |
| Broker execution and reconciliation | `docs/interfaces/EVENT-CONTRACTS.md` plus broker execution specification | Registered AIR-EVT-BRK-001..004; `1.0.0-proposed` | Broker Integration / OMS | Duplicate/out-of-order/partial/ambiguous execution tests |
| Market data and quality | Event catalogue plus `docs/markets/DATA-CATALOG.md` and data architecture | Registered AIR-EVT-MKT-001..004; `1.0.0-proposed` | Market Data | Provenance, freshness, gaps, precision and replay |
| Risk authorization and reservation | Event catalogue plus Risk Engine specification | Registered AIR-EVT-RSK-001..003; `1.0.0-proposed` | Risk Authority | Atomicity, policy version binding, denial and stale-state tests |
| Strategy/mission lifecycle | Event catalogue plus fleet/autonomous operations specifications | Registered AIR-EVT-STR-001..002; `1.0.0-proposed` | Fleet / Control | Transition legality, grant revocation and replay |
| Audit/evidence | Event catalogue plus Black Box Trade Recorder specification | Registered AIR-EVT-AUD-001; `1.0.0-proposed` | Black Box | Append-only evidence, hash verification and reconstruction |

Event names are immutable facts, not command names. A breaking payload change requires a new major schema version or a new event type with an explicit migration/consumer plan. Do not change the meaning of an existing event under the same version.

## 5. Database and data-schema registry

| Schema family | Canonical authority | Current declared baseline | Owner | Status / required validation |
|---|---|---|---|---|
| Core transactional logical schema and migration authority | `docs/data/SCHEMA-SPECIFICATION.md` | `AIR-DATA-SCHEMA-001 / 2.4.0-proposed`; proposed PostgreSQL migration root `database/migrations/postgresql/` | Data Platform | Canonical logical model proposed; physical migration directory does not yet exist |
| Backend storage topology and DB implementation guide | `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` | `AIRBASE-BE-DATA-001 / 1.1.0-proposed` | Data Platform | Derivative; illustrative DDL only, no independent schema authority |
| Market data/catalog schema | `docs/markets/DATA-CATALOG.md`, `docs/markets/INSTRUMENT-MODEL.md`, `docs/data/DATA-ARCHITECTURE.md` | See owning documents | Market Data | Proposed; provenance/precision/retention validation pending |
| Portfolio/accounting ledger | `docs/trading/PORTFOLIO-ACCOUNTING.md` | See owning document | Portfolio Accounting | Proposed; accounting golden fixtures and broker reconciliation pending |
| Audit/evidence store | `docs/audit/BLACK-BOX-TRADE-RECORDER-SPEC.md` | See owning document | Black Box | Proposed; append-only/tamper/restore evidence pending |
| Research datasets and manifests | `docs/quant/BACKTESTING-ARCHITECTURE.md`, `docs/quality/DETERMINISTIC-SIMULATION.md` | See owning documents | Research Platform | Proposed; immutable manifest and replay checks pending |

Schema changes require immutable migration IDs, ordering, checksums, lock/availability analysis, backfill strategy, compatibility window, rollback/forward-fix plan and restore testing. Broker facts and Airbase projections must remain distinguishable. Broker account references and financial evidence must not be cascade-deleted.

## 6. State-machine registry

| State machine | Canonical owner | Authority documents | Critical invariants |
|---|---|---|---|
| OMS order lifecycle | OMS | `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md`; API projection in `docs/interfaces/API-CONTRACTS.md` | Public order state; ACK is not fill; unknown outcome blocks dispatch until reconciliation and fresh authorization |
| EMS execution-attempt lifecycle | EMS / Broker Adapter | `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md`; broker mapping in `docs/broker/CAPITAL-COM-EXECUTION-AND-POSITION-SYNC-SPEC.md` | Immutable attempt; no blind resend; asynchronous ack and ambiguous submit reconcile before new attempt |
| Risk decision/reservation | Risk Authority | `docs/quant/RISK-ENGINE-SPECIFICATION.md`, schema specification | Atomic reservation; policy/request digest binding; stale state fails closed |
| Position/protection | Position Management / Reconciliation | `docs/trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md`; projections in `docs/data/SCHEMA-SPECIFICATION.md`; management proposals in ITME specs | Broker-confirmed position truth; separate NETTING/HEDGING/UNKNOWN semantics; desired vs confirmed protection distinguished |
| Strategy/worker lifecycle | Strategy Fleet | Strategy lifecycle and engine specifications | Immutable artifact; scoped grants; quarantine/revocation behavior |
| Mission lifecycle | Command & Control | `docs/architecture/AUTONOMOUS-OPERATIONS-SPEC.md` | Explicit approvals, resource budgets and auditable transitions |
| Broker session | Broker Adapter | Capital.com authentication/session specification | Session expiry/reconnect and rate-limit behavior; broker facts verified |
| Account reference | Account Boundary | Master mandate, SAD and broker integration spec | Preserve broker account existence/configuration; Airbase permission is separate |

Each owning document must contain the complete transition table and tests. The registry does not replace those definitions.

## 7. Service and ownership registry

The canonical service/module catalogue is `docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md`; stable lowercase kebab-case service IDs are used in deployment, workload identity, telemetry and contract ownership, while display names remain explanatory. C4 and deployment views must map to these IDs. Each service entry must declare its owner, aggregate authority, APIs, emitted/consumed events, data access, secrets, dependencies, failure policy, SLO, runbook and recovery evidence. A module must not be described as an independently deployed microservice unless deployment topology confirms it.

## 8. Known reconciliation items

- Position event catalogue is extended in EVENT-CONTRACTS `AIR-EVT-POS-001..008`; all payloads remain proposed pending machine-readable schemas and producer/consumer tests.
- AIR-DB-001 relational entity concepts map to SCHEMA-SPECIFICATION field-level entities; any name/field divergence must be resolved in SCHEMA-SPECIFICATION, not by adding a parallel table.

DOC-004 establishes the interface classification in [INTERFACE-BOUNDARY-REGISTRY.md](INTERFACE-BOUNDARY-REGISTRY.md); public REST, internal application operations, worker/AI protocols, events, WebSocket and adapter-private BrokerPort are explicitly distinguished. Runtime enforcement and negative tests remain pending.

These are governance review findings, not assertions that runtime defects exist:
1. DOC-003 establishes `docs/data/SCHEMA-SPECIFICATION.md` as the canonical logical schema and proposes `database/migrations/postgresql/` as the sole physical migration root. The root is not present; physical migration implementation, full DDL, RLS and migration CI remain pending.
2. Reconcile API inventory in `docs/interfaces/API-CONTRACTS.md` with backend protocol and broker internal messaging documents; mark public, internal and adapter-private surfaces distinctly.
3. DOC-002 establishes canonical transport names and per-event schema version baselines in [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md). Machine-readable schemas, frozen producer/consumer contracts and compatibility tests remain pending.
4. DOC-001 is addressed by the canonical [OMS/EMS state-machine specification](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md); domain/API/broker documents now reference it. UI/operator state labels and implementation tests remain to be mapped and verified.
5. Record official Capital.com specification revision, account/region/instrument scope and DEMO evidence for every capability; use VERIFY_AGAINST_BROKER_SPEC where unverified.
6. Introduce machine-readable contract files and compatibility checks only when the owning contract has been reviewed and frozen; do not generate code from ambiguous proposed definitions.

## 9. Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0-proposed | 2026-12-24 | Initial canonical registry and reconciliation backlog. |
| 1.2.0-proposed | 2026-12-24 | Updates event/schema versions and registers canonical position lifecycle state and entity mapping. |
| 1.3.0-proposed | 2026-12-24 | Updates the logical schema registry to AIR-DATA-SCHEMA-001 version 2.3.0 after cross-document field reconciliation. |
| 1.4.0-proposed | 2026-12-24 | Registry links to AIR-NT-RE-002/AIR-NT-COMPAT-001 now reference the RC11 pinned source revision and 41-test compatibility plan. |
| 1.5.0-proposed | 2026-12-24 | Updates the schema authority registry to logical schema version 2.4.0 after final key-attribute reconciliation. |
| 1.6.0-proposed | 2026-12-24 | Updates public API contract version to 1.3.0 and records canonical position projection/management boundaries. |
| 1.7.0-proposed | 2026-12-24 | Updates event catalogue to 2.2.0 after canonical event-type grammar validation. |
| 1.8.0-proposed | 2026-12-24 | Aligns event catalogue registry to version 2.3.0 after prose/type consistency correction. |
