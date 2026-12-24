# Canonical API Contracts

**Document ID:** AIR-API-001  
**Version:** 1.1.0-detailed-design  
**Status:** Proposed; transport mapping and OpenAPI generation remain implementation tasks.

## 1. Contract policy
Client APIs are versioned under /api/v1. Internal synchronous calls use typed application interfaces or gRPC where justified. Asynchronous events are defined in EVENT-CONTRACTS.md. Schemas are broker-neutral. Broker-specific fields stay inside adapters.

Every mutation carries authenticated principal, effective permissions, Idempotency-Key, correlation ID, explicit environment/account reference for broker actions and schema version. Responses contain resource ID, state, server timestamp, correlation ID and evidence/status links. Errors follow RFC 9457-style problem details with stable codes.

## 2. Endpoint inventory

| Method | Path | Purpose | Authority |
|---|---|---|---|
| GET | /api/v1/system/health | readiness and dependencies | Observability |
| GET | /api/v1/accounts | preserved account refs and verification | Account Boundary |
| POST | /api/v1/accounts/discovery | protected discovery in selected environment | Account Boundary |
| GET | /api/v1/instruments | normalized catalog/capabilities | Catalog |
| GET | /api/v1/market/{instrumentId}/snapshot | quote, timestamp, quality | Market Data |
| GET | /api/v1/strategies | versions and lifecycle | Registry |
| POST | /api/v1/strategies/{id}/lifecycle | start/pause/quarantine request | Fleet |
| POST | /api/v1/intents | operator/strategy intent | Intent Gateway |
| GET | /api/v1/intents/{id} | intent and risk status | Intent Gateway |
| GET | /api/v1/risk/limits | limits and policy version | Risk |
| POST | /api/v1/risk/evaluate | evaluate without dispatch | Risk |
| GET | /api/v1/orders | canonical orders | OMS |
| GET | /api/v1/orders/{id} | state and transition history | OMS |
| POST | /api/v1/orders/{id}/cancel | request cancellation | OMS/EMS |
| GET | /api/v1/positions | broker-reconciled projection | Position |
| POST | /api/v1/positions/{id}/management-proposals | evaluate position action | ITME |
| POST | /api/v1/reconciliation/runs | request reconciliation | Reconciliation |
| GET | /api/v1/audit/aggregates/{type}/{id} | reconstruct evidence timeline | Black Box |
| GET | /api/v1/analytics/portfolio | read-only analytics | Analytics |

This inventory does not authorize enabling every endpoint in the first release. Account discovery is protected and read-only. Broker mutation APIs remain private to EMS/adapter.

## 3. Canonical TradeIntent example
    {
      "intent_id": "uuid",
      "environment": "DEMO",
      "account_ref": "uuid",
      "strategy_version_ref": "uuid-or-null",
      "instrument_ref": "uuid",
      "side": "BUY",
      "intent_type": "OPEN",
      "order_preference": {"type": "MARKET", "time_in_force": "IOC"},
      "quantity": {"value": "0.10", "unit": "CONTRACT"},
      "protection": {"stop": {"type": "PRICE", "value": "1.08250"}},
      "thesis_ref": "uuid",
      "expires_at": "RFC3339 timestamp"
    }

Decimal values are strings at JSON boundaries. Supported order types, time-in-force and protection are capability-gated per account/instrument.

## 4. Risk decision
    {
      "decision_id": "uuid",
      "intent_id": "uuid",
      "outcome": "AUTHORIZED",
      "policy_version": "risk-policy/12",
      "approved_quantity": "0.10",
      "risk_amount": {"value": "25.00", "currency": "USD"},
      "reservation_ref": "uuid",
      "valid_until": "RFC3339 timestamp",
      "reason_codes": [],
      "state_snapshot_ref": "uuid"
    }

Outcomes: AUTHORIZED, DENIED, REQUIRES_REVIEW, STALE_STATE, UNAVAILABLE. Only AUTHORIZED with a live reservation may reach dispatch.

## 5. Canonical order state machine
Normal path: DRAFT -> VALIDATING -> RISK_PENDING -> RISK_AUTHORIZED -> READY_TO_DISPATCH -> SUBMISSION_PENDING -> ACKNOWLEDGED -> PARTIALLY_FILLED -> FILLED.

Exception/terminal states: REJECTED, CANCEL_PENDING, CANCELLED, EXPIRED, SUBMISSION_UNKNOWN, RECONCILIATION_REQUIRED, FAILED_PRE_DISPATCH.

ACKNOWLEDGED means broker accepted/recognized the request, not that it filled. PARTIALLY_FILLED records incremental and cumulative quantity. SUBMISSION_UNKNOWN blocks another submit until lookup/reconciliation resolves the attempt. Cancel is a request; a fill may race with cancel; broker-confirmed final state wins. Transitions are append-only and validated.

## 6. Stable error taxonomy
AUTH_REQUIRED, FORBIDDEN, ENVIRONMENT_MISMATCH, ACCOUNT_UNVERIFIED, INSTRUMENT_UNSUPPORTED, STALE_MARKET_DATA, STALE_ACCOUNT_STATE, RISK_DENIED, RISK_UNAVAILABLE, IDEMPOTENCY_CONFLICT, BROKER_RATE_LIMITED, BROKER_REJECTED, SUBMISSION_UNKNOWN, CONFLICT_VERSION.

Clients must not automatically repeat risk denials or ambiguous mutations. Rate-limited reads use bounded backoff. Unknown submit requires reconciliation.

## 7. Security and contract tests
All endpoints authenticate; mutations authorize scope, environment and resource ownership. Live-mode and policy changes require step-up auth and attributable approval. No tokens in URLs. Enforce size/schema/rate limits and redaction. Test forbidden direct execution paths, environment mismatch, idempotency, expiry, stale data, invalid transitions, decimal parsing, permission revocation and schema compatibility.
