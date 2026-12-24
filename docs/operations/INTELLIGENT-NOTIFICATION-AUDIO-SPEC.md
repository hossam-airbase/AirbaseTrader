# Intelligent Event-Driven Notification and Audio Alert Specification

**Document ID:** AIRBASE-OPS-NOTIFY-001  
**Version:** 1.2.0-proposed  
**Status:** Proposed engineering baseline  
**Owner:** Notifications / Product Experience  
**Last reviewed:** 2026-12-24

## 1. Purpose

Deliver timely, actionable and trustworthy notifications across in-platform, desktop and audio channels. Notifications derive from canonical domain events; they inform operators but never authorize orders, change risk limits or substitute for broker-confirmed state.

## 2. Semantic event taxonomy

Never conflate:
1. **Signal:** strategy/AI detected or proposed an opportunity.
2. **Intent/approval:** trade intent passed a defined policy/approval stage.
3. **Order command:** OMS submitted/modified/cancelled a request.
4. **Broker acknowledgement:** broker accepted/rejected a command.
5. **Execution:** broker-confirmed fill, including partial fill.
6. **Position/account state:** reconciled position opened/changed/closed.

Each class has distinct event IDs, visual labels and audio patterns. A signal must never sound like an executed trade. Submitted is not acknowledged; acknowledged is not filled. A closed-position alert requires reconciled closure; otherwise report close requested/awaiting confirmation.

## 3. Event contract and delivery

Canonical notification event fields: notification_event_id, source_event_id, event_type, semantic_stage, schema_version, occurred_at, recorded_at, environment, scoped account_ref, instrument_ref, strategy_ref, optional trade_case_id/mission_id, severity, priority, dedupe_key, correlation_id, source_authority, state, payload and expiry.

Use domain outbox/event bus and idempotent consumers. Delivery is at-least-once with deduplication; do not promise exactly-once across desktop/audio channels. Preserve event and delivery timestamps. Replayed events are labeled replay and do not trigger live audio by default.

Priority:
- **P0 Critical:** active safety/infrastructure incident requiring operator attention.
- **P1 High:** material execution/risk/strategy state requiring prompt action.
- **P2 Normal:** completed trade lifecycle, strategy status or mission outcome.
- **P3 Informational:** signals, opportunity discovery and routine analytics.

Severity and priority are independent; escalation policy is versioned.

## 4. Required event/audio mapping

Provide distinct accessible sound patterns for:
- buy/sell signal generated;
- order submitted, broker acknowledged/rejected;
- buy/sell fill confirmed;
- position opened, modified, partially closed and closed after broker confirmation/reconciliation; protection state and reconciliation-required alerts remain distinct;
- profitable/loss-making trade closed after accounting finalization;
- unrealized P&L milestone (explicitly provisional);
- profit protection activated;
- stop/target/trailing change requested versus broker-confirmed;
- stop-loss/take-profit trigger and confirmed fill/closure;
- partial reduction/fill;
- critical risk, margin and drawdown warning;
- strategy activated/suspended/quarantined;
- broker disconnected/reconnected and reconciliation completed;
- execution failure/unknown outcome;
- emergency suspension command accepted and effective;
- mission completed.

Encode semantic stage first; direction, instrument or severity may be secondary cues. Never rely on pitch/color alone; provide text and visual equivalents.

## 5. Preferences and policy

Support per-event sound enablement, master/per-channel volume, mute and preview; sound profiles; accessible alternatives; priority filters; per-strategy/instrument/account/workspace rules; constrained declarative user rules (not arbitrary executable code); desktop/in-app channels; persistent inbox/history; grouping/deduplication; expiry, acknowledgement, snooze and escalation; quiet hours/focus modes with critical exceptions; and authorized deep links to position, chart, mission, trade reconstruction or system health.

Critical alerts cannot be discarded by ordinary filters or quiet hours. They route through separately configured critical policy with visible delivery status. Browser/OS mute, suspended tabs and denied permissions can prevent sound; show fallback and retain persistent alert.

## 6. Deduplication and escalation

Use stable dedupe_key from source event and semantic event. Group repeated symptoms within a policy window while preserving occurrence count, first/last timestamps and source references. Never collapse distinct fills, risk incidents or state transitions. Unacknowledged P0/P1 alerts may repeat or route to configured channels under rate limits; escalation never repeats broker commands. Resolve only on authoritative recovery/closure events. Reconnect does not imply order/position reconciliation is complete.

## 7. Architecture

- **Domain Event Adapters:** canonical events from Risk, OMS/EMS, Reconciliation, Strategy, Mission, Broker Health, Black Box and Portfolio.
- **Notification Policy Engine:** recipient scope, preferences, priority, quiet hours, dedupe, expiry and escalation.
- **Notification Store:** durable inbox, acknowledgement and delivery attempts.
- **Fanout Service:** authenticated in-app/desktop channels, bounded queues and retry.
- **Audio Renderer:** client-side semantic sound catalogue, volume and accessibility.
- **Deep-Link Resolver:** authorization at navigation time; no secrets or implicit access.
- **Preference Service:** versioned user/device/workspace settings and safe defaults.
- **Observability:** event-to-notification and notification-to-delivery latency, drops, duplicates, permission failures and escalation status.

Notifications are not synchronous dependencies of order execution. Notification outage cannot change Risk Authority decisions.

## 8. Visual presentation and navigation

Routine events use concise non-modal floating toasts. Critical alerts use persistent accessible presentation with explicit acknowledgement and current state. Include where available: instrument, strategy, severity/priority, event timestamp, environment/account scope, semantic stage, context, source status and deep link.

Show event and received times where latency matters. Use explicit text/icons, not color alone. Avoid obstructing charts/order controls; stack/group toasts and provide inbox history. Resolve deep links only after server-side authorization.

## 9. Security, privacy and reliability

Enforce account/environment permissions server-side; sanitize content and deep-link parameters; never include credentials, tokens or sensitive raw broker payloads. Bound payload size, queues, rules and retries. Use idempotency/dead-letter handling; expose failed delivery and safe retry. Device/browser permission and OS mute are observable limitations. Critical alerts cannot be silently suppressed by ordinary preferences. Notification acknowledgement does not clear the underlying incident absent a separate authorized incident command.

## 10. APIs and events

Proposed APIs: GET /notifications; GET /notifications/{id}; POST /notifications/{id}/acknowledge; POST /notifications/{id}/snooze; GET/PUT /notification-preferences; GET /notification-sounds/catalog; POST /notification-sounds/test.

Events: NotificationCreated, NotificationGrouped, NotificationDelivered, NotificationDeliveryFailed, NotificationAcknowledged, NotificationSnoozed, NotificationEscalated, NotificationResolved and NotificationPreferenceChanged.

## 11. Failure handling and acceptance

Verify distinct signal/order/ack/fill/position audio; dedupe without hiding distinct fills/incidents; quiet hours cannot suppress P0 routing; blocked audio permission creates visible fallback and persistent inbox record; deep links enforce account/environment authorization; reconnect does not clear incidents before health and reconciliation criteria; notification failure never changes order/risk behavior; test load, reconnect, browser suspension, offline recovery, dead-letter handling and escalation rate limits; verify screen-reader, keyboard, non-audio and reduced-motion accessibility; replayed events do not create misleading live alerts.

## 12. Reverse-engineering evaluation

Evaluate:
- **NautilusTrader:** event bus/message types and telemetry hooks; assess ordering and service coupling.
- **LEAN:** algorithm/transaction notifications and logging; assess semantics, synchronous-path coupling and extensibility.
- **Freqtrade:** webhook/notification callbacks; assess delivery guarantees, secrets, dedupe and operator UX.
- **Hummingbot:** event listeners, logger/notifier and executor events; assess async fanout, backpressure and failure isolation.

Pin commit; inspect SPDX/license, dependencies/advisories, security posture, taxonomy, delivery/retry semantics, test coverage, operational burden and adaptation cost. No dependency adoption without ADR.

## 13. Traceability

Canonical requirements: REQ-NOT-001 through REQ-NOT-012 in SRS. Related: REQ-BBX-*, REQ-OPS-*, REQ-UX-*, REQ-MOD-*, REQ-EXE-*, REQ-RSK-* and incident-response, broker-health and Black Box specifications.


## 14. Detailed implementation package

This document remains the parent notification architecture overview. Implementation detail is decomposed into the following normative companion specifications:

1. [Notification Architecture and Canonical Event Taxonomy](NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md) — component ownership, canonical event envelope, semantic stages, persistence, provenance and failure isolation.
2. [Notification Priority, Escalation and Delivery Policy](NOTIFICATION-PRIORITY-ESCALATION-AND-DELIVERY.md) — P0–P3 classification, severity, routing, quiet hours, deduplication, escalation state and retry.
3. [Audio Alert Catalog and Semantic Sound Mapping](AUDIO-ALERT-CATALOG-AND-SOUND-MAPPING.md) — stable sound IDs, semantic patterns, playback arbitration, accessibility and asset governance.
4. [Visual Notification, Inbox and Accessibility](VISUAL-NOTIFICATION-AND-ACCESSIBILITY-SPEC.md) — notification cards, persistent inbox, deep links, WCAG target, responsive behavior and privacy.
5. [Notification API, Event and Preference Contracts](NOTIFICATION-API-AND-PREFERENCE-CONTRACTS.md) — REST/stream resources, schemas, idempotency, concurrency, preference precedence and authorization.

The companion documents expand REQ-NOT-001–026. In any conflict, source-domain truth, system invariants and approved ADRs take precedence; resolve documentation conflicts with an ADR rather than silently changing semantics.


## 15. Reference-engine evidence

The pinned component review is maintained in [Notification Reference-Engine Component Review](../research/NOTIFICATION-REFERENCE-ENGINE-COMPONENT-REVIEW.md). It records source revisions, concrete implementation/test paths, license screening, fit, operational risks and explicit non-adoption decisions. No upstream test execution, SBOM or vulnerability scan is claimed by that review.


## 12. Canonical position source events

Position/audio semantics consume AIR-EVT-POS-001..008 from EVENT-CONTRACTS. A sound ID is a presentation asset identifier, not a source event type. A close sound is permitted only for AIR-EVT-POS-005 (`position.closed`) after broker-confirmed zero quantity and current reconciliation. AIR-EVT-POS-006/007/008 must remain distinguishable from closure. Replayed events are silent by default and cannot sound as current live events.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.2.0-proposed | 2026-12-24 | Aligns notification/audio semantics with canonical position fact events and confirmed-close requirements. |
