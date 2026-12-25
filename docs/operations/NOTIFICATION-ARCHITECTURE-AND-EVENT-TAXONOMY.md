# Notification Architecture and Canonical Event Taxonomy

**Document ID:** AIRBASE-OPS-NOTIFY-002  
**Version:** 1.1.2-proposed  
**Status:** Proposed notification architecture; payload schemas and delivery tests pending  
**Owner:** Notifications / Event Platform  
**Last reviewed:** 2026-12-24

## 1. Scope and invariants

This specification defines canonical event ingestion, semantic classification, policy evaluation, durable inbox creation, recipient resolution, channel fanout, acknowledgement and resolution projections. Notifications are advisory infrastructure and MUST NOT be a synchronous dependency of Risk Authority, OMS/EMS, broker execution, accounting or position management.

Normative terms MUST, MUST NOT and SHOULD are requirements.

1. Delivery, loss, delay, acknowledgement or preference changes MUST NOT change trading, risk, broker or accounting state.
2. Source authority and semantic stage MUST be preserved. Signal is not approval; submission is not broker acknowledgement; acknowledgement is not fill; close request is not reconciled flatness.
3. Only authoritative source events establish order, execution, position, protection and accounting facts. AI/strategy events are recommendations, detections or proposals only.
4. Every notification is scoped to tenant, recipient and workspace; account-specific events additionally carry environment and account scope. Authorization is enforced server-side at read, delivery and deep-link resolution.
5. Delivery is at-least-once with idempotent consumers. Exactly-once delivery across channels is not promised.
6. Replay is labelled and silent by default. Replayed events cannot masquerade as current live events.
7. Notification operations MUST NOT disable, close, deactivate, reconfigure or mutate the existence/configuration of DEMO or LIVE broker accounts.
8. Notification failure MUST NOT change Airbase trading permissions or issue broker commands.

## 2. Bounded-context architecture

    Domain sources -> Transactional outbox -> Event adapters -> Schema/provenance validator
       -> Classification and policy engine -> Durable notification store
       -> Recipient/preference resolver -> Channel fanout
          -> In-app inbox / Desktop-push / Audio renderer
       -> Escalation scheduler -> Fanout
    Notification store -> Metrics, audit and dead-letter queue
    Deep-link resolver -> Server-side authorization -> Authorized target

| Component | Owns | Explicitly does not own |
|---|---|---|
| Domain adapters | Mapping source event versions to canonical events | Source-domain truth |
| Validator | Schema, provenance, scope and temporal validation | Business policy mutation |
| Policy engine | Class, priority, severity, routing, grouping and expiry | Risk authorization or order commands |
| Notification store | Inbox state, dedupe and delivery metadata | Orders, positions or accounting ledger |
| Preference service | Versioned user/device/workspace presentation settings | Critical-policy suppression |
| Fanout | Per-channel attempts, retry and channel health | Notification truth or execution state |
| Audio renderer | Playback from approved semantic catalogue | Classification or alert suppression |
| Escalation scheduler | Due escalation actions and acknowledgement timers | Broker or trading commands |
| Deep-link resolver | Authorized navigation target resolution | Authorization by possession of a URL |

A modular monolith is acceptable initially if module boundaries and data ownership are enforced. Extract services only when measured throughput, isolation or operational requirements justify it. No microservice mandate is implied.

## 3. Canonical event envelope

The source event type and schema version MUST be registered in [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md). This document owns notification classification, routing and delivery semantics only; it does not define a competing domain event catalogue.

| Field | Type | Required | Rule |
|---|---|---:|---|
| notification_event_id | UUID | yes | Canonical event identity |
| source_event_id / source_event_type | string | yes | Immutable source identity and type |
| schema_version | string | yes | Governed schema revision |
| semantic_class | enum | yes | SIGNAL, INTENT, ORDER, BROKER_ACK, EXECUTION, POSITION, RISK, SYSTEM, STRATEGY, MISSION, ACCOUNTING |
| semantic_stage | enum | yes | DETECTED, PROPOSED, AUTHORIZED, SUBMITTED, ACKNOWLEDGED, REJECTED, PARTIALLY_FILLED, FILLED, RECONCILED, RESOLVED, UNKNOWN |
| occurred_at / recorded_at | RFC3339 UTC | yes | Source time and Airbase receipt time |
| source_authority | enum | yes | STRATEGY, AI, RISK, OMS, EMS, BROKER, RECONCILIATION, ACCOUNTING, PLATFORM, OPERATOR |
| tenant_id / recipient_scope | opaque IDs | yes | Trusted authenticated context |
| environment / account_ref | enum/ref | conditional | DEMO, LIVE, SIMULATION, BACKTEST, NONE; masked scoped reference |
| instrument_ref / strategy_ref | canonical refs | optional | Never display-name-only identity |
| correlation_id / causation_id | UUID/string | yes | End-to-end lineage |
| severity / priority | enums | yes | Independent dimensions |
| dedupe_key | string | yes | Deterministic per transition and recipient scope |
| payload | typed allow-listed object | yes | Bounded, sanitized and validated |
| expires_at | RFC3339/null | yes | Unresolved critical incidents do not expire |
| replay | boolean | yes | Replay is explicitly marked |

Unknown event types are quarantined or shown as unclassified generic information. They MUST NOT inherit privileged routing or a misleading sound. Invalid source authority is quarantined with an operational diagnostic, not presented as a trade fact.

## 3.1 Source-event registration status

The position-event rows in Section 4 are notification mappings, not a competing source-event registry. At this revision, only `AIR-EVT-POS-001` / `position.reconciled` is present in the canonical [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md). `AIR-EVT-POS-002` through `AIR-EVT-POS-008` and their listed source event types are proposed mappings pending registration and approval by the Event Platform and Position domain owners. They MUST NOT be treated as approved producer contracts or assumed to be emitted until the canonical event registry defines their stable IDs, schemas, owners, producers, versioning and compatibility policy. Unknown/unregistered source types remain quarantined under Section 3.

## 4. Event taxonomy and wording

| Class | Examples | Allowed stages | User-facing wording |
|---|---|---|---|
| SIGNAL | Buy/sell opportunity, regime change | DETECTED | Signal detected |
| INTENT | Trade proposal, approval | PROPOSED, AUTHORIZED, REJECTED | Proposed / authorized |
| ORDER | Create, amend, cancel request | SUBMITTED, UNKNOWN | Order submitted / outcome unknown |
| BROKER_ACK | Broker accepted/rejected request | ACKNOWLEDGED, REJECTED | Broker acknowledged / rejected |
| EXECUTION | Partial/full fill | PARTIALLY_FILLED, FILLED | Partially filled / fill confirmed |
| POSITION | Reconciled open/change/close | RECONCILED, UNKNOWN | Position reconciled open/changed/closed |
| RISK | Margin, drawdown, limit, protection | DETECTED, RESOLVED | Risk warning / recovered |
| SYSTEM | Broker disconnect, service degradation | DETECTED, RESOLVED | Disconnected / degraded / recovered |
| STRATEGY | Activate, suspend, quarantine | PROPOSED, AUTHORIZED, RECONCILED | Requested / active / suspended |
| MISSION | Mission lifecycle | PROPOSED, RECONCILED | Started / completed |
| ACCOUNTING | Realized result finalized/corrected | RECONCILED | Accounting finalized / corrected |

A source event MUST NOT skip a stage to simplify wording. If evidence is insufficient, retain the last verified stage or use UNKNOWN. Position-closed requires reconciled flatness for the relevant scope. A stop amendment request differs from broker-confirmed protection. Unrealized P&L is always provisional.

## 5. Processing and consistency

1. Source service commits domain event and outbox row atomically.
2. Adapter validates schema, authority, recipient scope, timestamps and payload.
3. Consumer deduplicates by source identity, semantic stage and recipient scope.
4. Policy decision stores priority, severity, routing, expiry, grouping and policy version.
5. Notification and delivery work item commit atomically.
6. Fanout records each channel attempt independently.
7. User acknowledgement is a separate actor-attributed transition.
8. Resolution is driven only by authoritative recovery/closure events.

Out-of-order events are retained; sequence is respected per source aggregate where available. Corrections are new events referencing the corrected event. Replay uses an isolated replay namespace and cannot trigger live audio by default.

## 6. Persistence and indexes

Minimum entities: notification_event (immutable source/provenance); notification (recipient inbox and policy snapshot); notification_group (member IDs/count/first-last times); notification_delivery (channel attempts); notification_acknowledgement (actor/time); notification_preference (versioned); notification_escalation (policy version/due/attempt); transactional outbox and inbox.

Index recipient plus created_at descending; recipient plus status and priority; dedupe key plus recipient scope; and next_attempt_at plus delivery state. Store UTC timestamps and schema versions. Retention, legal hold and purge periods are deployment/legal decisions and require an approved policy.

## 7. Failure handling

- Invalid event: quarantine; do not emit misleading alert.
- Duplicate event: return prior result; do not create duplicate notification.
- Notification store unavailable: source outbox retains event; source-domain transaction remains independent.
- Fanout unavailable: durable backlog, bounded retry and visible dead-letter state.
- Client offline: durable inbox and cursor-based resume on reconnect.
- Preference service unavailable: safe defaults; critical routes remain enabled.
- Scheduler unavailable: recover overdue escalation from persisted due time; idempotency prevents duplicates.
- Clock skew: preserve source and receipt timestamps; use trusted server clock for timers.
- Deep-link authorization failure: deny without disclosing inaccessible resource existence.

## 8. Security and observability

Authenticate APIs and streams. Authorize every read, delivery, acknowledgement, preference update and deep-link resolution by tenant/user/workspace/environment/account scope. Sanitize content, enforce payload/queue/rule bounds and rate limits. Never include passwords, API keys, CST/X-SECURITY-TOKEN, cookies or unnecessary personal data in notifications, audio, push payloads, logs or metrics. Push payloads contain only generic text and opaque reference; fetch details after authenticated launch.

Measure source-to-ingest, ingest-to-store, store-to-channel and end-to-end latency; accepted/rejected/quarantined/deduplicated counts; channel failure; backlog age; retry/DLQ; escalation lateness; permission/audio failures. Avoid high-cardinality account, user, symbol or notification labels in metrics.

## 9. Acceptance

- Property tests prove notification modules cannot invoke execution, broker, risk mutation or account-lifecycle ports.
- Contract tests preserve source authority and stage wording for all event classes.
- Duplicate/out-of-order/correction/replay events do not invent state or erase distinct fills.
- Cross-user, cross-tenant, cross-workspace, DEMO/LIVE and account-scope negative tests pass.
- Outbox, store, fanout, scheduler and client reconnect recover without losing durable records.
- XSS, URL injection, IDOR, payload leakage, rate-limit and push-minimization tests pass.
- Load tests prove bounded queues/backpressure and eventual recovery under declared burst profile.
- Every notification has a non-audio, non-color-only equivalent.

## 10. Reverse-engineering protocol

Inspect pinned versions and exact components:
- NautilusTrader: event/message bus, event IDs, ordering, clock/replay and telemetry.
- LEAN: algorithm event/notification and transaction-handler boundaries; synchronous-path coupling.
- Freqtrade: notification/webhook dispatch, callback failure, secrets and retry semantics.
- Hummingbot: event listeners, logger/notifier, executor events, async supervision and backpressure.

For every candidate record repository URL, immutable commit SHA, exact paths, SPDX/license and transitive licenses, relevant tests and command/results, security advisories/SBOM, failure behavior, operational burden, adaptation cost and fit. Findings are valid only for the inspected revision and date. No code copy or runtime dependency is authorized; adoption requires ADR, license/security review and focused test evidence.

## 11. Traceability

Implements REQ-NOT-001–026, REQ-GOV-003, REQ-GOV-006–007, REQ-AUD-001–004 and applicable REQ-UX requirements. Acceptance requires exact code commit, schema version, automated test run and retained operational evidence.


## 12. Canonical position event mapping

Position notifications consume the source event catalogue; this document owns only classification and delivery. The mapping is:

| Source event ID | Source event type | Notification meaning | Required evidence / rule |
|---|---|---|---|
| AIR-EVT-POS-001 | `position.reconciled` | Position snapshot refreshed | Notify only when a meaningful state/projection change occurred; retain source watermark. |
| AIR-EVT-POS-002 | `position.opened` | Position opened | Broker-confirmed opening fact and reconciled position identity. |
| AIR-EVT-POS-003 | `position.modified` | Position/protection modified | Broker-confirmed attribute change; requested value alone is not active. |
| AIR-EVT-POS-004 | `position.partiallyclosed` | Position partially closed | Confirmed closing execution and residual quantity. |
| AIR-EVT-POS-005 | `position.closed` | Position closed — reconciled | Broker-confirmed zero remaining quantity and current reconciliation only. |
| AIR-EVT-POS-006 | `position.reconciliationrequired` | Position state requires reconciliation | Preserve discrepancy scope; escalate by risk/exposure policy. |
| AIR-EVT-POS-007 | `position.correction.applied` | Position/ledger correction applied | Show correction lineage and original broker fact reference. |
| AIR-EVT-POS-008 | `position.protectionstatechanged` | Protection state changed | Distinguish requested, unknown, rejected and ACTIVE_CONFIRMED. |

AI/strategy proposals and OMS/EMS acknowledgements are separate semantic sources and MUST NOT be mapped to broker-confirmed position notifications.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Maps canonical AIR-EVT-POS-001..008 to notification semantics without duplicating domain event ownership. |


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Maps canonical position event family to notification semantics. |
| 1.1.1-proposed | 2026-12-25 | Corrects a literal escaped-newline defect in the canonical event envelope section; no event semantics changed. |


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.2-proposed | 2026-12-25 | Clarifies that AIR-EVT-POS-002..008 are proposed notification mappings, not registered source-event contracts; only AIR-EVT-POS-001 is currently in EVENT-CONTRACTS. |
