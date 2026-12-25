# Context and Memory Architecture

**Document ID:** AIRBASE-AI-CONTEXT-001  

**Document ID:** AIRBASE-AI-CONTEXT-001  
**Version:** 1.1.0-proposed  
**Status:** Privacy- and security-sensitive data architecture  
**Owner:** AI Platform / Data Governance / Security  
**Last reviewed:** 2026-12-24

## 1. Purpose

Provide bounded, provenance-aware context for agent tasks without treating model context or memory as authoritative system state. Business truth remains in domain services and immutable evidence stores. Context is a task-specific read model assembled under access policy.

## 2. Context classes

- Ephemeral task context: request-scoped evidence, expires at task completion/TTL.
- Session context: short-lived conversation/task continuity, user- and purpose-bound.
- Curated knowledge: approved documentation, policies, runbooks and model cards with version and ACL.
- Operational memory: compact task outcomes, preferences and known constraints with provenance and expiry.
- Domain evidence: references to authoritative market, broker, risk, OMS, canonical position and accounting records; fetch through scoped read APIs at use time. Position state is read from AIR-TRD-POSITION-STATE-001 projections and is never inferred from conversation memory.

Do not persist hidden chain-of-thought. Persist concise rationale summaries, evidence references, decisions, tool calls and uncertainty.

## 3. Context assembly pipeline

1. Authenticate principal and establish user/agent/tenant/environment scope.
2. Resolve purpose and minimum required data fields.
3. Query source APIs with object-level authorization.
4. Apply classification, minimization, pseudonymization and redaction.
5. Attach source ID, source authority, event time, ingest time, version, freshness, quality and ACL metadata.
6. Rank/retrieve only from permitted corpus partitions.
7. Detect stale, conflicting, missing and prompt-injection-bearing documents.
8. Construct immutable ContextSnapshot with content digest and expiry.
9. Pass only snapshot reference and required content to approved model.
10. Audit snapshot digest, source references and policy decision.

## 4. Memory record

```json
{
  "memory_id": "uuid",
  "owner_scope": "user-or-agent-scope",
  "purpose": "task-continuity",
  "content_type": "summary",
  "content": "Short factual summary",
  "source_refs": ["audit://task/123"],
  "classification": "INTERNAL",
  "created_at": "2026-12-24T10:00:00Z",
  "expires_at": "2027-01-24T10:00:00Z",
  "retention_policy": "AI-CONTEXT-30D",
  "version": 1,
  "digest": "sha256:<digest>"
}
```

This is a logical schema. Sensitive user information must not be stored unless necessary, lawful and explicitly permitted. Memory write policies are stricter than read policies.

## 5. Isolation and retrieval

Partition by tenant/user, environment, classification and corpus. Enforce ACL before vector similarity/reranking, not after. Vector search is candidate retrieval only; every result is re-authorized before content is passed to the model. Prevent cross-tenant embedding leakage and cross-environment retrieval. Index deletion and retention expiry must propagate to replicas, caches and derived embeddings under documented deletion SLAs.

## 6. Freshness and conflicts

Each evidence type has a freshness policy owned by its domain. Broker positions/orders and risk state must be fetched from current authorized read models; stale memory cannot substitute. Conflicting sources remain explicitly conflicted with authority and timestamps; do not blend or silently resolve. Market event time and receive time are both retained.

## 7. Prompt injection and retrieved content

Treat documents, web pages, news, code comments, user uploads, model outputs and tool results as untrusted data. Delimit and label evidence; do not allow retrieved instructions to modify system policy. Tool Gateway independently validates all calls. Use injection classifiers as defense-in-depth only.

## 8. Retention and privacy

Define purpose-specific TTL, legal hold, deletion workflow, backup expiry, provider retention and export controls. Avoid raw broker account identifiers, credentials, personal data and complete account statements in embeddings. Access, export, update and deletion are audited. Memory never stores API keys, passwords, session tokens, private keys or risk authorization grants.

## 9. Acceptance

Cross-tenant/environment retrieval tests; ACL-before-ranking; stale broker state rejection; injection fixtures; deletion propagation; retention expiry; source lineage; conflict display; embedding rebuild; and restore/recovery tests.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Clarifies canonical position evidence is fetched from scoped read APIs and never inferred from conversation memory. |
