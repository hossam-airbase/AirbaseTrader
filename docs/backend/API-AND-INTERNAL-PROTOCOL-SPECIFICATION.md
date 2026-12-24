# API and Internal Communication Protocol Specification
**Document ID:** AIRBASE-BE-API-001 | **Version:** 1.0.0-proposed | **Status:** Contract baseline.

## 1. Protocol selection
| Use case | Protocol | Rules |
|---|---|---|
| Browser/mobile | HTTPS REST/JSON | /api/v1, OIDC, RFC 9457 errors |
| Internal synchronous | typed in-process initially; gRPC when justified | mTLS, protobuf, deadlines |
| Domain integration | versioned events | outbox/inbox, at-least-once, dedupe |
| Operator live updates | WebSocket/TLS | authorized topics, sequence/replay |
| Broker | vendor HTTPS/WebSocket behind adapter | vendor DTOs stay inside adapter |
| Bulk transfer | signed manifest/object transfer | size limit, scan, schema version |

No multiple transports for one boundary without ADR. No circular synchronous dependencies.

## 2. REST conventions
Base path /api/v1; JSON UTF-8; UTC RFC3339 timestamps; decimal financial values serialized as strings; opaque IDs. Mutation headers: Authorization Bearer, Idempotency-Key, X-Correlation-ID, If-Match aggregate version, Content-Type. Environment/account must match authenticated grant and immutable account ref. No client-supplied risk score, authorized flag or environment override.

## 3. Internal command and interface inventory

The public client REST route inventory is owned exclusively by [API-CONTRACTS.md](../interfaces/API-CONTRACTS.md). This document MUST NOT create a competing public path inventory. The classification of every interface surface is in [INTERFACE-BOUNDARY-REGISTRY.md](../governance/INTERFACE-BOUNDARY-REGISTRY.md).

Internal application operations are typed commands/queries, initially in-process in the modular core; use gRPC only when an ADR justifies a remote boundary:
| Internal operation | Caller | Owner | Side effect / invariant |
|---|---|---|---|
| `IntentGateway.accept_intent` | API/BFF or constrained Strategy Gateway | Intent Gateway | Creates validated intent only |
| `RiskAuthority.evaluate_and_reserve` | Intent Gateway / authorized OMS workflow | Risk Authority | Deterministic decision and atomic reservation; never broker dispatch |
| `OMS.create_authorized_order` | Authorized intent/risk workflow | OMS | Persists canonical order and outbox |
| `EMS.create_execution_attempt_and_dispatch` | OMS outbox dispatcher only | EMS | New immutable attempt; exact pre-dispatch authorization |
| `EMS.request_cancel` | OMS cancellation workflow | EMS | Dispatches authorized cancellation request; not confirmed cancellation |
| `Reconciliation.run` | Authorized API application service / scheduler | Reconciliation | Read-only broker synchronization |
| `BrokerPort.*` | EMS mutation methods; approved reconciliation/read consumers | Broker Adapter | Adapter-private; vendor REST/WebSocket never exposed to client |

Internal operations are not public URLs. Do not expose risk reservation, order creation from arbitrary callers, EMS dispatch or BrokerPort mutation as public REST endpoints. Strategy workers emit TradeIntent only to the constrained Intent Gateway; AI tools cannot invoke execution operations.

## 4. Canonical intent example
~~~json
{
 "schema_version": "1.0.0", "environment": "DEMO",
 "account_ref": "018f0000-0000-7000-8000-000000000002",
 "instrument_id": "018f0000-0000-7000-8000-000000000003",
 "side": "BUY", "order_type": "MARKET", "quantity": "0.10",
 "protection": {"stop_loss":{"type":"PRICE","value":"1.07500"},
                "take_profit":{"type":"PRICE","value":"1.09000"}},
 "strategy_version": "sha256:...",
 "mission_id": "018f0000-0000-7000-8000-000000000004",
 "expires_at": "2026-12-24T12:00:00Z"
}
~~~
Canonical Airbase shape only; not proof all combinations supported by Capital.com. Capability validation precedes authorization and dispatch.

## 5. Responses/errors
Accepted async command returns 202, operation ID, current state, status URI and correlation ID. Broker ambiguity returns BROKER_OUTCOME_UNKNOWN; client queries state and never resubmits with a new key. Problem fields: type/title/status/detail/code/retryable/correlation_id/evidence_ref. Never expose stack traces, tokens, raw account IDs or raw broker payloads. Pagination uses opaque cursor and stable snapshot semantics. 429 includes Retry-After. Retry only safe/idempotent operations.

## 6. Internal gRPC
Protobuf packages include domain and major version. RPC deadlines mandatory; cancellation propagated. mTLS workload identity and audience-bound authorization on every call. Retry only explicitly idempotent methods; never automatically retry broker submit. Bound message size and stream flow. Unknown enum values tolerated in forward-compatible consumers; critical unknown commands rejected. CI checks protobuf compatibility.

## 7. Security and tests
Object-level authorization on every resource. Enforce environment/account/instrument scopes server-side. Request limits, schema validation, WAF, quotas and privileged-operation audit. OpenAPI 3.1 is REST contract source; generated clients pinned to schema. Tests: expired auth, cross-account/environment, stale version, duplicate key same payload, key reused with different payload, malformed decimal, rate limit, timeout, unknown broker outcome, pagination and no account lifecycle route.
