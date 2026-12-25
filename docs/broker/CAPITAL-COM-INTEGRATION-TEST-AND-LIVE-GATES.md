# Capital.com Integration Testing and LIVE Activation Gates

**Document ID:** AIRBASE-BRK-QUAL-001 | **Version:** 1.0.0-proposed  
**Status:** Normative release gate; no LIVE activation granted

## 1. Test environment ladder

| Environment | Broker connectivity | Permitted scope |
|---|---|---|
| Unit | None | Domain logic, decimal math, state machines |
| Contract | Mock server and sanitized official fixtures | Wire schema and adapter mapping |
| Integration | Internal ephemeral services and fault proxy | DB/outbox/inbox, auth, throttling, reconnect, reconciliation |
| Simulator/paper | No broker mutation | Deterministic fills, costs, latency and failure modeling |
| Capital.com DEMO discovery | Explicitly selected DEMO account | Read-only account/instrument/market discovery |
| Capital.com DEMO execution | DEMO only after separate written approval | Bounded test mutations through Risk/OMS/EMS |
| LIVE | Separate production release | Only after all gates below and explicit operator authorization |

Paper simulation is not Capital.com DEMO. DEMO is not evidence of identical LIVE execution, slippage, margin or permissions.

## 2. Required automated suites

**Unit/property:** decimal normalization, price/quantity steps, currency conversion, instrument mapping, authorization digest, grant expiry, state transitions, error classification, rate limiter, idempotency and reservation release.

**Contract:** every documented endpoint; request/response fixtures; missing/null/unknown fields; pagination; status/error variants; timestamp and decimal precision; authentication headers; WebSocket subscribe/ack/event schema; redaction.

**Integration:** selected account discovery, account identity pinning, outbox/inbox crash consistency, duplicate/out-of-order events, reconnect/backfill, session expiry, REST/stream divergence, transaction history and reconciliation.

**Mutation safety:** deny when trading gate false; deny missing/expired/mismatched risk grant; deny stale quote/account/instrument; deny duplicate idempotency key with different payload; deny cross-account/environment; ambiguous submit reconciles before retry; cancel/fill race; partial fill; partial close; protection rejection.

**Security:** secret scans; token redaction; egress allowlist; strategy/AI cannot resolve credentials; API object authorization; cross-environment negative tests; SSRF and endpoint override protection; dependency/SBOM/advisory scans; sandbox isolation.

**Recovery:** restart with pending dispatch, expired session, broker outage, stream gap, rate-limit exhaustion, DB failover, backup restore and reconciliation before re-enabling exposure.

## 3. Evidence dossier

Every run retains:
- repository commit and build artifact digest;
- config digest with secret values excluded;
- official API spec URL/revision/retrieval date and content digest;
- environment/account scope (account ID masked/tokenized);
- instrument epic and mapping revision;
- test code commit, test-run ID, logs and sanitized request/response fixtures;
- reconciliation result and unresolved discrepancy list;
- security/SBOM scan outputs;
- reviewer identity and approval timestamp.

No live account data or secret material may be committed to Git.

## 4. DEMO execution gate

DEMO mutations require a separate approval after read-only discovery and include:
- operator-confirmed DEMO account identity;
- explicit scope/instruments/maximum notional/maximum order count/time window;
- active risk policy and atomic reservations;
- tested stop/protection and exit paths;
- kill switch that blocks new Airbase exposure without changing broker account lifecycle;
- monitoring and incident operator;
- rollback plan and evidence capture.

A successful DEMO run does not enable LIVE.

## 5. LIVE activation — independent control-plane workflow

LIVE activation is not a toggle, environment-variable change or AI decision. It is a signed, expiring release authorization bound to:
- exact code commit and immutable artifact digest;
- infrastructure and configuration digests;
- LIVE environment and explicitly operator-selected account reference;
- verified account identity and product/region eligibility;
- instrument capability evidence;
- approved risk policy version and exposure ceilings;
- completed E0–E23 dependencies applicable to execution;
- successful DEMO soak and fault-injection evidence;
- reconciliation and recovery drills;
- security, legal/regulatory and broker terms review;
- independent engineering and risk approvals;
- named human operator authorization and expiry.

Authorization is checked at each exposure-increasing dispatch. Revocation blocks new Airbase-originated exposure. It does not disable the Capital.com account or erase access to existing positions.

## 6. Explicit non-goals and prohibited actions

This package does not perform or authorize: account closure/deactivation/deletion; account preference or leverage changes; account switching; API-key generation/pause/launch/deletion; deposit/withdrawal/top-up; unreviewed order mutation; unattended LIVE activation.

## 7. Go/no-go criteria

No LIVE mutation unless all are true:
- all mandatory contracts verified against current official docs;
- exact target account and instrument permissions proven;
- no unresolved critical/high security finding;
- no unresolved reconciliation discrepancy;
- unknown outcome, partial fill, cancel race and reconnect tests pass;
- restore drill and operational runbooks pass;
- risk limits, reservation invariants and emergency suspension are independently tested;
- legal/regulatory eligibility confirmed;
- independent reviewers approve exact release dossier;
- human operator explicitly authorizes bounded activation.

Any unknown, stale or failed criterion is NO-GO. LIVE connectivity/read-only visibility may remain separately available without mutation permission, if approved and isolated.

## 8. Mandatory account-preservation proof

Static and dynamic tests must prove no broker account lifecycle endpoint/method is present or reachable from Airbase. Emergency drills must demonstrate: new exposure blocked; existing positions visible; broker reconciliation continues; permitted risk-reducing workflows remain available; DEMO and LIVE account existence/configuration remain unchanged.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Replaces assumed partial-close test with explicit rejection of undocumented partial-close requests and full-close fallback prevention. |
