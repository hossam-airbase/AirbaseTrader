# Canonical API Contracts

**Document ID:** AIR-API-001  
**Version:** 1.3.0-proposed  
**Status:** Proposed; transport mapping and OpenAPI generation remain implementation tasks.  
**Owner:** API Platform  
**Last reviewed:** 2026-12-24  
**Applicable baseline:** Airbase Trader Pro engineering baseline 1.x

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

This is the sole public client REST inventory. Each route is classified, permissioned and mapped to internal operations in [INTERFACE-BOUNDARY-REGISTRY.md](../governance/INTERFACE-BOUNDARY-REGISTRY.md). It does not authorize enabling every endpoint in the first release. Account discovery is protected and read-only. Risk reservation, OMS order creation, EMS dispatch and broker mutation are internal operations, never direct public endpoints. Broker mutation APIs remain private to EMS/adapter.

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

## 5. Canonical order lifecycle

The public order resource exposes the **OMS Order aggregate** state only. It MUST NOT mix EMS transport states into the public order state vocabulary. The canonical definitions, transition guards, retry/cancel semantics and verification IDs are in [Canonical OMS Order and EMS Execution-Attempt State Machines](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md).

OMS order states: `DRAFT`, `VALIDATING`, `RISK_PENDING`, `RISK_AUTHORIZED`, `READY_TO_DISPATCH`, `EXECUTION_PENDING`, `EXECUTION_UNCERTAIN`, `WORKING`, `PARTIALLY_FILLED`, `CANCEL_REQUESTED`, `REQUIRES_REAUTHORIZATION`, `RECONCILIATION_REQUIRED`, `MANUAL_REVIEW`, `FILLED`, `CANCELLED`, `REJECTED`, `EXPIRED`, `FAILED_PRE_DISPATCH`.

EMS execution-attempt states (privileged diagnostics; not substitutes for OMS order state): `CREATED`, `DISPATCH_READY`, `SENDING`, `SUBMISSION_UNKNOWN`, `ACKNOWLEDGED_PENDING_CONFIRMATION`, `RECONCILING`, `WORKING`, `PARTIALLY_FILLED`, `FILLED`, `CANCEL_PENDING`, `CANCELLED`, `BROKER_REJECTED`, `RECONCILED_ABSENT`, `ABORTED_PRE_SEND`, `MANUAL_REVIEW`.

An acknowledgement is not a fill; a cancel request is not a cancellation. Ambiguous submission blocks retries until authoritative reconciliation proves absence. A retry is a new execution attempt with fresh risk authorization/reservation. Only broker-confirmed unique fill facts change executed quantity.

## 5.1 Canonical position projection and management proposal

`GET /api/v1/positions` returns the broker-reconciled position projection only. Each item MUST include position ID, broker/account/environment scope, instrument ID, position mode (`NETTING`, `HEDGING`, `UNKNOWN`), direction, confirmed quantity, average price, canonical position state, broker position reference where available, source watermark, broker as-of time, Airbase recorded time, freshness and discrepancy state. The response is a projection, not an execution authority.

`POST /api/v1/positions/{id}/management-proposals` creates a proposal only. It MUST NOT directly call BrokerPort, create an EMS attempt, or claim a position has changed. The proposal is normalized and submitted to Risk Authority; an approved exact action is converted into an OMS order/command and then dispatched by EMS under a valid reservation and verified capability. There is no public direct `close_position` endpoint.

Position state labels and transitions are owned by [AIR-TRD-POSITION-STATE-001](../trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md). `CLOSED` requires broker-confirmed zero remaining quantity and current reconciliation. `UNKNOWN` and `RECONCILIATION_REQUIRED` remain visible and cannot be represented as flat. Protection states distinguish requested values from `ACTIVE_CONFIRMED`; local stop/take-profit input is not proof of broker protection.

Position fact events use `AIR-EVT-POS-001..008` from [EVENT-CONTRACTS.md](EVENT-CONTRACTS.md). The UI and API MUST preserve event source, sequence, correction lineage and freshness. For hedging mode, position-specific operations retain broker position identity; no instrument-only close fallback is permitted unless explicitly verified for that broker capability.

## 6. Stable error taxonomy
AUTH_REQUIRED, FORBIDDEN, ENVIRONMENT_MISMATCH, ACCOUNT_UNVERIFIED, INSTRUMENT_UNSUPPORTED, STALE_MARKET_DATA, STALE_ACCOUNT_STATE, RISK_DENIED, RISK_UNAVAILABLE, IDEMPOTENCY_CONFLICT, BROKER_RATE_LIMITED, BROKER_REJECTED, SUBMISSION_UNKNOWN, CONFLICT_VERSION.

Clients must not automatically repeat risk denials or ambiguous mutations. Rate-limited reads use bounded backoff. Unknown submit requires reconciliation.

## 7. Security and contract tests
All endpoints authenticate; mutations authorize scope, environment and resource ownership. Live-mode and policy changes require step-up auth and attributable approval. No tokens in URLs. Enforce size/schema/rate limits and redaction. Test forbidden direct execution paths, environment mismatch, idempotency, expiry, stale data, invalid transitions, decimal parsing, permission revocation and schema compatibility.


## 8. Interface surface classification

Public routes in this document are the only browser/mobile REST surface. Internal synchronous operations, constrained worker/AI protocols, durable domain events, operator WebSocket subscriptions, adapter-private BrokerPort and broker-external endpoints are separately governed by [INTERFACE-BOUNDARY-REGISTRY.md](../governance/INTERFACE-BOUNDARY-REGISTRY.md).

Public mutations require explicit permission and object/environment/account scope. `POST /api/v1/risk/evaluate` is a preview/evaluation endpoint and does not dispatch or grant client-controlled reservation. `POST /api/v1/orders/{id}/cancel` creates a cancellation request through OMS; broker cancellation remains unconfirmed until broker evidence is reconciled. `POST /api/v1/positions/{id}/management-proposals` creates a proposal only.

No public route exposes broker account lifecycle, direct broker mutation, EMS attempt creation, direct risk policy mutation or LIVE activation. Any future addition requires interface classification, contract version, security review and ADR/impact analysis.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.3.0-proposed | 2026-12-24 | Adds canonical position projection fields, state/freshness semantics and proposal-only position management API behavior. |
