# Notification API, Event and Preference Contracts

**Document ID:** AIRBASE-OPS-NOTIFY-006  
**Version:** 1.1.0-proposed  
**Status:** Proposed notification API contract; OpenAPI/event schemas and auth tests pending  
**Owner:** API Platform / Notifications Engineering  
**Last reviewed:** 2026-12-24

## 1. Contract rules

APIs are authenticated, tenant-scoped and permission-checked. Backend is authoritative for notification state, priority, recipient scope, acknowledgement and policy. Timestamps are RFC3339 UTC; IDs are opaque. Monetary values are decimal strings with currency/provenance, never binary floating point.

Publish versioned OpenAPI 3.1 and event schemas in the repository contract registry before implementation. Paths below are logical contracts; deployment prefix/auth details are governed by API gateway ADR.

## 2. HTTP resource inventory

| Method | Path | Purpose | Concurrency |
|---|---|---|---|
| GET | /api/v1/notifications | List recipient inbox | Opaque cursor |
| GET | /api/v1/notifications/{notificationId} | Scoped item and delivery status | Read |
| POST | /api/v1/notifications/{notificationId}/acknowledgements | Acknowledge | Idempotency-Key required |
| POST | /api/v1/notifications/{notificationId}/snoozes | Snooze if permitted | Idempotency-Key required |
| GET | /api/v1/notification-preferences | Effective preferences/revision | Read |
| PUT | /api/v1/notification-preferences | Replace preferences | If-Match required |
| GET | /api/v1/notification-sounds/catalog | Sound catalog | Read |
| POST | /api/v1/notification-sounds/{soundId}/previews | Preview | Rate-limited |
| GET | /api/v1/notifications/stream | Authenticated stream/WebSocket | Cursor resume |
| GET | /api/v1/notifications/{notificationId}/deep-link | Resolve authorized target | Reauthorize every call |

No endpoint may issue broker commands, mutate positions, change broker account preferences, or mutate account existence/configuration, trading permission, risk policy or LIVE activation. Notification source_event_id/type/schema_version must reference the canonical event registry; position source events use AIR-EVT-POS-001..008. A notification acknowledgement or snooze never changes source-domain state.

## 3. List/detail response example

    {
      "items": [{
        "notificationId": "ntf_opaque",
        "eventId": "evt_opaque",
        "eventType": "risk.margin.warning",
        "semanticClass": "RISK",
        "semanticStage": "DETECTED",
        "title": "Margin risk warning",
        "body": "Available margin is below the configured warning threshold.",
        "priority": "P1",
        "severity": "WARNING",
        "status": "NEW",
        "environment": "DEMO",
        "accountRef": "acct_masked_ref",
        "sourceAuthority": "RISK",
        "occurredAt": "2026-12-24T10:00:00Z",
        "recordedAt": "2026-12-24T10:00:01Z",
        "expiresAt": null,
        "replay": false,
        "ackRequired": true,
        "actions": [{"type": "OPEN_RUNBOOK", "label": "Open runbook", "href": "/health/incidents/opaque"}]
      }],
      "nextCursor": "opaque_next",
      "serverTime": "2026-12-24T10:00:02Z"
    }

Example is illustrative, not a real broker event. Omit unauthorized fields. Hrefs are internal routes/opaque resolver tokens, never credentials or capability grants.

## 4. Acknowledgement and snooze

Acknowledgement request body: {"comment":"Reviewing connectivity incident"} with Idempotency-Key header. Response includes notificationId, acknowledgementId, acknowledgedBy, acknowledgedAt, notificationStatus and incidentStatus.

Acknowledgement is actor-attributed and idempotent. Same key/same payload returns original result; same key/different payload returns 409 IDEMPOTENCY_CONFLICT. Acknowledgement does not resolve source incident.

Snooze body: {"until":"RFC3339 UTC timestamp","reason":"Operator focus"}. Server validates maximum duration, priority and scope. P0 snooze is denied unless a narrowly scoped policy permits reminder deferral; persistence and escalation remain. Errors include 403 SNOOZE_NOT_PERMITTED and 422 INVALID_SNOOZE_WINDOW.

## 5. Preference schema

    {
      "schemaVersion": "1.0",
      "revision": 12,
      "scope": {"type": "USER_DEVICE", "id": "scope_opaque"},
      "channels": {
        "inApp": {"enabled": true},
        "desktop": {"enabled": true},
        "audio": {"enabled": true, "volume": 0.55, "profile": "BALANCED"},
        "push": {"enabled": false}
      },
      "eventOverrides": {
        "signal.opportunity": {"audioEnabled": false},
        "execution.fill_confirmed": {"audioEnabled": true}
      },
      "quietHours": {
        "enabled": true,
        "timezone": "Africa/Cairo",
        "startLocal": "22:00",
        "endLocal": "07:00",
        "days": ["MON","TUE","WED","THU","FRI","SAT","SUN"]
      },
      "grouping": {"routineWindowSeconds": 30},
      "accessibility": {"reducedMotion": true, "audioAlternative": "VISUAL_AND_TEXT"}
    }

Server validates IANA timezone, volume range [0,1], known sound IDs, grouping bounds and schema version. Preference precedence: device overrides user, user overrides workspace defaults, organization policy imposes mandatory constraints. Return effective revision. Preference updates cannot disable mandatory P0 persistence, required escalation or visual fallback. UI explains policy-locked values.

Use If-Match with revision/ETag. Stale update returns 412 PREFERENCE_REVISION_CONFLICT and current revision; clients fetch/merge, never blind overwrite.

## 6. Error model

    {
      "error": {
        "code": "NOTIFICATION_NOT_FOUND",
        "message": "The requested notification is unavailable.",
        "correlationId": "corr_opaque",
        "retryable": false,
        "details": {}
      }
    }

Codes: UNAUTHENTICATED, FORBIDDEN, NOTIFICATION_NOT_FOUND, SNOOZE_NOT_PERMITTED, INVALID_SNOOZE_WINDOW, IDEMPOTENCY_CONFLICT, PREFERENCE_REVISION_CONFLICT, INVALID_PREFERENCE, RATE_LIMITED, CURSOR_EXPIRED, CHANNEL_UNAVAILABLE, INTERNAL_ERROR. Do not disclose whether inaccessible notification exists.

## 7. Stream contract

Frames contain streamId, sequence, eventId, eventType, schemaVersion, occurredAt, recordedAt, notificationId, recipientScope, correlationId and typed data. Authorize scope at connect and revalidate on token expiry/permission change. Resume uses opaque cursor; duplicates are idempotently ignored. Gaps trigger inbox resync. Bounded queues disconnect slow clients with resumable cursor rather than unbounded memory growth.

Events: NotificationCreated, NotificationGrouped, NotificationDeliveryUpdated, NotificationAcknowledged, NotificationSnoozed, NotificationEscalated, NotificationResolved, NotificationPreferenceChanged. Events are immutable; corrections are new events. Stream receipt is not proof of display or hearing.

## 8. Authorization matrix

| Operation | Operator | Read-only auditor | Strategy/AI agent | Notification service |
|---|---:|---:|---:|---:|
| Read own inbox | Yes | Explicit scoped grant | No by default | Internal |
| Read account alert | If scope granted | Explicit audit grant | No by default | Internal |
| Acknowledge | Own/assigned scope | No | No | Internal policy only |
| Snooze | Policy-permitted | No | No | Scheduler |
| Change personal preferences | Yes | No | No | No |
| Change org critical policy | Admin plus approval | No | No | No |
| Preview sound | Yes | Optional | No | No |
| Resolve source incident | Source owner only | No | No | No |

## 9. Compatibility and testing

Publish OpenAPI and JSON Schema artifacts; generate clients only from reviewed contracts. CI gates: schema validation/backward-compatibility diff; consumer-driven contracts; authorization matrix and cross-scope negative tests; idempotency/concurrency; cursor gap/replay/backpressure; preference precedence/timezone/critical override; fuzzing IDs/URLs/markup/payload; rate-limit/provider failure.

Breaking API changes require versioned route/schema and deprecation plan. Event evolution is additive-first; breaking change requires new major schema and migration plan. Record contract version and generated artifact digest in release evidence.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Binds notification APIs to canonical source event IDs and prohibits position/broker preference mutation. |
