# Capital.com API Endpoint Mapping and Wire Schema Specification

**Document ID:** AIRBASE-BRK-API-001  
**Version:** 1.1.0-proposed  
**Status:** Official-documentation-derived route map; account/instrument DEMO fixtures and generated schema verification pending  
**Owner:** Broker Integration / API Contracts  
**Last reviewed:** 2026-12-24

## 1. Contract layering

Maintain three separate layers:
1. Broker wire schema: exact Capital.com HTTP/WebSocket paths, headers, request/response fields and status semantics.
2. Canonical adapter schema: broker-neutral typed values and evidence.
3. Airbase domain contract: Risk Authority, OMS/EMS, reconciliation and read models.

Never expose raw broker payloads to strategy or AI components. Preserve redacted raw payloads as immutable evidence with digest, source URL/spec revision and correlation ID.

## 2. REST endpoint inventory

The following paths are the currently documented `/api/v1` family. Verify exact path, query parameters, pagination, request body and response schema against the official OpenAPI before generating clients.

| Capability | Method/path | Airbase use | Mutation? |
|---|---|---|---|
| Server time | GET `/time` | Clock offset/health | No |
| Session details | GET `/session` | Verify authenticated account context | No |
| Session create | POST `/session` | Authentication only | Session mutation |
| Session encryption key | GET `/session/encryptionKey` | Encrypted auth flow | No |
| Session logout | DELETE `/session` | Local API-session termination | Session mutation; never account lifecycle |
| Accounts | GET `/accounts` | Account discovery | No |
| Account preferences | GET `/accounts/preferences` | Read `hedgingMode` and leverage metadata only; never call PUT to change preferences | No |
| Market search | GET `/markets` | Instrument/epic discovery | No |
| Market navigation | GET `/marketnavigation` and documented node lookup | Instrument catalog | No |
| Market details | GET `/markets/{epic}` | Instrument constraints/status | No |
| Historical prices | GET `/prices/{epic}` | Backfill and research data | No |
| Working orders | GET `/workingorders` | Open-order snapshot | No |
| Create working order | POST `/workingorders` | OMS/EMS only after gates | Yes |
| Amend working order | PUT `/workingorders/{dealId}` | OMS/EMS only; semantics require test | Yes |
| Delete working order | DELETE `/workingorders/{dealId}` | OMS/EMS only; cancel semantics require test | Yes |
| Open positions | GET `/positions` | Position snapshot | No |
| Single position | GET `/positions/{dealId}` | Position-specific read; dealId is permanent reference for confirmed trade | No |
| Create position | POST `/positions` | OMS/EMS only after gates | Yes |
| Amend position | PUT `/positions/{dealId}` | Protection/position mutation; exact semantics verify | Yes |
| Amend position protection | PUT `/positions/{dealId}` | Stop-loss/take-profit and guaranteed/trailing protection fields; confirmation required; not a quantity amendment | Yes |
| Close position | DELETE `/positions/{dealId}` | Full close by permanent dealId; response dealReference must be confirmed; no partial-size field is documented | Yes |
| Deal confirmation | GET `/confirms/{dealReference}` | Resolve asynchronous deal result | No |
| Transactions | GET `/history/transactions` | Reconciliation/accounting evidence | No |
| Activity history | GET `/history/activity` | Reconciliation evidence | No |
| Prices/market details | Official documented market routes | Market data | No |

A successful `POST /positions` returns a `dealReference`, not a confirmed position ID. `GET /confirms/{dealReference}` returns status and `affectedDeals`; one opening submission may affect multiple deals, so the adapter MUST persist every returned deal identity and its parent intent lineage. Close and protection-amendment responses also return a dealReference and MUST be confirmed; an HTTP 200 response is not a terminal position state. `GET /accounts/preferences` exposes `hedgingMode`; `PUT /accounts/preferences` can change it and is prohibited to Airbase because broker account configuration must remain unchanged.

The table is not permission to call an endpoint. A route may be excluded from a deployment's allowlist even if the broker supports it.

## 3. Canonical HTTP request envelope

Airbase internal commands carry:
```json
{
  "request_id": "uuid",
  "command_id": "uuid-or-null",
  "correlation_id": "uuid",
  "environment": "DEMO",
  "account_ref": "opaque-internal-account-ref",
  "operation": "SUBMIT_ORDER",
  "schema_version": "1.0",
  "idempotency_key": "stable-command-identity",
  "payload_digest": "sha256:...",
  "deadline": "2026-12-24T12:00:05Z"
}
```

Broker HTTP requests do not necessarily carry these fields. Adapter maps them to supported broker fields/headers and retains mapping metadata internally.

## 4. Canonical order request example

This is an Airbase schema example, not a Capital.com wire payload:
```json
{
  "instrument_ref": "canonical-instrument-id",
  "broker_epic": "VERIFIED_EPIC",
  "direction": "BUY",
  "order_type": "MARKET",
  "quantity": "0.10",
  "time_in_force": "BROKER_DEFAULT",
  "price": null,
  "stop_loss": {"type": "PRICE", "value": "123.45"},
  "take_profit": null,
  "currency": "USD",
  "client_order_id": "uuid",
  "risk_decision_id": "uuid",
  "reservation_id": "uuid",
  "authorization_digest": "sha256:..."
}
```

Use decimal strings for price/quantity/money. Reject NaN, Infinity, exponent ambiguity unless canonical decimal parser explicitly supports it, negative quantity, unknown currency, unknown unit and values exceeding verified precision. Preserve original wire representation in evidence. Rounding is explicit, instrument-specific and directionally conservative.

## 5. Canonical result and error

```json
{
  "command_id": "uuid",
  "submission_state": "ACKNOWLEDGED",
  "broker_reference": "opaque-deal-reference",
  "broker_order_id": null,
  "execution_state": "PENDING_CONFIRMATION",
  "evidence_ref": "evidence-id",
  "broker_time": null
}
```

```json
{
  "category": "SUBMISSION_UNKNOWN",
  "retry_class": "RECONCILE_BEFORE_RETRY",
  "ambiguous": true,
  "broker_code": null,
  "http_status": null,
  "evidence_ref": "evidence-id"
}
```

No response should claim FILLED or CLOSED based solely on successful HTTP status or dealReference.

## 6. Schema governance

- Generate typed wire models from a pinned official schema where available; otherwise hand-author schemas with fixture provenance and reviewer approval.
- Record endpoint, method, API version, source URL, retrieval date, fixture digest, account environment and test result.
- Validate required/optional/null fields, enum unknowns, decimal scale, timestamp units/time zones, pagination and error body variants.
- Unknown fields are preserved in raw evidence but do not affect domain decisions until reviewed.
- Breaking canonical changes require a new schema major version and consumer migration.
- Broker wire changes trigger capability revalidation and contract test suite.
- Never commit real account IDs, credentials, session tokens or unredacted trade history in fixtures.

## 7. Acceptance tests

Golden fixtures for each endpoint; malformed JSON; missing/null fields; unknown enum; decimal precision; timezone conversion; pagination; 401/403/429/5xx; request timeout before/after write; duplicate responses; schema drift; redaction; and round-trip canonical normalization. Only behavior not established by official API documentation remains `VERIFY_AGAINST_BROKER_SPEC`; all official route facts still require controlled DEMO conformance.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds official position identity/close endpoints, hedgingMode read-only discovery and affectedDeals fan-out semantics. |
