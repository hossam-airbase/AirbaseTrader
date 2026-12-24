# Frontend State Management and UI-to-Backend Integration Contracts

**Document ID:** AIRBASE-UX-STATE-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed frontend contract; UI implementation and E2E evidence pending  
**Owner:** Frontend / Product Engineering  
**Last reviewed:** 2026-12-24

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
  "schemaVersion": "1.0",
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


## 9. Canonical position and protection lifecycle projection

Position UI state MUST conform to [AIR-TRD-POSITION-STATE-001](../trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md). The client is a read-only projection of broker-confirmed facts and Airbase management state; it MUST NOT infer a position transition from a local command response or timeout.

| Canonical state | User-visible label | Display rule | Permitted client behavior |
|---|---|---|---|
| ABSENT | No position confirmed | Show only when the scoped broker snapshot is fresh and confirms absence/flat | No close/modify action |
| OPENING | Opening | Show confirmed filled quantity separately from unfilled order quantity | Cancel/modify only through authorized OMS command; do not imply full quantity opened |
| OPEN | Open | Show source, quantity, average price, account mode and reconciliation freshness | Request risk-authorized close/modify |
| MODIFYING | Modification pending | Preserve last broker-confirmed values alongside pending request | No optimistic mutation |
| PARTIALLY_CLOSING | Partially closing | Show confirmed residual quantity and close attempt separately | No assumption that requested quantity has closed |
| CLOSING | Closing pending | Continue displaying current confirmed exposure | Never label Closed until broker-confirmed zero |
| CLOSED | Closed | Require broker-confirmed zero quantity and current reconciliation watermark | No new action on closed aggregate |
| RECONCILIATION_REQUIRED | Reconciliation required | Prominent discrepancy, last confirmed values, source watermark and safe-action policy | Block exposure-increasing controls; risk-reducing action only if policy permits |
| UNKNOWN | Outcome unknown | Explain that broker state is unresolved; show query/incident reference | No blind retry; no optimistic close/flat claim |

Protection UI labels MUST distinguish NOT_REQUESTED, REQUESTED, SUBMISSION_UNKNOWN, ACTIVE_CONFIRMED, AMEND_PENDING, CANCEL_PENDING, REJECTED, TRIGGERED_CONFIRMED, CLOSED and RECONCILIATION_REQUIRED. A stop/take-profit value entered by a user is a desired setting until broker confirmation; only ACTIVE_CONFIRMED may be presented as active protection.

Every position panel MUST show broker/account/environment scope, NETTING/HEDGING/UNKNOWN mode, data freshness, broker source timestamp, Airbase recorded timestamp and discrepancy state. UNKNOWN mode or stale reconciliation must visibly disable exposure-increasing actions. This client-side restriction is presentation only; Risk Authority and server-side authorization remain mandatory.

Accessibility: state changes MUST be announced using the same semantic label and severity as the visible status; UNKNOWN and RECONCILIATION_REQUIRED require an explicit non-color indicator and screen-reader announcement. UI telemetry records state/event ID and correlation reference, not credentials or raw broker payloads.

**Acceptance:** UI/API contract tests must prove local close request, timeout, stale snapshot, unconfirmed protection and cross-environment cache cannot display CLOSED, ACTIVE_CONFIRMED, flat or fresh state.


## Revision history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds canonical position/protection UI labels, freshness rules, safe action semantics and accessibility acceptance. |
