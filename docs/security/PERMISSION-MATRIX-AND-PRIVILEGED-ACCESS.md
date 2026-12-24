# Permission Matrix and Privileged Access Model
**ID:** AIR-SEC-IAM-003 | **Version:** 1.0.0-proposed | **Status:** Proposed

## Authorization model
Use RBAC for job function and ABAC for tenant, workspace, environment, account, instrument, action, risk tier, data classification, time and approval context. Effective permission is the intersection of role grant, resource scope, policy constraints, system state and required approval. Default deny. Evaluate server-side on every request and stream reconnect.

Every decision records subject/workload, grant version, action/resource, tenant/workspace, environment/account, policy version, decision/reason, timestamp, correlation ID and approval references.

## Baseline permission matrix
R=read; P=propose; A=approve within delegated scope; X=execute through controlled service only; M=administer; —=denied. This is a baseline, not a grant to any real identity.

| Capability | Viewer | Research | Trader/Operator | Risk Officer | Security Admin | Platform Ops | AI/Strategy |
|---|---:|---:|---:|---:|---:|---:|---:|
| Market data | R | R | R | R | — | R | scoped R |
| Account/orders/positions | scoped R | scoped R | scoped R | scoped R | — | operational R | — |
| Strategy/research artifacts | R | P/M workspace | P | R | — | operational R | scoped P |
| Trade intent | — | P simulation | P | — | — | — | P only |
| Risk policy view/change | R/— | R/— | R/P | R/A+dual control | — | R | — |
| Approve exposure increase | — | — | A only if separately entitled | A within mandate | — | — | — |
| Order mutation | — | — | X via OMS/EMS + authorization | — | — | emergency suspension only | — |
| Airbase suspension | — | — | request | approve/execute by policy | containment request | execute runbook | request |
| Secret plaintext | — | — | — | — | no routine plaintext | workload-scoped | — |
| IAM grants | — | — | — | — | M + dual control | — | — |
| Audit evidence | scoped R | scoped R | scoped R | scoped R | security R | operational R | — |
| Deployment promotion | — | — | — | risk approval | security approval | X | — |
| LIVE activation | — | — | explicit operator action after gates | risk approval | security approval | cannot self-authorize | — |
| Broker account lifecycle/config | — | — | — | — | — | — | — |

No role receives an Airbase capability to disable/delete/deactivate/close or alter existence/configuration of Capital.com DEMO or LIVE accounts.

## Separation of duties
Policy author cannot solely approve own high-impact policy. Release author cannot be sole security/risk/operations approver. LIVE requires independent engineering, risk, security/legal as applicable, operations and explicit operator authorization bound to exact artifact/config/account scope. Break-glass is time-limited, scoped, approved, alerted and post-reviewed. Workloads cannot grant themselves or child processes privileges.

## Decision algorithm
Authenticate; resolve canonical resource and tenant; require explicit environment/account; evaluate RBAC/ABAC and current policy; verify step-up, digest, expiry, revocation and separation of duties; for execution verify risk decision, reservation, broker capability and health/reconciliation; emit immutable decision evidence. Policy-service failure denies protected actions.

## Verification and operations
Test role × action × resource × environment, IDOR, stale grants, revocation races, expired/replayed approvals, privilege escalation, missing context, policy outage, workload impersonation and break-glass expiry. Perform quarterly entitlement recertification; immediate revoke on termination/compromise; alert on grant changes.
