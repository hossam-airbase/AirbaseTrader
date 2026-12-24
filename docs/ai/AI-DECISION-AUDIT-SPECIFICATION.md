# AI Decision Audit Specification

**Document ID:** AIRBASE-AI-AUDIT-001  

**Document ID:** AIRBASE-AI-AUDIT-001  
**Version:** 1.1.0-proposed  
**Status:** Mandatory evidence contract  
**Owner:** Audit Platform / AI Governance  
**Last reviewed:** 2026-12-24

## 1. Purpose and authority

Record enough evidence to reconstruct what an AI component was asked, what authorized context it received, which model/prompt/tools it used, what it returned, what policy permitted or denied, and how a human/domain service acted afterward. This is an evidence system, not an alternative trading ledger or an assumption that model reasoning is fully observable.

## 2. Required event types

AI_TASK_ACCEPTED, CONTEXT_SNAPSHOT_CREATED, INFERENCE_REQUESTED, INFERENCE_COMPLETED, INFERENCE_FAILED, OUTPUT_VALIDATED, OUTPUT_REJECTED, TOOL_AUTHORIZATION_GRANTED, TOOL_AUTHORIZATION_DENIED, TOOL_INVOKED, TOOL_COMPLETED, TOOL_FAILED, PROPOSAL_CREATED, PROPOSAL_EXPIRED, HUMAN_REVIEWED, AGENT_QUARANTINED, MODEL_PROMOTED, MODEL_REVOKED, EVALUATION_COMPLETED.

## 3. Event envelope

Fields: event_id; schema_version; event_type; producer identity/version; task_id; agent_id/version/artifact digest; model/provider/revision/adapter; prompt bundle digest; context snapshot digest and source references; for position proposals include canonical position ID, aggregate version, source watermark and broker fact references; tool ID/version and argument/result digests; policy/grant IDs and decision; user/delegation reference; environment/scope; created_at and observed_at; correlation/causation IDs; status; uncertainty; retention class; integrity metadata.

Do not store hidden chain-of-thought, raw secrets, authentication headers or unnecessary personal data. Store concise rationale summary and evidence references. Raw prompt/response retention is disabled by default; enable only with approved purpose, classification, retention and redaction.

## 4. Provenance distinctions

Label separately:
- source facts and source authority;
- retrieved documents and their versions;
- model-generated claims;
- model confidence/uncertainty;
- validator results;
- tool authorization decision;
- tool side effect/result;
- human decision;
- downstream domain-service decision;
- broker-confirmed fact and accounting posting.

Never infer a broker fill, position, risk authorization or financial result from model output.

## 5. Integrity and persistence

Use transactional outbox for audit event publication and append-only storage with integrity manifests/hash chaining or equivalent tamper evidence. Keys are managed outside the audit store. Access, export, retention, legal hold and deletion actions are themselves audited. AI audit unavailability blocks consequential tool side effects. Corrections append a superseding event; original records remain preserved.

## 6. Correlation and reconstruction

Correlate task, parent/child tasks, inference, context, tool calls, proposal, human review and downstream domain events. Provide read-only reconstruction APIs and exports. Mark missing, late, redacted, unavailable and contradictory evidence explicitly. Reproducibility class must distinguish exact rerun from configuration/evidence reconstruction and nondeterministic hosted inference.

## 7. Retention and access

Retention is purpose- and jurisdiction-specific. Restrict raw payloads more tightly than metadata. Apply encryption at rest/in transit, key rotation, least-privilege query access, immutable export logs and deletion propagation where lawful. Do not silently remove evidence under legal hold or alter it to satisfy a model request.

## 8. Acceptance

Crash/outbox consistency; duplicate event handling; hash verification; key rotation; access/export audit; redaction; retention/deletion propagation; cross-tenant isolation; timeline reconstruction; missing-evidence handling; and proof that model outputs cannot mutate audit history or accounting ledger.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds position ID/version/source watermark to proposal audit evidence and reinforces separation from broker/accounting facts. |
