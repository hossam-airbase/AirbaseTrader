# Capital.com Authentication and Session Specification

**Document ID:** AIRBASE-BRK-AUTH-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed; official authentication flow documented; account/session DEMO contract tests required  
**Owner:** Broker Integration / Security Engineering  
**Last reviewed:** 2026-12-24

## 1. Security boundary

Authentication is performed only by the Capital.com adapter workload. Strategy workers, AI agents, UI clients, analytics and operators never receive API keys, API-key passwords, CST or X-SECURITY-TOKEN values. Clients authenticate to Airbase using Airbase IAM; the adapter resolves broker credentials from a secret provider using an environment-scoped reference.

## 2. Documented authentication flow

The current public API documents:
- `GET /session/encryptionKey` with `X-CAP-API-KEY`, returning `encryptionKey` and `timeStamp`.
- `POST /session` with `X-CAP-API-KEY` and JSON body containing `identifier`, `password`, and optional `encryptedPassword`.
- The documented basic flow sends the API-key custom password with `encryptedPassword=false`.
- The encrypted flow encrypts the password using the returned key/timestamp and sets `encryptedPassword=true`.
- Successful session creation returns `CST` and `X-SECURITY-TOKEN` response headers. Subsequent authenticated requests include both headers.
- The current documentation describes a 10-minute idle session lifetime.

Every cryptographic encoding, key format, algorithm, timestamp unit, request schema, token expiry and response status MUST be confirmed against the exact official spec revision and test vectors. Do not invent an encryption algorithm or implement custom cryptography; use a vetted library and independently reviewed implementation.

## 3. Session state machine

```mermaid
stateDiagram-v2
  [*] --> UNCONFIGURED
  UNCONFIGURED --> AUTHENTICATING: valid scoped secret ref
  AUTHENTICATING --> ACTIVE: session established + account verified
  AUTHENTICATING --> AUTH_FAILED: invalid credentials / denied
  AUTHENTICATING --> UNKNOWN: timeout after request transmission
  ACTIVE --> REFRESH_DUE: idle expiry threshold
  REFRESH_DUE --> AUTHENTICATING: single-flight re-auth
  ACTIVE --> INVALID: broker rejects session
  ACTIVE --> DEGRADED: transport / health failure
  DEGRADED --> RECONCILING: transport restored
  RECONCILING --> ACTIVE: identity and state reconciled
  RECONCILING --> OPERATOR_REVIEW: mismatch unresolved
  AUTH_FAILED --> OPERATOR_REVIEW: bounded attempts exhausted
  UNKNOWN --> RECONCILING
```

Session coordinator invariants:
- One authentication/refresh attempt per environment/account session lease; concurrent callers await the same result.
- Tokens remain in protected memory or dedicated secret cache, encrypted at rest if persistence is unavoidable; never log token values.
- Bind session to environment, operator-selected account reference, broker account ID fingerprint and adapter instance.
- Revalidate account identity after authentication and after any session re-establishment.
- A session error suspends mutations immediately; read recovery is separately policy-controlled.
- Re-authentication does not imply account switching.
- No automatic use of `PUT /session` to switch account.
- Logout invalidates only the local API session. It is not account closure and must not be coupled to emergency account lifecycle.

## 4. Credential and secret rotation

API key and custom password are separate secret values. Store only references in configuration. Secret retrieval is workload-identity authorized and audited. Rotation procedure:
1. Create/approve replacement credential through the broker's own operator-controlled process.
2. Store new secret version in vault.
3. Deploy a new adapter credential revision in the same environment.
4. Authenticate and verify the intended account without enabling mutations.
5. Reconcile current orders/positions.
6. Promote new revision; retire old local secret reference under policy.
7. Record actor, timestamps, secret version identifiers and evidence without recording secret bytes.

Airbase must not programmatically pause, launch, generate or delete broker API keys.

## 5. Authentication error classification

| Condition | Classification | Required action |
|---|---|---|
| Invalid API key / password | AUTH_REJECTED | Stop retry loop; operator review |
| Expired/invalid session token | SESSION_EXPIRED | Suspend mutation; bounded re-auth then reconcile |
| 429 on session endpoint | AUTH_THROTTLED | Honor Retry-After if present; otherwise conservative backoff |
| Timeout before request write | NOT_SENT only if transport proves no bytes transmitted | Safe bounded retry |
| Timeout after request write | AUTH_OUTCOME_UNKNOWN | Do not create parallel sessions blindly; inspect/retry only after policy resolution |
| Wrong account identity | ACCOUNT_SCOPE_MISMATCH | Hard deny; quarantine adapter |
| Environment mismatch | ENVIRONMENT_MISMATCH | Hard deny; no fallback |

## 6. Read-only phase

Capital.com currently documents only API keys with trading privileges and no read-only key class. The initial discovery profile therefore uses a client-side Airbase read-only allowlist, not a broker read-only credential. `GET /accounts/preferences` may be used to observe `hedgingMode`; the `PUT /accounts/preferences` route can change hedging mode/leverage and is prohibited to Airbase. Account mode is recorded from the selected account's current broker response; never change it to fit Airbase assumptions. The initial discovery profile therefore uses:
- adapter build with mutation routes disabled;
- no mutation methods registered in the runtime command bus;
- egress allowlist limited to documented read endpoints where network controls can express path restrictions (otherwise use an adapter proxy enforcing method/path allowlist);
- policy denies all mutation commands;
- static scans for write methods and forbidden account-lifecycle paths;
- tests proving attempted mutation returns local denial and sends zero network requests.

A broker credential's privileges must never be confused with Airbase's effective permissions.

## 7. Required tests

- Basic and encrypted authentication fixture tests.
- Missing/invalid secret reference and wrong environment tests.
- Token redaction in logs/traces/exceptions.
- Concurrent refresh single-flight test.
- Session expiry, server-side revocation and reconnect tests.
- Account identity mismatch and account-switch attempt tests.
- Rate-limit compliance for auth endpoints.
- Process restart with session cache loss.
- Mutation disabled: assert zero HTTP requests for every mutation API.
- Secret rotation and rollback with existing positions preserved.
- No account lifecycle API exists in the adapter interface.

All wire details remain `VERIFY_AGAINST_BROKER_SPEC`.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Clarifies no broker read-only API key class and prohibits preference mutation while allowing hedgingMode observation. |
