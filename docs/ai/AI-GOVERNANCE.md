# AI Governance, Agent Runtime and Tool Authorization

**Document ID:** AIRBASE-AI-GOV-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed runtime specification; enforcement and independent security review pending  
**Owner:** AI Governance / Security Engineering  
**Last reviewed:** 2026-12-24

**Status:** Proposed runtime specification. agent.md is the contributor contract; this document defines controls that software must enforce.

## 1. Governing rule

Models produce analysis and proposals. Deterministic services own identity, permissions, risk, reservations, order state, broker execution, position lifecycle, reconciliation and audit durability. Canonical position states and broker position identity are owned by AIR-TRD-POSITION-STATE-001. Prompts are not security boundaries; structured model output is still untrusted input.

## 2. Components

| Component | Responsibility | Authority |
|---|---|---|
| Agent Registry | Agent identity, role, owner, version and lifecycle | No trading authority |
| Model Registry | Provider/model/version, artifact digest and evaluation | No policy authority |
| Prompt Registry | Versioned templates, schemas and approvals | No tool grant |
| Context Builder | Permission-filtered, time-bounded evidence | Scoped read |
| Policy/Tool Gateway | Allowlist, schema, scope, expiry and rate limits | Sole tool authorization point |
| Inference Router | Provider routing, timeout and cost control | Model invocation |
| Output Validator | Schema, provenance, bounds and freshness | Reject invalid output |
| Evaluation Service | Offline/online quality and drift | Promotion recommendation |
| Audit Recorder | Inputs, versions, outputs, calls and policy decisions | Append-only evidence |

## 3. Capability classes

- READ: approved market, portfolio, risk explanation and documentation views.
- ANALYZE: bounded analytical transforms.
- PROPOSE: typed TradeIntent candidate or ManagementProposal; never executable.
- ENGINEERING: scoped code/document changes and pull requests.
- OPERATE: narrowly approved actions such as pausing a worker or requesting reconciliation, subject to external policy.
- FORBIDDEN: secret retrieval, risk-policy change, grant self-modification, broker-account disable/delete/deactivate/close, broker preference mutation (including Capital.com PUT /accounts/preferences), audit rewrite, raw broker execution, direct position mutation, LIVE activation or authorization bypass.

A grant binds agent, model/version where appropriate, environment, resource, action, argument schema, rate/compute budget, expiry, approver and revocation state. Enforcement occurs in gateway and service identity, not in the prompt.

## 4. Lifecycle

REGISTERED → EVALUATED → APPROVED_FOR_SCOPE → ACTIVE → SUSPENDED/QUARANTINED → RETIRED.

Promotion requires owner, use case, model/prompt version, data classification, threat review, offline evaluation, permission review, rollback and expiry. Material model, prompt, tool or data-source changes trigger re-evaluation. A model cannot approve itself.

## 5. Recommendation contract

Every output records recommendation ID/type, agent/model/prompt versions, environment/account scope if relevant, creation/expiry, evidence references and freshness, structured bounded action, reason codes, uncertainty semantics, calibration metadata if probability is claimed, policy validation and correlation/causation IDs.

Stale, ungrounded, invalid or out-of-scope output is rejected or retained as non-actionable research.

## 6. Trading boundaries

Strategy agent emits TradeIntent candidate only. ITME emits ManagementProposal only. Risk agent explains deterministic decisions but cannot edit policy. Market intelligence emits timestamped observations. Research emits reproducible experiment artifacts. Orchestrator delegates tasks but cannot override risk or activate LIVE.

All exposure increases re-enter deterministic risk and atomic reservation. AI cannot create reservations or call OMS/EMS directly. Reductions and closes remain policy-bounded, broker-capability-checked and reconciled.

## 7. Evaluation and monitoring

Offline evaluation includes grounding, schema adherence, calibration, injection resistance, data exfiltration, tool misuse, refusal correctness and missing/stale data. Online monitoring includes latency, errors, tool denials, drift, cost, human overrides and recommendation outcomes. Shadow evaluation precedes operational use. Maintain canary, rollback and AI recommendation suspension without impairing risk, reconciliation or operator access.

## 8. Privacy/provider controls

Classify and minimize context before provider routing. Never send broker credentials, raw account identifiers or unnecessary statements to models. Review provider retention/training terms and jurisdictional transfer before production. Provider outage degrades to deterministic non-AI operation.

## 9. Acceptance

- [ ] Agents cannot read secret values or access broker network routes.
- [ ] Grants are externally enforced, scoped, expiring and revocable.
- [ ] Outputs and tool calls trace to model/prompt/evidence versions.
- [ ] Hostile input cannot alter policy or tool scope.
- [ ] Proposals cannot dispatch without risk and OMS/EMS.
- [ ] Model outage does not disable risk, reconciliation or position visibility.
- [ ] Model/prompt changes trigger required evaluation.
- [ ] LIVE activation is unavailable to AI tools.

## Normative AI engineering specifications

This governance document is the policy overview. Detailed implementation contracts are indexed in [AI Engineering Specifications](README.md): system architecture, agent manifests/lifecycle, agent messaging, model/provider integration, inference APIs, tool permissions, context and memory, safety controls, model evaluation and decision audit. Prompts are never an authorization boundary; the Tool Gateway and domain services enforce policy.


## Position and broker authority

Agents may read scoped, broker-reconciled position projections and may emit ManagementProposal against a position ID, aggregate version and source watermark. They cannot transition a position to CLOSED, claim protection ACTIVE_CONFIRMED, create or release a risk reservation, or invoke BrokerPort. Risk Authority decides; OMS/EMS dispatches; broker facts and reconciliation update position state.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds document identity, position state authority and explicit prohibitions on broker preference mutation and direct position changes. |
