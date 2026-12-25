# Inference API Contracts

**Document ID:** AIRBASE-AI-API-001  

**Document ID:** AIRBASE-AI-API-001  
**Version:** 1.1.0-proposed  
**Status:** Internal and external API contract  
**Owner:** AI Platform / API Engineering  
**Last reviewed:** 2026-12-24

## 1. API surface

All endpoints are authenticated over TLS and authorize caller, agent, model, environment, data classification and purpose. Internal service-to-service calls use workload identity/mTLS. Example paths are proposed and require OpenAPI generation.

| Method/path | Purpose |
|---|---|
| POST /v1/ai/tasks | Create bounded inference task |
| GET /v1/ai/tasks/{task_id} | Read task state/result |
| POST /v1/ai/tasks/{task_id}:cancel | Cancel task |
| POST /v1/ai/agents/{agent_id}:invoke | Invoke approved agent |
| POST /v1/ai/proposals/trade-intents | Submit candidate for domain validation only |
| POST /v1/ai/proposals/management | Submit position-management proposal (position ID/version/watermark bound; no execution) |
| GET /v1/ai/models | List caller-visible approved models |
| GET /v1/ai/agents | List caller-visible agent manifests |
| GET /v1/ai/evaluations/{evaluation_id} | Read evaluation evidence |

There is deliberately no inference endpoint for broker order submission, direct position mutation, risk-policy mutation, account lifecycle or preference mutation, permission grants or LIVE activation. A management proposal MUST include position_id, expected_aggregate_version, source_watermark, action, proposed quantity/price bounds, evidence references and expiry. The server re-fetches the canonical position projection and Risk Authority evaluates the exact proposal. A management proposal is not a risk decision, reservation or OMS command.

## 2. Task request

```json
{
  "agent_id": "market-analyst",
  "agent_version": "1.0.0",
  "task_type": "market_assessment",
  "environment": "DEMO",
  "scope": {"instrument_ids": ["canonical-id"]},
  "context_refs": ["evidence://market-snapshot/abc"],
  "input": {"question": "Assess current regime"},
  "deadline_ms": 15000,
  "idempotency_key": "client-generated-key"
}
```

Server derives caller identity and allowed scope; client-provided environment/scope are constraints, never grants. Request is rejected if it exceeds caller grant.

## 3. Response contract

Return task_id, state (ACCEPTED/RUNNING/COMPLETED/FAILED/CANCELLED/EXPIRED), created_at, deadline, agent/model/prompt revisions, result schema/version, evidence references, uncertainty and audit reference. Long-running tasks return 202 and are polled or delivered over authorized event stream. Do not return hidden reasoning traces.

## 4. Errors

Use stable machine-readable codes: AUTHENTICATION_REQUIRED, PERMISSION_DENIED, SCOPE_MISMATCH, ENVIRONMENT_MISMATCH, AGENT_NOT_APPROVED, MODEL_NOT_APPROVED, CLASSIFICATION_DENIED, SCHEMA_INVALID, CONTEXT_STALE, DEADLINE_EXCEEDED, RATE_LIMITED, COST_BUDGET_EXCEEDED, PROVIDER_UNAVAILABLE, AUDIT_UNAVAILABLE, IDEMPOTENCY_CONFLICT, TASK_CANCELLED. Include correlation_id and safe diagnostic; never include secrets or provider prompt contents.

## 5. Idempotency and concurrency

Idempotency key is scoped to principal, endpoint and canonical request digest. Same key + same digest returns same task; same key + different digest returns conflict. Task leases and cancellation are persisted. Tool-call idempotency is separately enforced at Tool Gateway. API retries never imply repeated tool execution.

## 6. Security

Object-level authorization on every task, result, evidence reference and proposal. Prevent IDOR and cross-environment reads. Rate limits by principal, agent, model and tenant. Validate JSON size/depth, content type, schema and timeouts. Audit all consequential requests and denials.

## 7. Acceptance

OpenAPI schema validation; authentication/authorization matrix; IDOR tests; replay/idempotency; cancellation; deadline; oversized JSON; cross-environment denial; no execution endpoints; audit failure; and safe error redaction.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Binds management proposals to position ID/version/watermark and confirms no inference endpoint executes broker or position mutations. |
