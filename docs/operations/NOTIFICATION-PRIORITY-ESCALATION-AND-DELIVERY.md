# Notification Priority, Escalation and Delivery Policy

**Document ID:** AIRBASE-OPS-NOTIFY-003  
**Version:** 1.1.0-proposed  
**Status:** Proposed deterministic policy; operator severity mapping and delivery tests pending  
**Owner:** Notifications / Site Reliability Engineering  
**Last reviewed:** 2026-12-24

## 1. Policy model

Priority is urgency/routing; severity is impact. They are independent. A high-severity historical event may be low priority after resolution; a moderate event may be urgent when time-critical. Evaluation is deterministic for event, recipient, policy version and trusted evaluation time. Persist policy version and decision reason codes.

| Priority | Meaning | Presentation | Delivery | Acknowledgement |
|---|---|---|---|---|
| P0 Critical | Immediate safety, security, isolation or platform-control incident | Persistent high-salience banner and inbox | In-app plus eligible configured critical channels/audio | Required; escalate until acknowledged/resolved |
| P1 High | Material execution, risk, broker connectivity or strategy event | Persistent prominent item and inbox | In-app plus configured desktop/push/audio | Policy-required |
| P2 Normal | Confirmed lifecycle, strategy or mission outcome | Toast and inbox | In-app; optional sound | Optional |
| P3 Informational | Signals, opportunity discovery and routine analytics | Grouped feed | Inbox/feed; sound off by default | Not required |

Severity enum: CRITICAL, ERROR, WARNING, INFO, DEBUG. Unknown severity displays as WARNING but cannot grant P0 without a trusted rule.

## 2. Initial classification matrix

| Event | Default priority | Constraint |
|---|---|---|
| Hard risk breach / imminent margin danger | P0 | Trusted Risk Authority event |
| Security breach or environment-isolation violation | P0 | Do not expose sensitive details |
| Airbase emergency suspension effective | P0 | Only after controller confirms Airbase restriction effective |
| Broker disconnected while exposure exists | P0/P1 | P0 if critical action impaired; otherwise P1 |
| Unknown order submission outcome | P1; policy may raise P0 | Say unknown; never say failed/filled |
| Broker order rejection | P1 | Preserve rejection authority and reason class |
| Confirmed partial/full fill | P1/P2 | Materiality policy; never dedupe distinct fills |
| AIR-EVT-POS-002 position.opened / AIR-EVT-POS-005 position.closed | P1/P2 | Broker-confirmed fact; close requires zero quantity and current reconciliation |
| AIR-EVT-POS-006 position.reconciliationrequired | P0/P1 | Unresolved position discrepancy; severity based on exposure/risk |
| AIR-EVT-POS-007 position.correction.applied | P1 | Correction lineage and ledger impact must be visible |
| AIR-EVT-POS-008 position.protectionstatechanged | P0/P1 | Missing/rejected protection escalates according to deterministic Risk policy |
| Protection amendment rejected/unconfirmed | P1 | Requested differs from broker-confirmed |
| Strategy quarantined for safety | P1 | State policy action |
| Normal strategy transition / mission complete | P2 | Completion does not imply profitability |
| Realized P&L finalized | P2 | Accounting-authoritative |
| Unrealized P&L threshold | P3/P2 | Provisional; hysteresis/cooldown |
| Buy/sell signal | P3 | Signal only |
| Routine analytics update | P3 | Group; audio off by default |
| Replay event | Stored priority with REPLAY label | No live audio/escalation by default |

Final assignments are approved by operations/risk owners. User preferences cannot alter source authority, stage, severity or priority.

## 3. Policy decision output

The policy engine returns priority, severity, required channels, recipient scope, acknowledgement requirement/deadline, grouping mode, dedupe window, expiry, escalation policy ID/version, quiet-hours behavior, replay behavior, reason codes and policy digest. Account-specific alerts route only to users authorized for that account/environment. Do not broadcast to all workspace users by default.

## 4. Quiet hours and filters

Quiet hours may defer P2/P3 sound and non-urgent push. They MUST NOT suppress P0 visual routing, critical inbox persistence or mandatory escalation. P1 may be deferred only when organization policy explicitly permits it. Filters cannot hide P0/security incidents, suppress distinct fills or risk incidents, disable persistence/audit, or alter trading mode, permissions, risk limits or account configuration.

## 5. Escalation state machine

    CREATED -> DELIVERING -> DELIVERED
                    |             |
                    v             v
             DELIVERY_DEGRADED  ACKNOWLEDGED
                    |             |
                    v             v
              ESCALATION_DUE -> ESCALATED
                    |             |
                    +-------> RESOLVED

Acknowledgement means an authorized user has seen/accepted review responsibility; it does not resolve the source incident. Only an authoritative source resolution event sets RESOLVED. Acknowledged-but-unresolved P0 remains visible.

| Rule | Initial action | Timer | Escalation | Stop condition |
|---|---|---|---|---|
| P0 | Immediate persistent inbox/banner and eligible channels | Immediate; reminder interval configured | Repeat visual reminder; notify secondary on-call/operator group; approved alternate channel | Acknowledged AND authoritative resolution, or evidence-backed incident closure |
| P1 | In-app and configured channels | Configurable deadline | Re-notify owner; route to secondary group if unacknowledged | Acknowledgement or source resolution per event policy |
| P2 | Inbox/toast | None by default | Optional digest | Expiry or resolution |
| P3 | Grouped feed | None | None | Expiry or resolution |

Timer values are environment policy, not hard-coded promises. Each environment defines and tests them before production. Escalation idempotency key is notification ID + policy version + step. Retry exhaustion becomes visible delivery-degraded/DLQ state; it never silently discards an alert.

## 6. Deduplication and grouping

Deduplicate redelivery of the same source transition. Group only when semantic class, scope, instrument/strategy context, priority and grouping key match. Never group away distinct fills, order IDs, execution IDs, risk incidents, broker rejection/unknown outcomes or position transitions. Preserve all members, count, first/last time and source references. A new occurrence after resolution creates a new incident generation.

## 7. Retry, backpressure and channels

Retry delivery only, never source-domain commands. Use bounded exponential backoff with jitter, provider concurrency caps and maximum attempt/age budget. Respect provider Retry-After where supported (VERIFY_AGAINST_PROVIDER_SPEC). Circuit-break failing providers; retain inbox as primary fallback. Queue capacity and retry budget require load-test evidence. Under overload, coalesce eligible P2/P3 only; P0/P1 durable records remain retained and backlog is surfaced.

| Channel | Evidence | Limitation |
|---|---|---|
| In-app | Persisted item and authenticated client fetch/stream receipt | Client may be offline |
| Desktop | OS/provider acceptance if observable | Focus/mute/permission may suppress |
| Push | Provider acceptance result | Not proof of human receipt |
| Audio | Renderer playback attempt and capability state | Not proof user heard it |
| Email/SMS optional | Provider accepted/failed | Delivery/reading not guaranteed |

Never label provider acceptance as human receipt. Status vocabulary: QUEUED, ACCEPTED_BY_PROVIDER, DISPLAYED_IF_OBSERVABLE, FAILED, BLOCKED_PERMISSION, UNAVAILABLE.

## 8. Operator workflow

P0/P1 shows event statement and semantic stage, affected environment/account (masked), occurred/received times, source status/freshness, informational guidance, authorized runbook link, acknowledgement owner/time and escalation status. Acknowledge is actor-attributed and idempotent. Snooze is policy-limited; P0 cannot be suppressed and remains in inbox.

## 9. Acceptance tests

- P0 persists and routes during quiet hours and ordinary filters.
- Provider failure retains inbox record and exposes backlog/degradation.
- Duplicate source delivery creates one recipient notification.
- Distinct fills and risk incidents remain separate inside grouping window.
- Escalation retry is idempotent.
- Acknowledgement does not resolve incident; resolution requires source authority.
- Replay does not trigger live audio or external escalation by default.
- Burst tests prove bounded queues, no P0/P1 loss and eventual recovery.
- Provider acceptance is never represented as human receipt.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Maps position priority/escalation to registered position source events and risk-aware discrepancy/protection handling. |
