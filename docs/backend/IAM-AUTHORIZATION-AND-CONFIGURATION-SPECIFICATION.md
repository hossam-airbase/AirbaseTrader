# Authentication, Authorization and Configuration Specification
**Document ID:** AIRBASE-BE-SEC-001 | **Version:** 1.0.0-proposed | **Status:** Security baseline; threat-model and penetration review required.

## 1. Identity model
Use established OIDC for humans with MFA and step-up for account selection, policy/config mutation, strategy deployment, emergency clearance and LIVE release. Service identity uses workload identity and short-lived credentials, preferably mTLS-bound. No shared static service passwords.
Identity types: human, service workload, strategy worker, AI agent, broker adapter and break-glass administrator. Each has subject, issuer, audience, authentication context, expiry and revocation state.

## 2. Authorization model
Combine RBAC and ABAC. RBAC supplies capabilities; ABAC constrains environment, account, instrument, strategy, mission, operation, time window and approval. Deny by default. Enforce at gateway and again in domain service/adapter.
Roles: Viewer, Analyst, Trader, RiskOperator, StrategyOperator, SecurityAdministrator, Auditor, ReleaseApprover. Separation of duties: policy author cannot alone approve/activate LIVE policy. Break-glass requires reason, short TTL and post-incident review.
Permissions: account:read, account:discover, market:read, strategy:deploy, intent:create, risk:evaluate, risk:reserve, order:submit, order:cancel, position:manage, policy:propose, policy:approve, emergency:suspend, emergency:clear, audit:read, release:live:approve.

## 3. Scope binding
Authorization binds principal/workload, operation, resource, environment, account, instrument, request digest, policy version, expiry and correlation ID. Grants cannot be widened by client input. Strategy grants are mission-scoped, expiring, revocable and instrument-allowlisted. AI has read tools and typed intent proposal only; no direct order or credential tool.

## 4. Environment isolation
DEMO and LIVE require separate deployment identity, secret namespace, endpoint configuration, network policy, data scope, telemetry labels and approval chain. No process switches environment after startup. Environment is not an untrusted request override. Account discovery is explicit and operator-selected; verify broker identity before binding. No DEMO-to-LIVE fallback.
Airbase must never disable, delete, deactivate, close or mutate the existence/configuration of Capital.com DEMO or LIVE accounts. Emergency suspension revokes Airbase grants and blocks new exposure only.

## 5. Secret management
Store secret references only. Fetch at runtime through managed secret provider; broker tokens stay inside adapter memory. Encrypt at rest/in transit, rotate with overlap, audit reads, prevent secret injection into logs/traces/prompts/crash dumps. CI uses short-lived OIDC credentials; no broker secret in PR/fork workflows.

## 6. Configuration schema
~~~yaml
schema_version: 1
service:
  name: broker-adapter
  instance_id: WORKLOAD_ID
environment: DEMO
broker:
  provider: capital_com
  endpoint_profile: capital-demo
  account_ref: OPERATOR_SELECTED_ACCOUNT_REF
  secret_ref: vault://airbase/demo/capital-com/api-token
trading:
  mutations_enabled: false
  allowed_operations: []
  require_risk_authorization: true
  require_atomic_reservation: true
  max_request_age_seconds: 5
risk:
  policy_version: APPROVED_POLICY_VERSION
  fail_closed_on_stale_account_state: true
  fail_closed_on_audit_unavailable: true
messaging:
  schema_registry: SCHEMA_REGISTRY
  consumer_max_lag_seconds: 2
observability:
  log_level: INFO
  metrics_enabled: true
  trace_sampling_ratio: 0.05
~~~
Template only; schema-aware provider substitution, not arbitrary shell interpolation.

## 7. Validation and activation
Use JSON Schema 2020-12 or typed equivalent. Reject unknown security-sensitive keys, wildcard scopes, endpoint mismatch, missing secret refs and DEMO/LIVE cross-binding. Lifecycle: DRAFT -> VALIDATED -> REVIEWED -> APPROVED -> SCHEDULED -> ACTIVE -> SUPERSEDED/REVOKED. Published config immutable and records author/reviewer/approver/digest/effective time/rollback version.
mutations_enabled is feature gate only, never sufficient authority. Dispatch requires independent authorization, reservation, account/environment verification, capability support and release gate. LIVE cannot be enabled by editing config/env alone.

## 8. Emergency controls
Suspend Airbase authorization, stop new exposure and pause strategy dispatch. Do not delete account refs, disable broker accounts, clear credentials, automatically close positions or erase open-order state. Existing orders/positions remain visible and follow separately approved incident disposition. Clear suspension separately with step-up authorization and fresh reconciliation.

## 9. Verification
Test token expiry/audience/issuer, MFA, role/attribute denial, cross-account/environment, worker boundary, AI prompt injection/tool scope, secret redaction/rotation, config tampering/rollback, emergency suspend/clear, absence of account lifecycle API and CI secret isolation. Penetration review precedes LIVE release.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds broker preference immutability and client-side read-only discovery constraints. |
