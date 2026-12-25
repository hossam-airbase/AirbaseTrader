# Capital.com Broker Integration — Engineering Package

**Document ID:** AIRBASE-BRK-MASTER-001  
**Version:** 1.2.0-proposed  
**Status:** Proposed implementation baseline; no trading authorization  
**Owner:** Domain IV — Execution & Engagement, with Domain V Risk and Domain VI Security/Operations  
**Review date:** 2026-12-24

## 1. Purpose and scope

This package converts the existing broker-neutral abstraction and Capital.com adapter baseline into implementation contracts for authentication, endpoint mapping, wire schemas, instrument metadata, market streaming, order execution, position synchronization, error handling, throttling, recovery, testing and LIVE release control.

It is additive to:
- `BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md`
- `CAPITAL-COM.md`
- `CAPITAL-COM-CAPABILITY-MATRIX.md`
- `../backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md`
- `../quant/ORDER-MANAGEMENT-SPECIFICATION.md`
- `../quant/EXECUTION-MANAGEMENT-SPECIFICATION.md`
- `../quant/POSITION-MANAGEMENT-SPECIFICATION.md`
- `../quality/BROKER-TESTING-DEPLOYMENT-SPEC.md`
- `../operations/RELEASE-AND-REAL-CAPITAL-GATES.md`

No document in this package independently authorizes account administration, DEMO mutations or LIVE trading.

## 2. Critical assumptions and failure modes

1. Capital.com API details change. All endpoint paths, headers, payloads, response fields, quotas and semantics below are a dated documentation baseline, not immutable guarantees. Verify current official documentation and actual account/region/instrument behavior before implementation.
2. API keys currently have trading privileges; the public API documentation states there is no read-only API-key type. Airbase read-only discovery therefore requires a platform-enforced read-only command surface and negative tests. Do not infer that a broker key is read-only.
3. A successful `POST /positions` response containing a `dealReference` is not proof of an opened position. The documented confirmation flow is `GET /confirms/{dealReference}`; final state still requires reconciliation.
4. Session tokens can expire or be revoked. Any mutation timeout after request transmission is an unknown outcome until reconciled.
5. Broker metadata can change. Unknown precision, size, contract, margin or protection semantics prohibit new exposure.
6. The API is not a substitute for legal, regulatory, regional-eligibility or product-permission review.

All unverified implementation details MUST carry `VERIFY_AGAINST_BROKER_SPEC`.

## 3. Authority architecture

```mermaid
flowchart LR
  Operator --> IAM[Identity and scoped grants]
  Strategy[Strategy / AI / ITME] --> IG[Intent and proposal gateway]
  IG --> Risk[Deterministic Risk Authority]
  Risk --> Res[Atomic risk reservation]
  Res --> OMS[Order Management]
  OMS --> EMS[Execution Management]
  EMS --> Adapter[Capital.com adapter]
  Adapter --> REST[Capital.com REST]
  Adapter --> WS[Capital.com WebSocket]
  REST --> Evidence[Raw broker evidence]
  WS --> Evidence
  Evidence --> Recon[Reconciliation]
  Recon --> OMS
  Recon --> Pos[Position projection]
  Recon --> Ledger[Portfolio accounting]
```

Only the adapter owns broker credentials and broker network egress. Only EMS may invoke adapter mutation methods. Strategy, AI, ITME, charting and notification components cannot call broker endpoints.

## 4. Mandatory invariants

- DEMO and LIVE have separate deployments or equivalently isolated runtime/security contexts, credentials, token stores, endpoint allowlists, databases/namespaces, telemetry labels and authorization grants.
- Environment is immutable after adapter startup. No fallback, implicit account switch or cross-environment retry.
- Operator-selected account identity is verified using broker evidence before account-scoped operations.
- Risk Authority authorizes the exact account, environment, instrument, side, quantity, order type, price constraints, protection, policy version, reservation and command digest.
- OMS/EMS persist dispatch attempts before network I/O.
- Broker acknowledgement, deal reference, execution, fill, position and accounting posting are distinct facts.
- Unknown mutation outcome is reconciled before retry.
- Missing/stale/contradictory account, quote, instrument, order or position data blocks new exposure.
- Unsupported capability is an explicit rejection, never silently emulated.
- All broker evidence is timestamped, correlated, redacted and retained under approved policy.
- Emergency restrictions may revoke Airbase grants and block new Airbase-originated exposure. They must preserve position visibility, reconciliation and policy-authorized risk reduction.

**Absolute account-preservation invariant:** Airbase must never disable, delete, deactivate, close or alter the existence/configuration of Capital.com DEMO or LIVE accounts. The adapter must expose no such operation. Account preference changes, leverage changes, active-account switching, API-key lifecycle operations, top-ups, deposits and withdrawals are excluded from automated Airbase control.

## 5. Environment configuration

Use a typed immutable startup configuration, not arbitrary endpoint overrides:

| Setting | Required behavior |
|---|---|
| `CAP_ENV` | Exactly `demo` or `live`; missing/unknown value is startup failure |
| `CAP_ACCOUNT_REF` | Explicit operator-selected opaque reference; no active-account inference |
| `CAP_CREDENTIAL_REF` | Vault reference scoped to one environment |
| `CAP_ALLOW_TRADING` | Default false; necessary feature gate only, never sufficient authorization |
| `CAP_API_BASE_URL` | Derived from environment and allowlisted; override only in isolated contract tests |
| `CAP_LIVE_ACTIVATION_REF` | Required for LIVE mutation path; signed, scoped, expiring and revocable |
| `CAP_RELEASE_DIGEST` | Immutable release/configuration digest |

DEMO REST base: `https://demo-api-capital.backend-capital.com/api/v1`  
LIVE REST base: `https://api-capital.backend-capital.com/api/v1`  
Documented streaming endpoint: `wss://api-streaming-capital.backend-capital.com/connect`

The streaming endpoint, session binding and any future version changes remain `VERIFY_AGAINST_BROKER_SPEC`.

## 6. Implementation sequence

1. Pin official API spec revision and archive sanitized fixtures.
2. Implement authentication/session lifecycle and account identity verification.
3. Implement read-only discovery and instrument metadata.
4. Implement market snapshots/history and WebSocket streaming with recovery.
5. Implement canonical wire schemas and adapter conformance tests.
6. Implement DEMO mutation path behind OMS/EMS, risk authorization and atomic reservations.
7. Implement unknown-outcome resolution and continuous reconciliation.
8. Run fault injection, DEMO soak, security review and restore drills.
9. Assemble a separate LIVE release dossier; require independent review and explicit operator activation.

## 7. Status and acceptance

This package is **Specified**, not Implemented, Tested, Integrated, Operational or Production-approved. Completion requires source-linked implementation PRs, passing CI, broker contract evidence, actual selected-account DEMO tests, reconciled financial evidence, negative environment/permission tests and independent review.

## 8. Official sources

- Capital.com Public API documentation: https://open-api.capital.com/
- Capital.com authentication help: https://help.capital.com/hc/en-us/articles/39735999073554-How-can-I-get-CST-and-X-SECURITY-TOKEN-parameters
- Capital.com API limits: https://help.capital.com/hc/en-us/articles/6630830103058-Do-you-have-any-limitations-on-your-API
- Capital.com API availability: https://help.capital.com/hc/en-us/articles/6630762294418-Which-kind-of-APIs-do-you-have

Official documentation was checked on 2026-12-24. It confirms: no read-only API-key privilege class; 10-minute REST session idle expiry; GET /accounts/preferences exposes hedgingMode while PUT can change account preferences; POST /positions returns dealReference and GET /confirms/{dealReference} returns affectedDeals; GET/DELETE /positions/{dealId} address a confirmed deal; the documented quotas and WebSocket limits are summarized in CAPITAL-COM-CAPABILITY-MATRIX.md. `DELETE /positions/{dealId}` is a full-close route with asynchronous dealReference confirmation; `PUT /positions/{dealId}` changes protection settings only. No partial-close quantity field is documented, so partial close must not be assumed. These are documentation-verified facts only. The operator-selected DEMO/LIVE account values, per-instrument protection support and multi-deal behavior still require controlled DEMO verification. Partial close is not documented by the current endpoint schema and must remain unsupported unless the broker publishes an explicit route and DEMO evidence confirms it.

Re-check official sources at implementation and before each broker release. Preserve a dated snapshot and digest; the web page is authoritative over this specification if the two conflict, subject to explicit Airbase safety invariants.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Records official Capital.com documentation verification and distinguishes documented API facts from selected-account DEMO evidence. |
| 1.2.0-proposed | 2026-12-24 | Adds full-close confirmation semantics and explicitly excludes undocumented partial-close behavior. |
