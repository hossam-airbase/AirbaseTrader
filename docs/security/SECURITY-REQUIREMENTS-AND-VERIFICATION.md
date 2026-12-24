# Security Requirements and Verification Specification
**ID:** AIR-SEC-REQ-002 | **Version:** 1.0.0-proposed | **Status:** Proposed; implementation evidence required

## Authority and invariants
Protect capital, broker credentials, account identity, orders, risk policy, positions, financial records, operator identity, AI/tool access and availability. Authorization is enforced at every service boundary; UI visibility is never authorization. EMS independently verifies identity, scope, policy, reservation, command digest and expiry.

Airbase may suspend its own exposure-increasing actions but SHALL NEVER disable, delete, deactivate, close or modify the existence/configuration of the user's Capital.com DEMO or LIVE accounts. Broker-account lifecycle operations are excluded from adapter commands and permission catalogues.

## Normative security requirements
| ID | Requirement | Required evidence |
|---|---|---|
| SEC-001 | Human and service identities are unique; humans use MFA and privileged actions use step-up. | Identity/MFA tests |
| SEC-002 | Deny-by-default RBAC+ABAC evaluates tenant, workspace, environment, account, resource, action and classification. | Complete positive/negative authorization matrix |
| SEC-003 | High-impact approvals bind immutable payload digest, scope, policy version, expiry and approver identity. | Edit invalidation, replay and revocation-race tests |
| SEC-004 | Broker credentials and broker egress are adapter-only. | IAM graph and network egress tests |
| SEC-005 | Secrets never enter source, image layers, prompts, logs, traces, dumps or fixtures. | Secret scans and canary redaction tests |
| SEC-006 | DEMO/LIVE credentials, endpoints, stores, queues, caches and authorization scopes are isolated; no fallback. | Cross-environment negative/property tests |
| SEC-007 | Mutations are authenticated, authorized, schema-validated, idempotent and audited. | API fuzz, replay and audit tests |
| SEC-008 | EMS verifies risk authorization and atomic reservation against canonical command digest immediately before dispatch. | Bypass/concurrency/expiry tests |
| SEC-009 | Unknown account/order/position state blocks new exposure until broker reconciliation. | Fault injection and recovery dossier |
| SEC-010 | Audit is append-only to application roles, integrity checked and independently backed up. | Tamper and restore drills |
| SEC-011 | AI output/retrieved content cannot grant tools or execution authority. | Prompt-injection and tool misuse suite |
| SEC-012 | Object authorization applies to API, UI, stream, replay and reconnect. | IDOR and stream-scope tests |
| SEC-013 | Queues, payloads, concurrency, retries and requests are bounded; overload is observable. | DoS/load tests |
| SEC-014 | Security events are classified, retained and access-audited. | SIEM delivery/access evidence |
| SEC-015 | Dependencies/actions/images are pinned; SBOM, vulnerability disposition and signed provenance accompany release. | CI attestation bundle |
| SEC-016 | Production changes are reviewed, attributable, staged and rollback-tested. | Deployment/rollback drill |
| SEC-017 | Personal/financial data is minimized, encrypted, scoped and governed by retention/legal schedule. | Data inventory and lifecycle tests |
| SEC-018 | Emergency suspension blocks new Airbase exposure but preserves account existence, monitoring, position visibility, reconciliation and evidence. | Emergency drill and account-preservation evidence |

## Control implementation
Identity plane: OIDC human sessions and short-lived workload identities. Policy plane: centralized decision point; persist policy version and decision ID. Execution plane: EMS revalidates authorization; no trusted client booleans. Network plane: default-deny egress; broker route only from adapter. Data plane: envelope encryption, row/object authorization, immutable evidence. Build plane: protected refs, isolated runners, pinned actions, signed artifacts. AI plane: expiring scoped tools, external authorization at dispatch.

## Adversarial verification
Test cross-account IDOR, DEMO/LIVE confusion, stale/revoked approval, duplicate command, ambiguous broker timeout, strategy broker egress, prompt injection, malicious workspace import, audit rewrite, secret leakage, dependency substitution, queue exhaustion and stale-backup restore.

## Release acceptance
Critical/high unresolved findings block release unless an accountable security and risk owner approve a time-bounded exception and compensating control. Evidence binds exact commit/artifact/config, scanner versions, findings/dispositions, test reports, SBOM, provenance, approvals and residual risks. Passing scanners alone is not certification.
