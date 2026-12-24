# Model Integration Specification

**Document ID:** AIRBASE-AI-MODEL-001  
**Version:** 1.1.0-proposed
**Status:** Provider-neutral integration contract  
**Owner:** AI Platform / Model Runtime  
**Last reviewed:** 2026-12-24

## 1. Supported model classes

Text/reasoning models, embedding models, rerankers, classification models, time-series/forecasting models and approved local models may be integrated behind provider adapters. A model's output is advisory unless a deterministic domain contract explicitly consumes a validated typed result. No model is a source of broker truth, position state, risk authorization or execution permission.

## 2. Model registry record

Required fields: model_id, provider, provider_model_name, immutable provider revision where available, modality, context/token limits, supported structured-output modes, tool-call support, region/residency, retention/training terms, data classification ceiling, adapter version, evaluation report, security review, owner, lifecycle state and approval expiry. If provider does not expose an immutable revision, record the limitation and pin adapter/config; production use requires an explicit risk acceptance.

## 3. Adapter interface

```text
ModelAdapter.invoke(
  ModelRequest,
  Deadline,
  CancellationToken
) -> ModelResponse | ProviderError
ModelAdapter.health() -> ModelHealth
ModelAdapter.capabilities() -> ModelCapabilities
```

ModelRequest includes request_id, model revision, system/prompt bundle digest, messages/context references, response schema, generation parameters, safety profile, classification label, token/cost budget and deadline. ModelResponse includes provider request ID, resolved model revision, structured payload, finish reason, usage, timing, safety metadata and raw-response digest. Raw provider text is not trusted.

## 4. Routing and resilience

Inference Router selects only approved models compatible with data classification, region, modality, output schema, cost budget and task profile. Fallback must be pre-approved and equivalent for the task; fallback does not inherit permissions or imply equivalent quality. No fallback to an unreviewed provider. Circuit breakers, concurrency limits, timeout, cancellation, bounded retries and per-provider budgets are mandatory. Do not retry non-idempotent tool calls through model routing.

## 5. Data protection

Classify/minimize/redact context before provider transmission. Never send secrets, access tokens, full broker credentials, authentication headers, unnecessary raw account identifiers or unrelated personal data. Provider retention, training use, subprocessors, residency, deletion and breach terms must be assessed before approval. Use pseudonymous scoped account references where possible. Log payload digests and approved evidence references rather than full sensitive prompts by default.

## 6. Model lifecycle

PROPOSED → SECURITY_REVIEW → EVALUATED → APPROVED → SHADOW → CANARY → ACTIVE → SUSPENDED/REVOKED. Model revision, adapter, tokenizer, prompt bundle, system policy or retrieval change may alter behavior and requires evaluation. Rollback is to an immutable approved tuple.

## 7. Determinism and reproducibility

Capture model/provider revision, adapter, prompt digest, tool schemas, sampling parameters, seed where supported, context snapshot digest, retrieval corpus version and timestamp. Exact deterministic reproduction may be impossible for hosted stochastic models; record reproducibility class (EXACT, CONFIG_REPLAY, EVIDENCE_RECONSTRUCTION, NONDETERMINISTIC) and do not claim exact replay where unsupported.

## 8. Acceptance

Provider contract tests; timeout/cancel; malformed structured output; model revision drift; region/classification routing; secret-redaction tests; provider outage; rate/cost limits; fallback equivalence; retention-policy review; and rollback verification.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds owner/review metadata and explicitly states model outputs cannot be broker truth, position state or authorization. |
