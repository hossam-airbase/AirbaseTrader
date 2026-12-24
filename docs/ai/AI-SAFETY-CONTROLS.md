# AI Safety Controls

**Document ID:** AIRBASE-AI-SAFETY-001  

**Document ID:** AIRBASE-AI-SAFETY-001  
**Version:** 1.1.0-proposed  
**Status:** Mandatory control baseline  
**Owner:** Security Engineering / AI Governance  
**Last reviewed:** 2026-12-24

## 1. Threat model

Assets include capital, broker account access, trading permissions, risk policy, user data, secrets, source code, model artifacts and immutable audit evidence. Threats include prompt injection, tool abuse, data exfiltration, hallucinated facts, model drift, compromised provider, malicious agent package, cross-tenant leakage, denial of service, runaway cost, unsafe delegation and replay of prior outputs.

## 2. Defense layers

- Identity: OIDC for humans; workload identity/mTLS for services; short-lived credentials.
- Authorization: deny-by-default RBAC+ABAC and exact scoped grants.
- Network: agent workloads cannot route to broker endpoints, secret stores or trading write databases.
- Data: classification, minimization, ACL-filtered retrieval, redaction and retention.
- Model: approved revisions, structured outputs, content limits, safety evaluation and provider isolation.
- Tools: purpose-built allowlist, schema validation, reauthorization at dispatch, idempotency and audit.
- Domain: deterministic risk, OMS/EMS policy and reconciliation independently validate proposals.
- Operations: rate/cost budgets, deadlines, circuit breakers, quarantine and incident runbooks.
- Audit: append-only records with integrity verification and restricted access.

## 3. Hard prohibitions

AI MUST NOT:
- read secret values or broker credentials;
- invoke raw broker APIs or submit/amend/cancel orders;
- create risk reservations or override deterministic risk;
- modify risk limits, identity, grants or its own permissions;
- modify Capital.com account preferences, hedging mode, leverage or other broker account configuration;
- enable LIVE trading or change environment/account selection;
- disable, delete, deactivate, close or modify the existence/configuration of Capital.com DEMO or LIVE accounts;
- delete or rewrite audit evidence;
- treat generated text as broker/accounting truth or infer position CLOSED/ACTIVE_CONFIRMED protection from a proposal;
- autonomously install unreviewed models, tools, code or dependencies into production.

## 4. Trade-related guardrails

AI-generated trade candidates are proposals only. TradeIntent Gateway validates schema, instrument, expiry and evidence. Risk Authority independently computes sizing and limits and atomically reserves capacity. Any material change to price, side, quantity, instrument, account, stop, target or expiry invalidates prior approval and requires a fresh evaluation. ITM proposals are similarly version-bound. Closing/reducing positions remains constrained by broker capability, account scope, execution policy and reconciliation; AI does not call EMS.

## 5. Fail-safe behavior

Provider/model/agent failure must not impair deterministic risk, position monitoring, reconciliation, operator suspension or emergency incident controls. If context is stale or contradictory, no exposure-increasing proposal is actionable. If policy/audit/tool authorization is unavailable, deny tool side effects. Emergency AI shutdown quarantines agent execution and revokes AI grants only; it does not disable broker accounts or stop existing-position monitoring.

## 6. Human oversight

Require explicit human review for agent/model promotion, sensitive data-class expansion, new tool class, changes to risk-affecting recommendations, and any action outside pre-approved read/proposal scope. No model can self-approve. Human approval is bound to exact artifact/model/prompt/context digest and expires; material mutation invalidates it.

## 7. Incident classes and response

P0: suspected unauthorized broker access, secret exfiltration, cross-tenant data exposure, policy bypass or audit tampering. Immediately revoke AI grants, isolate affected AI workloads, preserve evidence, rotate exposed credentials through authorized security process, assess domain side effects and notify incident command. Do not alter broker account existence/configuration.

P1: unsafe recommendation pattern, model drift, repeated schema violations, runaway cost, provider compromise without confirmed exfiltration. Suspend affected model/agent, switch to approved safe fallback or non-AI workflow, preserve audit and evaluate scope.

P2: elevated latency, low-quality retrieval or non-critical task failures. Degrade gracefully and create tracked remediation.

## 8. Verification

Red-team prompt injection; secret canary exfiltration; SSRF/egress; tool permission escalation; environment confusion; stale context; model hallucination; agent loops; denial of service; provider outage; audit outage; and emergency quarantine with existing positions still observable.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds broker preference mutation and unconfirmed position/protection state to forbidden AI actions. |
