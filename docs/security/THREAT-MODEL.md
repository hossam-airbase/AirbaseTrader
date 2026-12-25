# Threat Model and Security Requirements

**Document ID:** AIRBASE-SEC-THREAT-001  
**Version:** 1.0.0-proposed  
**Status:** Initial threat model; implementation/deployment-specific STRIDE review and security approval pending  
**Owner:** Security Engineering  
**Last reviewed:** 2026-12-24

**Status:** Initial threat model; update against actual implementation and deployment.

## 1. Security objectives

Protect broker accounts and credentials, capital, order integrity, risk policy, financial evidence, market-data provenance, strategy artifacts, AI permissions, operator identity and availability. Broker-account existence is independent of Airbase trading suspension.

## 2. Assets and controls

| Asset | Security property | Required controls |
|---|---|---|
| Broker credentials/tokens | Confidentiality and scoped use | Secret manager, adapter-only access, redaction and rotation |
| Account/environment binding | Integrity | Immutable references, explicit selection and dual control |
| Risk policy/reservations | Integrity and atomicity | Versioned policy, serializable reservation and audit |
| Order/dispatch state | Integrity and traceability | State machine, idempotency and reconciliation |
| Fills/positions/balances | Provenance and correctness | Broker evidence and immutable projections |
| Market data | Integrity and freshness | Source, timestamp, sequence and quality checks |
| Strategy/model artifacts | Integrity and isolation | Digests, signatures and sandbox |
| AI context/tools | Least privilege | External policy gateway and scoped grants |
| Audit/Black Box | Durability and tamper evidence | Append-only roles, hash checkpoints and independent backups |
| Operator identity | Authentication and accountability | MFA, RBAC/ABAC and step-up |
| CI artifacts | Integrity and provenance | Protected refs, pinned actions, SBOM and signatures |

## 3. Trust boundaries

1. Public clients to API/BFF.
2. Human operator to identity/policy plane.
3. Model provider to AI gateway/tool broker.
4. Strategy sandbox to intent gateway.
5. Worker processes to private network; broker route denied.
6. Broker adapter to Capital.com.
7. Transactional database to analytics/cache/object storage.
8. CI runners/dependency registries to source and release artifacts.
9. DEMO to LIVE trust domains.
10. Break-glass administrator to privileged control plane.

## 4. Threat scenarios

| Threat | Failure | Required mitigation/evidence |
|---|---|---|
| Credential theft | Secret in log, prompt or dump | Secret references, redaction tests, rotation runbook |
| Environment confusion | Demo action routed to live | Separate identity/endpoints, persistent labels and negative tests |
| Prompt injection | Malicious market text asks agent to trade | Treat retrieved content as data; external tool allowlist |
| Agent escalation | Agent reads secrets or grants itself tools | Immutable grants and external authorization tests |
| Strategy compromise | Worker attempts broker HTTP | Egress deny, no credentials, sandbox escape tests |
| Risk bypass | UI/service calls EMS directly | EMS verifies scoped authorization and reservation |
| Duplicate dispatch | Timeout retry creates second exposure | Unknown state, reconciliation and idempotency |
| Poisoned market data | Bad price drives sizing | Provenance, freshness, anomaly quarantine and fail-closed |
| Audit tampering | Privileged rewrite | Append-only roles, signed checkpoints and independent backup |
| Supply-chain compromise | Malicious package/action | Pinned versions/SHAs, provenance, SBOM and scans |
| API abuse | IDOR, replay, CSRF or rate abuse | Per-resource authorization, idempotency, nonce/expiry and rate limits |
| Denial of service | Stream flood exhausts queues | Bounded queues, backpressure and admission control |
| Insider misuse | Unauthorized LIVE/policy change | Dual control, step-up, audit and alert |
| Data exfiltration | Personal/account data in telemetry | Classification, minimization, redaction and access audit |
| Recovery corruption | Stale snapshot interpreted as flat | Completeness rules; unknown remains unknown |

## 5. Mandatory controls

Authorization is enforced at every service boundary, not only in the UI. Use unique service identities and resource/environment/action-aware grants. Secrets never enter source, images, prompts, logs or fixtures. Broker egress is restricted to adapter. EMS verifies an unexpired authorization bound to canonical request digest and reservation. AI output is untrusted and schema/policy validated independently. High-impact identity, policy, environment and release changes require attributable independent approval. Security failures never trigger unsafe fallback to LIVE.

## 6. Verification plan

- Static analysis, dependency and secret scans on each PR.
- API authorization matrix tests across resource, action and environment.
- Network tests proving strategy/AI egress cannot reach broker or secret stores.
- Prompt-injection and tool-misuse tests with hostile documents and market text.
- Replay/idempotency tests for expired and reused authorization.
- Concurrency/fault tests at risk and OMS boundaries.
- Audit tampering and backup-restore verification.
- Independent penetration and architecture review before LIVE.
- Tabletop exercises for credential compromise, malicious dependency and unauthorized activation.

## 7. Incident priority

**P0:** suspected live credential compromise, unauthorized order, risk bypass, account/environment mismatch or audit integrity failure. Suspend Airbase new exposure, preserve account existence and evidence, alert accountable operators, rotate/revoke compromised credentials through authorized procedures, reconcile broker state and assess reporting obligations.

**P1:** adapter compromise, sandbox escape, unauthorized policy mutation or persistent data corruption. Quarantine affected worker/component and block new exposure for affected scope.

**P2:** non-financial UI/API or telemetry defect without evidence of control compromise. Triage under service SLO policy.

Severity follows financial exposure and control integrity, not only service availability.
