# Capital.com Error Handling, Rate Limits and Connection Recovery

**Document ID:** AIRBASE-BRK-OPS-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed; current official rate-limit snapshot verified; runtime throttle/DEMO tests pending  
**Owner:** Broker Integration / Reliability Engineering  
**Last reviewed:** 2026-12-24

## 1. Error taxonomy

Normalize broker errors to stable internal categories:
- AUTH_REJECTED, SESSION_EXPIRED, AUTH_THROTTLED;
- VALIDATION_REJECTED, UNSUPPORTED_CAPABILITY, MARKET_CLOSED;
- ACCOUNT_SCOPE_MISMATCH, ENVIRONMENT_MISMATCH;
- RATE_LIMITED, BROKER_UNAVAILABLE, TRANSPORT_FAILURE;
- SUBMISSION_NOT_SENT, SUBMISSION_UNKNOWN, BROKER_REJECTED;
- STREAM_GAP, STREAM_STALE, STREAM_SLOW_CONSUMER;
- RECONCILIATION_MISMATCH, DATA_QUALITY_FAILURE.

Persist HTTP status, broker error code, request/correlation IDs, retry class, ambiguity, environment, endpoint and redacted evidence reference. Never pass raw exception strings to end users.

## 2. Retry policy

| Operation | Retry rule |
|---|---|
| Read-only GET | Retry transient network/5xx with bounded exponential backoff + jitter; respect Retry-After |
| Auth/session creation | Strict broker quota; single-flight; no blind retry after ambiguous request |
| WebSocket connect | Bounded exponential backoff + jitter; restore subscriptions and backfill |
| Order submit | Never blindly retry; reconcile prior attempt first |
| Cancel/amend/close | Resolve prior attempt and current broker state before retry |
| 400/401/403 validation or permission errors | No automatic retry except documented session-expiry recovery |
| 429 | Endpoint-scoped throttle; honor Retry-After; circuit breaker and queue |
| 5xx | Read retry may be safe; mutation outcome is ambiguous after request transmission |

Retries use a monotonic clock, deadline, max-attempt budget, jitter and idempotency context. Avoid synchronized retry storms.

## 3. Documented rate-limit baseline

The current official documentation describes:
- up to 10 requests/second per user **for each endpoint**;
- `POST /session`: 1 request/second and 20 requests/5 minutes per API key, plus 500 requests/5 minutes per client IP;
- `GET /session/encryptionKey`: 1 request/second and 20 requests/5 minutes per API key;
- `POST /positions` and `POST /workingorders`: 1,000 requests/hour per user for each endpoint, separately on DEMO and LIVE;
- `PUT /workingorders/{dealId}` for pending orders also counts against the POST workingorders quota;
- market/watchlist/client-sentiment bulk parameters have documented 50-item limits;
- WebSocket market-data and OHLC subscriptions each allow 40 instruments per connection.

Source status as of 2026-12-24: the official Capital.com Public API page confirms the endpoint-level 10 requests/second limit, session/encryption-key quotas, 1,000/hour limits for POST /positions and POST /workingorders (separate DEMO/LIVE), and the WebSocket limits/close codes. The 1,000/hour POST limits MUST NOT be assumed to cover DELETE /positions or other endpoints unless separately documented. These values are documentation snapshots only. Verify live quotas and error semantics before setting production throttles.

## 4. Throttler design

Use hierarchical token buckets:
- broker/user global safety budget;
- endpoint-specific bucket;
- environment/account mutation budget;
- authentication endpoint bucket;
- reserved reconciliation/read capacity;
- per-strategy fairness queue above EMS (not at broker credential layer).

Set configured limits below documented maximum with headroom. A rate-limit response updates observed state but must not increase configured capacity automatically. Reconciliation traffic receives reserved capacity so an order storm cannot starve recovery.

## 5. WebSocket recovery

- Keepalive ping interval below documented five-minute idle close; choose a conservative value and test.
- Detect missing messages, stale per-instrument watermark, queue growth and close code.
- Close code 4500 indicates slow consumer in current documentation; reconnect, resubscribe and REST-backfill.
- Current December 2026 changelog documents close code 1008 / reason `session revoked` when session ends.
- Client-only WebSocket use must also keep REST session alive with documented ping behavior; verify exact session activity semantics.
- On account type/session switch, subscriptions may be removed; Airbase prohibits automated account switching, so any unexpected change triggers quarantine and re-verification.
- Never treat a connected socket as proof all subscriptions are active.

## 6. Recovery gate

After broker or network recovery:
1. establish session and verify account identity;
2. restore subscriptions and record subscription acknowledgements;
3. fetch account snapshot, working orders, positions and transaction history;
4. resolve every in-flight/unknown dispatch;
5. backfill market-data gaps and mark unresolved gaps;
6. compare broker state to internal state;
7. persist discrepancy classifications and operator disposition;
8. permit new exposure only when affected scopes meet reconciliation/freshness policy.

Existing position visibility and monitoring continue during recovery. No recovery routine may disable or alter the broker account.

## 7. Observability

Metrics: request count/latency/status by endpoint and environment; 401/429/5xx; token age/refresh; session failures; WS reconnects/close codes; subscription count; quote age; stream gaps; queue depth; dispatch unknown count/age; reconciliation duration/discrepancies; reserved risk; retry count; circuit state.

Logs must redact tokens, API keys, passwords, full account identifiers and sensitive payloads. Alert on unknown submit, account/environment mismatch, prolonged stale data, reconciliation mismatch, repeated auth failure and throttler saturation.

## 8. Fault-injection acceptance

Kill network before/after request write; inject delayed 429/401/5xx; expire session during streaming; revoke session; close socket 4500/1008; reorder/duplicate stream messages; exhaust queue; restart adapter with in-flight command; make reconciliation endpoint unavailable; and restore with external/manual broker activity. Prove no duplicate order and no false fill/flat state.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Records official quota confirmation and explicitly limits the 1,000/hour quota scope to documented POST endpoints. |
