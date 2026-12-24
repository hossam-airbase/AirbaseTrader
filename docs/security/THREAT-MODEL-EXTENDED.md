# Extended Threat Model and Abuse-Case Register
**ID:** AIR-SEC-TM-002 | **Version:** 1.0.0-proposed | **Status:** Proposed; update per deployment

## Scope and trust boundaries
Assets: credentials/account identity, capital/margin/orders, risk reservations, fills/positions/ledger, market data, strategy/model artifacts, operator identity, audit, deployment artifacts and availability. Boundaries: browser/API; human/IAM; AI provider/tool gateway; strategy sandbox/intent gateway; service mesh; broker adapter; DEMO/LIVE; databases/audit; CI/registry/release; backup/control plane; third-party providers.

## Abuse-case register
| ID | Threat | Impact | Controls and required evidence |
|---|---|---|---|
| TM-001 | stolen broker token used outside adapter | unauthorized access/trading | vault ACL, egress allowlist, rotation; access and egress tests |
| TM-002 | DEMO identity paired with LIVE endpoint/token | live mutation or false state | immutable binding, isolated stores/secrets; cross-env tests |
| TM-003 | forged/replayed approval | unauthorized order | digest-bound expiry, nonce/idempotency; replay/revocation tests |
| TM-004 | concurrent strategies oversubscribe capital | excess exposure | atomic reservations and parent budgets; concurrency proof |
| TM-005 | timeout treated as failed submit | duplicate order | UNKNOWN state and reconcile-before-retry; fault injection |
| TM-006 | stale/poisoned quote sizes trade | loss | provenance/freshness, quarantine; stale/spoof tests |
| TM-007 | strategy escapes sandbox | broker/secret access | no credentials, egress deny, resource isolation; escape tests |
| TM-008 | prompt injection requests tools/secrets | unauthorized action | untrusted-input boundary and external tool gateway; red-team suite |
| TM-009 | workspace import injects script/policy | XSS/privilege change | schema allowlist and inert data; fuzz/XSS tests |
| TM-010 | IDOR across account APIs/streams | data breach | object authorization; IDOR/reconnect tests |
| TM-011 | stream/queue flood starves risk | unsafe control delay | bounded queues, backpressure, isolation; overload tests |
| TM-012 | DB rollback hides fills/reservations | false financial state | append-only evidence and broker reconciliation; restore drill |
| TM-013 | audit rewrite by privileged user | non-reconstructable incident | append-only roles, checkpoints, independent backup; tamper drill |
| TM-014 | dependency/action compromise | malicious release | pinned digests, SBOM, provenance; signature verification |
| TM-015 | insider alters risk/LIVE scope | unauthorized exposure | dual control, step-up, independent approvals; grant audit |
| TM-016 | notification provider outage hides alert | delayed response | durable inbox, alternate route, escalation; outage exercise |
| TM-017 | broker outage leaves stale positions | new exposure risk | stale/unknown state, scope freeze, reconciliation; outage drill |
| TM-018 | KMS key unavailable/compromised | data loss/exposure | key separation and recovery; restore-with-rotation drill |
| TM-019 | telemetry/support bundle leaks personal data | privacy breach | allowlist/redaction/export auth; canary test |
| TM-020 | emergency control disables broker account | permanent account/config loss | lifecycle APIs excluded; static inventory and drill |

## Risk scoring and secure degradation
Score likelihood and impact 1–5; impact includes financial loss, unauthorized exposure, data breach, audit failure, legal harm and recovery duration. Inherent score = likelihood × impact. Residual score requires tested controls; architecture-only scoring is not accepted. Critical residual risk blocks production; high residual requires accountable acceptance, compensating control, expiry and owner.

When IAM, risk, reservation, audit, market freshness, broker reconciliation or authorization is unavailable/unknown, deny new exposure. Preserve read-only visibility, evidence capture, incident notification and safe reconciliation. Never infer flatness or absence from timeout/cache.

Review on architecture, broker permission, AI tool/provider, dependency, deployment change, incident and before LIVE release. Record threat owner, control, test, evidence and residual acceptance.
