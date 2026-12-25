# WebSocket and Streaming Protocol Specification
**Document ID:** AIRBASE-BE-WS-001 | **Version:** 1.1.0-proposed | **Status:** Proposed contract; broker stream details require verification.

## 1. Separation
WebSocket serves operator live updates. It is not a command authorization channel and does not replace durable REST commands or event storage. Client disconnect cannot cancel an order or alter a position/risk policy. Separate Airbase client stream, broker adapter stream and internal durable event transport; vendor messages never go directly to browser.

## 2. Connection lifecycle
Endpoint: wss://host/api/v1/stream. Authenticate with OIDC session or short-lived one-time stream ticket; no long-lived bearer tokens in URL. Validate Origin, TLS, expiry and connection quotas. States: CONNECTING -> AUTHENTICATING -> ACTIVE -> REAUTH_REQUIRED -> CLOSING -> CLOSED. Heartbeat timeout closes transport only. Reauthentication preserves only authorized subscriptions.

## 3. Frame envelope
~~~json
{
 "type": "event",
 "event_id": "uuid",
 "event_type": "order.state.changed",
 "schema_version": "1.0.0",
 "aggregate_type": "order",
 "aggregate_id": "uuid",
 "aggregate_version": 12,
 "stream": "orders",
 "sequence": 4812,
 "occurred_at": "2026-12-24T10:00:00Z",
 "recorded_at": "2026-12-24T10:00:00.120Z",
 "producer": "oms",
 "correlation_id": "uuid",
 "causation_id": "uuid",
 "environment": "DEMO",
 "account_ref": "opaque-scoped-reference",
 "payload_digest": "sha256:...",
 "freshness": "CURRENT",
 "payload": {"from_state": "EXECUTION_PENDING", "to_state": "WORKING"}
}
~~~
Sequence is monotonic per stream partition, not globally. Event ID enables dedupe. No secrets or unnecessary account identifiers.

## 4. Client messages
~~~json
{"type":"subscribe","protocol_version":"1.0.0","request_id":"uuid","topics":["market:EURUSD","orders:DEMO"]}
{"type":"unsubscribe","protocol_version":"1.0.0","request_id":"uuid","topics":["market:EURUSD"]}
{"type":"resume","protocol_version":"1.0.0","request_id":"uuid","topic":"orders:DEMO","after_sequence":4800}
{"type":"ping","sent_at":"2026-12-24T10:00:00Z"}
~~~
Allowlisted topic patterns only. Server derives account/environment scope from authorization. No place/cancel/close/change-risk or broker-account lifecycle command over stream.

## 5. Topic semantics
Topics are authorized subscription filters, not event types: `market:*`, `strategy:*`, `intent:*`, `risk:*`, `orders:*`, `execution:*`, `positions:*`, `accounts:*`, `notifications:*`, `system:*`. Delivered frames carry canonical `event_type` and string `schema_version` from [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md).
Canonical order events include `order.state.changed` and `execution.attempt.state.changed`; broker facts include `broker.order.acknowledged`, `broker.execution.confirmed` and `broker.order.cancelled`. UI labels such as SIGNAL, INTENT_CREATED, RISK_AUTHORIZED, ORDER_SUBMITTED, BROKER_ACKNOWLEDGED, EXECUTION_CONFIRMED, POSITION_RECONCILED, CLOSE_REQUESTED and POSITION_FLAT_CONFIRMED are presentation labels only, not wire event types. Acknowledgement is not fill; close request is not flat state.

## 6. Delivery, backpressure and replay
WebSocket is best-effort over durable event sources. Recover via REST snapshot + cursor replay. Bound queue bytes/frames/topics/rate. On overflow, coalesce replaceable quotes; never silently drop risk/order/execution/critical incident events. Disconnect with RESYNC_REQUIRED and retain events in durable inbox/event store. Replay marked replay=true; no live audio by default and no broker side effects. Market tick sampling requires licensing and visible gap metadata.

## 7. Security and acceptance
TLS 1.2+ (TLS 1.3 preferred), Origin validation, auth expiry, per-topic authorization, message size/schema limits, connection quotas, rate limits and redacted logs. Test auth expiry, invalid origin, unauthorized topic, cross DEMO/LIVE scope, sequence gaps, duplicates, expired replay cursor, restart, slow consumer, overflow, heartbeat timeout, malformed frame and confirm disconnect has zero trading side effects.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Aligns streaming position events with canonical position fact IDs and freshness/correction metadata. |
