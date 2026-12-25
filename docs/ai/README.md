# AI Engineering Specifications

**Document ID:** AIRBASE-AI-MASTER-001  
**Version:** 1.1.0-proposed  
**Status:** Normative design package; implementation and independent acceptance pending.  
**Owner:** AI Platform / AI Governance  
**Last reviewed:** 2026-12-24

## Mission and authority

Airbase AI is a governed intelligence/proposal plane. It may analyze, explain, research, delegate bounded tasks and submit typed proposals. It cannot authorize capital, change risk policy, access broker credentials, call broker APIs, execute orders, activate LIVE, change broker account lifecycle or rewrite evidence.

Deterministic IAM, Risk Authority, OMS/EMS, broker adapter, reconciliation, Portfolio Accounting and audit services remain authoritative. Model output and retrieved context are untrusted input.

## Architecture flow

```mermaid
flowchart LR
  HUMAN[Human / Platform API] --> GW[Agent Gateway]
  GW --> ORCH[Orchestrator]
  ORCH --> CTX[Context Builder]
  CTX --> MEM[Scoped Retrieval / Memory]
  ORCH --> IR[Inference Router]
  IR --> MODEL[Approved Model Providers]
  ORCH --> TG[Tool Gateway]
  TG --> DOMAIN[Read APIs / Proposal APIs]
  ORCH --> VAL[Output Validator]
  REG[Agent / Model / Prompt Registry] --> ORCH
  ORCH --> AUD[Append-only AI Audit]
  TG --> AUD
  IR --> AUD
  EVAL[Evaluation / Safety Monitor] --> REG
```

## Document catalogue

| Document | Normative scope |
|---|---|
| [AI System Architecture](AI-SYSTEM-ARCHITECTURE.md) | Components, trust boundaries, inference flow, failure behavior and deployment |
| [AI Agent Specifications](AI-AGENT-SPECIFICATIONS.md) | Agent manifest, roles, lifecycle, isolation and delegation |
| [Agent Communication Contracts](AGENT-COMMUNICATION-CONTRACTS.md) | Message envelope, schema evolution, ordering, replay and failure handling |
| [Model Integration](MODEL-INTEGRATION-SPECIFICATION.md) | Provider adapters, registry, routing, privacy, resilience and reproducibility |
| [Inference API Contracts](INFERENCE-API-CONTRACTS.md) | Endpoints, request/response, errors, idempotency and API security |
| [AI Tool Permission Matrix](AI-TOOL-PERMISSION-MATRIX.md) | Capability matrix, grant schema, dispatch enforcement and revocation |
| [Context and Memory Architecture](CONTEXT-AND-MEMORY-ARCHITECTURE.md) | Context assembly, provenance, retrieval ACLs, memory, retention and injection |
| [AI Safety Controls](AI-SAFETY-CONTROLS.md) | Threat model, prohibitions, fail-safe, oversight and incident response |
| [Model Evaluation Procedures](MODEL-EVALUATION-PROCEDURES.md) | Dataset governance, metrics, red-team, shadow/canary and promotion |
| [AI Decision Audit](AI-DECISION-AUDIT-SPECIFICATION.md) | Evidence events, provenance, integrity, reconstruction and retention |
| [AI Governance](AI-GOVERNANCE.md) | Repository-wide policy overview and authority boundary |
| [AI Integration Reference Review](../research/AI-INTEGRATION-REFERENCE-REVIEW.md) | Component mapping and adoption gates for NautilusTrader, LEAN, Freqtrade and Hummingbot |

## Core invariants

1. Models produce analysis/proposals; deterministic services authorize.
2. Tool calls are independently authorized outside the model.
3. Agents cannot access secrets, broker endpoints or trading write stores.
4. Child agents receive attenuated explicit grants; no implicit privilege inheritance.
5. Context is permission-filtered before retrieval and carries source/freshness provenance.
6. Memory is scoped, expiring, privacy-minimized and never authoritative business state.
7. AI failure cannot impair deterministic risk, reconciliation, position visibility or operator emergency controls.
8. Model/agent/prompt/tool/data changes trigger impact-based evaluation.
9. Audit records distinguish model-generated claims from tool outcomes, human decisions, broker facts and ledger postings.
10. Capital.com DEMO and LIVE accounts must never be disabled, deleted, deactivated, closed or have their existence/configuration modified by Airbase.

## Integration contracts

- Strategy assistant -> TradeIntent Gateway: proposal only; no direct OMS/EMS route.
- Position analyst -> ITME proposal API: ManagementProposal only; no broker mutation.
- Risk explainer -> read-only RiskDecision API.
- Operations assistant -> request-only runbook actions; platform authorization decides.
- Engineering agent -> isolated repository/CI sandbox; no production secrets or deployment authority.
- AI audit -> Black Box via append-only event integration; it does not own financial ledger.

## Delivery and status

Requirements REQ-AI-010–025 are registered in SRS and traceability. Epic E23 defines implementation and acceptance. The package is Specified, not Implemented, Tested, Integrated or Production-approved. Provider choices, retention/legal terms, SLOs, model thresholds and production scopes require evidence and approval.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Aligns AI package index to canonical position state authority and agent proposal-only boundaries. |
