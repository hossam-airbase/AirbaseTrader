# Frontend State Management and UI-to-Backend Integration Contracts

**Document ID:** AIRBASE-UX-STATE-001 | **Version:** 1.0.1-proposed

## 1. State ownership

| State class | Authority | Frontend handling |
|---|---|---|
| Identity/session | Airbase IAM | opaque session; never trust client role claims |
| Broker account/environment | Account Boundary + adapter evidence | display verified scoped projection; no local authority |
| Risk decisions/reservations | Risk Authority | immutable query result with version/expiry |
| Orders/executions | OMS/EMS + broker reconciliation | projection only; no optimistic mutation |
| Positions/protection | broker reconciliation + position service | display source authority and freshness |
| Portfolio/P&L | Portfolio Accounting | read-only financial projection |
| Market data | Market Data service/broker | streaming cache with sequence/freshness |
| AI recommendations | AI service | labelled, versioned, non-authoritative |
| Workspace/preferences | Workspace service | user-owned, versioned, optimistic concurrency |
| Ephemeral UI state | local feature state | filters, tabs, hover, open panels; disposable |

Never mirror authoritative domain state into a client-side store as a mutable source of truth.

## 2. Store partitioning

- Server cache: normalized query results keyed by endpoint, environment, account scope and parameters; stale-while-revalidate only for non-critical display.
- Stream cache: per-topic sequence, last event time, receive time, gap and connection status.
- Feature state: form drafts, selected tab, local filters and transient modal state.
- Workspace state: versioned persisted layout and preferences.
- Command state: command ID, idempotency key, payload digest, current outcome and evidence link.
- Auth state: minimal session status; no access token in persistent browser storage.

On logout, account-context change or environment-context change, clear or segregate all scoped caches and stream subscriptions. Do not allow cached DEMO data to appear under LIVE or vice versa.

## 3. Query and command patterns

Queries are read-only, typed, paginated and scope-bound. Commands are explicit POST/command operations with idempotency key and payload digest. Use generated OpenAPI types and runtime validators. Backend remains responsible for object-level authorization and current permission checks.

Example command envelope:
```json
{
  "commandId": "uuid",
  "idempotencyKey": "stable-unique-key",
  "schemaVersion": "1.0.0",
  "environment": "DEMO",
  "accountRef": "opaque-reference",
  "payloadDigest": "sha256:...",
  "payload": {"intentRef": "uuid"}
}
```

Example asynchronous response:
```json
{
  "commandId": "uuid",
  "status": "ACCEPTED",
  "operationRef": "uuid",
  "correlationId": "uuid",
  "acceptedAt": "2026-12-24T12:00:00Z"
}
```

HTTP 202 means accepted for processing, not broker accepted or filled. Client polls command status or subscribes to authorized events. Timeout after transmission is UNKNOWN; query command status before retry.

## 4. Event streaming

WebSocket/SSE stream is for server-to-client updates, not command authorization. Each event carries schema version, event ID, aggregate ID/version, environment/account scope, source authority, event time, published time, sequence and correlation ID.

Client behavior:
- authenticate using supported secure session mechanism;
- subscribe only to authorized topics;
- detect sequence gaps and request replay/snapshot;
- deduplicate by event ID;
- reject wrong environment/account scope;
- handle reconnect with jitter and resubscribe;
- apply version checks; ignore stale duplicate projection updates;
- expose stream lag and stale state;
- never infer missing events or fabricate fills.

Quotes may be coalesced under explicit policy. Order, fill, risk, position, reconciliation and incident events must not be silently dropped; if delivery guarantees cannot be met, use durable inbox/replay APIs.

## 5. Error contract

Map typed backend errors to UI outcomes: validation, unauthenticated, forbidden, not found, conflict/version mismatch, rate limited, unavailable, timeout/unknown, stale input, risk denied, unsupported capability and schema mismatch. Show actionable safe messages and correlation ID. Never display raw stack traces, secrets or unredacted broker payloads.

## 6. Security controls

- Server-side authorization for every query, subscription and command.
- CSRF protection and secure session cookies where applicable.
- CSP and strict origin policy; no wildcard credentialed CORS.
- Prevent XSS through text rendering, sanitization and Trusted Types where supported.
- No tokens/secrets in localStorage, URL, analytics or crash reports.
- Validate imported workspace JSON and all route/query parameters.
- Rate-limit command surfaces and defend duplicate submission.
- Audit security-relevant user actions and export/download.
- Revalidate grant and policy at backend dispatch; client role/feature flags never authorize.

## 7. Contract testing

- OpenAPI-generated type compatibility and runtime schema validation.
- Consumer-driven tests for query/command/event shapes.
- Cross-account and cross-environment negative authorization tests.
- Idempotency replay and changed-payload conflict tests.
- 202/poll/reconnect/sequence-gap/replay tests.
- Stale quote, unknown submit, partial fill and close-not-flat UI tests.
- XSS/CSRF/CSP/session-expiry and secret-leak scans.
- Workspace import fuzzing and privilege-field rejection.


## 8. Canonical OMS/EMS lifecycle projection

Order and execution UI projections MUST conform to [Canonical OMS Order and EMS Execution-Attempt State Machines](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md). The client stores OMS state as a server projection only. EMS attempt diagnostics are separately authorized. In particular, `HTTP 202 ACCEPTED` is not broker acknowledgement; broker acknowledgement is not a fill; cancellation request is not cancellation; timeout is unknown and cannot trigger a resend. See the canonical UI label/action table for safe copy, retry restrictions and operator evidence links.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.1-proposed | 2026-12-25 | Aligns the illustrative UI command schemaVersion with canonical SemVer 1.0.0. |
