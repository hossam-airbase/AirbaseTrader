# Broker Testing, Deployment and Operational Readiness Specification

**Document ID:** AIRBASE-QA-BROKER-002  
**Version:** 1.1.0-proposed
**Status:** Proposed; exact broker contracts and operational targets require verification  
**Last reviewed:** 2026-12-24  
**Last reviewed:** 2026-12-24  
**Owners:** Domain IV — Execution & Engagement; Domain V — Defense & Risk; Domain VI — Base Operations  
**Owner:** Broker Integration / Quality Engineering  
**Last reviewed:** 2026-12-24  
**Authority:** SRS, Validation Strategy, Deployment and Environments, Broker Abstraction and Capital.com Integration, OMS/EMS, Risk Authority and Release Governance.

## 1. Purpose

Define the executable verification, test environments, deployment process, operational evidence and release controls required to take the Capital.com adapter from a protected DEMO discovery integration with an Airbase-enforced read-only method/path allowlist to separately approved DEMO execution and, eventually, LIVE operation.

Capital.com does not document a separate read-only API-key privilege class; the discovery profile is client-side method/path restriction and MUST have negative tests proving no mutation route is invoked. The API credential itself may be trading-capable. Capital.com does not document a separate read-only API-key privilege class; discovery is client-side method/path restriction and MUST have negative tests proving no mutation route is invoked. The API credential itself may be trading-capable. Capital.com does not document a separate read-only API-key privilege class; discovery is client-side method/path restriction and MUST have negative tests proving no mutation route is invoked. The API credential itself may be trading-capable. This specification is additive to `BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md`. It does not override the master authority model or authorize trading with real funds.

## 2. Mandatory invariants

1. Capital.com DEMO and LIVE accounts remain intact and accessible. Airbase must never disable, delete, deactivate, close, or change account existence/configuration.
2. Airbase trading authorization is a separate control plane from broker-account lifecycle.
3. LIVE account connectivity and account visibility can be maintained without permitting new order mutations.
4. `CAP_ENV` is an immutable environment selector for one adapter deployment/session: exactly `demo` or `live`; never a comma-separated or fallback value.
5. `CAP_ALLOW_TRADING` is a necessary feature gate for adapter mutations, not a grant of trading authority.
6. No environment variable, UI control, AI agent, deployment pipeline or CI job can bypass Risk Authority, atomic reservation, release evidence or operator authorization.
7. OMS/EMS is the only broker mutation path; the adapter validates the exact authorization envelope immediately before dispatch.
8. Unknown outcomes are reconciled before retry. Broker acknowledgements are not fills.
9. Stale/unknown account, instrument, price, order or position state blocks new exposure.
10. No secret, token, password or unmasked account identifier is committed to the repository, UI bundle, logs or test fixtures.

## 3. Configuration contract and interpretation

The requested configuration examples are profiles, not two simultaneous settings in one process:

```dotenv
# DEMO adapter deployment profile
CAP_ENV=demo
CAP_ALLOW_TRADING=false
```

```dotenv
# LIVE adapter deployment profile — stored only in protected deployment configuration
CAP_ENV=live
CAP_ALLOW_TRADING=false
```

Setting `CAP_ALLOW_TRADING=true` may expose the adapter's mutation capability to the authorized EMS path only after independent gates have passed. It does not authorize a user, strategy, AI agent, service or operator by itself.

Effective mutation permission is the conjunction:

```text
effective_mutation_permission =
    CAP_ALLOW_TRADING
    AND environment_is_explicit
    AND account_identity_verified
    AND broker_capability_verified
    AND valid_operator_entitlement
    AND release_is_production_approved
    AND live_activation_is_current          # LIVE only
    AND risk_authorization_is_valid
    AND atomic_reservation_is_committed
    AND OMS_EMS_dispatch_policy_allows
    AND system_health_and_reconciliation_are_acceptable
```

If any term is false, missing, stale or indeterminate, mutation is denied. Risk-reducing operations follow separately defined policies and still require OMS/EMS and broker-state verification.

### 3.1 Configuration schema

| Key | Type | Default | Rules |
|---|---|---|---|
| `CAP_ENV` | enum | absent / startup failure | exactly `demo` or `live`; immutable after startup; no automatic fallback |
| `CAP_ALLOW_TRADING` | boolean | `false` | necessary but never sufficient mutation gate |
| `CAP_ACCOUNT_REF` | opaque secret/config reference | absent | operator-selected account; resolve to verified broker identity, never infer from active-account default |
| `CAP_CREDENTIAL_REF` | vault reference | absent | environment-scoped secret reference; secret bytes never stored in ordinary config |
| `CAP_API_BASE_URL` | not operator-overridable in production | derived from `CAP_ENV` | allowlisted official endpoint only; custom URL allowed only in isolated tests |
| `CAP_LIVE_ACTIVATION_REF` | absent | absent | signed, expiring authorization record; required for LIVE mutations |
| `CAP_RELEASE_DIGEST` | required in deployed environments | absent | immutable artifact/configuration digest bound to approvals |

Configuration parser must reject duplicate keys, unknown environment values, ambiguous booleans, contradictory profiles and attempts to change environment at runtime. Secret references are resolved at runtime through the secret provider. A DEMO process cannot resolve LIVE credentials; a LIVE process cannot resolve DEMO credentials.

**Never commit an active `CAP_ALLOW_TRADING=true` production configuration or secrets to Git.** Deployment configuration is stored in a protected secret/configuration manager with access audit and change approval.

## 4. API integration specification and contracts

### 4.1 Contract layers

Maintain three distinct contracts:
1. **Broker wire contract:** exact Capital.com REST/WebSocket paths, headers, payloads, status codes, quotas and field semantics, pinned to a dated official API specification revision.
2. **Canonical adapter contract:** broker-neutral internal requests, results, events and errors.
3. **OMS/EMS contract:** authorized commands, durable dispatch attempts, broker-reference resolution and reconciliation.

Do not expose raw Capital.com payloads to strategy, ITME or UI domains. Raw payloads are retained as redacted, immutable evidence and referenced by canonical events.

### 4.2 Canonical request examples

The following examples are illustrative JSON schemas, not Capital.com payloads. Decimal quantities and prices are strings.

**Account snapshot query**

```json
{
  "request_id": "uuid",
  "broker_id": "CAPITAL_COM",
  "environment": "DEMO",
  "account_ref": "opaque-account-ref",
  "as_of": "2026-12-24T12:00:00Z"
}
```

**Order submission command**

```json
{
  "command_id": "uuid",
  "correlation_id": "uuid",
  "account_ref": "opaque-account-ref",
  "environment": "DEMO",
  "instrument_ref": "canonical-instrument-id",
  "side": "BUY",
  "order_type": "MARKET",
  "quantity": "0.10",
  "protection": {
    "stop_loss": {"price": "123.45", "mode": "BROKER_NATIVE"},
    "take_profit": null
  },
  "risk_authorization": {
    "decision_id": "immutable-risk-decision-id",
    "reservation_id": "atomic-reservation-id",
    "policy_version": "risk-policy-digest",
    "command_digest": "sha256:...",
    "expires_at": "2026-12-24T12:00:05Z"
  },
  "client_order_id": "stable-idempotency-identity"
}
```

**Canonical response**

```json
{
  "request_id": "uuid",
  "command_id": "uuid",
  "status": "SUBMISSION_ACCEPTED",
  "broker_reference": "opaque-broker-reference",
  "broker_order_ids": [],
  "execution_state": "PENDING_CONFIRMATION",
  "broker_event_time": null,
  "evidence_ref": "immutable-evidence-id",
  "error": null
}
```

A response with `SUBMISSION_ACCEPTED` is not `FILLED`. Confirmation and reconciliation advance the state only when broker evidence supports it.

### 4.3 Canonical error response

```json
{
  "request_id": "uuid",
  "command_id": "uuid",
  "category": "SUBMISSION_UNKNOWN",
  "broker_code": null,
  "http_status": null,
  "retry_class": "RECONCILE_BEFORE_RETRY",
  "outcome_ambiguous": true,
  "safe_message": "Broker outcome is unknown; reconciliation is required.",
  "evidence_ref": "immutable-evidence-id"
}
```

Never return raw exception text or secret-bearing broker headers to the client.

### 4.4 Contract versioning

- OpenAPI for HTTP APIs; AsyncAPI or equivalent for streaming/event contracts.
- JSON Schema / generated typed models for payloads.
- SemVer for canonical contracts; additive optional fields preferred.
- Breaking changes require versioned endpoint/event schema, consumer migration and compatibility window.
- Consumer-driven contract tests run for every adapter and OMS/EMS change.
- Broker wire schema fixtures include source URL, spec revision/date, redaction state and fixture digest.
- Unknown broker fields are preserved in raw evidence but ignored by canonical logic until explicitly reviewed.
- Decimal precision, enum evolution, nullability, timestamps and pagination behavior receive explicit compatibility tests.

## 5. Instrument mapping and trading-rule verification

Every broker epic maps to a canonical instrument through a versioned mapping record:

| Field | Requirement |
|---|---|
| Canonical instrument ID | Stable Airbase identity |
| Broker ID / epic | Exact broker instrument key |
| Display symbol/name | UI metadata, not a unique key |
| Asset class and product type | CFD/stock/index/FX/commodity/crypto where applicable |
| Currency and quote convention | Explicit ISO currency and side semantics |
| Price precision / tick size | Verified from broker data |
| Quantity precision / minimum / maximum / increment | Verified per instrument/account |
| Contract size / multiplier | Verified; no assumptions from symbol |
| Margin factor / leverage | Observed broker value with timestamp and semantics |
| Stop/limit distance and freeze rules | Unit and reference price explicitly defined |
| Market sessions / holidays | Time zone, DST and calendar source |
| Trading capabilities | Order types, stop, limit, trailing and guaranteed stop |
| Provenance | Broker source, API version, verification timestamp, evidence digest |

Instrument mappings are not activated for trading until all risk-relevant fields are verified. A changed epic, contract size, precision, session or minimum size invalidates prior capability evidence and may suspend the instrument from new exposure.

## 6. Connection and execution state machines

### 6.1 REST session state

```mermaid
stateDiagram-v2
  [*] --> UNCONFIGURED
  UNCONFIGURED --> AUTHENTICATING: valid environment + secret reference
  AUTHENTICATING --> AUTHENTICATED: valid session tokens
  AUTHENTICATING --> AUTH_FAILED: rejected / timeout
  AUTHENTICATED --> REFRESH_DUE: expiry threshold reached
  REFRESH_DUE --> AUTHENTICATING: single-flight refresh
  AUTHENTICATED --> INVALID: revoked / unauthorized
  AUTH_FAILED --> OPERATOR_REVIEW: bounded attempts exhausted
  INVALID --> AUTHENTICATING: credentials revalidated
  AUTHENTICATED --> DEGRADED: account or broker dependency unhealthy
  DEGRADED --> RECOVERING: dependency restored
  RECOVERING --> RECONCILING: refresh identity and broker snapshots
  RECONCILING --> AUTHENTICATED: account identity + reconciliation pass
  RECONCILING --> OPERATOR_REVIEW: unresolved mismatch
```

### 6.2 WebSocket state

```mermaid
stateDiagram-v2
  [*] --> DISCONNECTED
  DISCONNECTED --> CONNECTING: connect requested
  CONNECTING --> AUTHENTICATING: socket established
  AUTHENTICATING --> SUBSCRIBING: session accepted
  SUBSCRIBING --> STREAMING: subscriptions confirmed
  STREAMING --> DEGRADED: heartbeat / freshness / queue threshold breach
  STREAMING --> DISCONNECTED: socket closed
  DEGRADED --> DISCONNECTED: unrecoverable stream
  DISCONNECTED --> BACKOFF: retry eligible
  BACKOFF --> CONNECTING: backoff elapsed
  STREAMING --> RECONCILING: reconnect or data gap detected
  RECONCILING --> STREAMING: backfill and freshness verified
  RECONCILING --> OPERATOR_REVIEW: unrecoverable gap
```

### 6.3 Canonical OMS/EMS order lifecycle

The Airbase order and execution-attempt state machines are defined exclusively in [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md). This broker testing specification MUST NOT define an alternative Airbase order state machine. The following table maps adapter-level outcomes to the canonical EMS attempt states:

| Adapter/broker outcome | Canonical EMS state | OMS projection | Required evidence |
|---|---|---|---|
| Request proved not transmitted | `ABORTED_PRE_SEND` | `FAILED_PRE_DISPATCH` or eligible for controlled reauthorization | Local transport proof; no bytes/request sent |
| Broker definitively rejects | `BROKER_REJECTED` | `REJECTED` for this order version | Broker rejection code and raw response evidence |
| Broker acknowledges but final status is asynchronous | `ACKNOWLEDGED_PENDING_CONFIRMATION` | `EXECUTION_PENDING` until reconciliation establishes working/filled/etc. | Broker acknowledgement and reference; not a fill |
| Timeout/lost response after request may have been transmitted | `SUBMISSION_UNKNOWN` | `EXECUTION_UNCERTAIN` | Attempt identity, request digest and transport evidence |
| Reconciliation finds broker working order | `WORKING` | `WORKING` | Matching broker order reference and current broker snapshot |
| Reconciliation confirms partial/full execution | `PARTIALLY_FILLED` / `FILLED` | `PARTIALLY_FILLED` / `FILLED` | Unique broker execution facts |
| Authoritative evidence proves no broker acceptance/execution | `RECONCILED_ABSENT` | `REQUIRES_REAUTHORIZATION` | Broker-specific consistency horizon and all required query surfaces |
| Evidence remains contradictory/indeterminate | `MANUAL_REVIEW` | `RECONCILIATION_REQUIRED` / `MANUAL_REVIEW` | Discrepancy record and operator review |

Broker-specific absence guarantees, asynchronous confirmation semantics, cancellation behavior and history retention remain `VERIFY_AGAINST_BROKER_SPEC` until official specification revision and controlled DEMO evidence are recorded. A broker ACK is not a confirmed working order unless the broker contract defines and evidence establishes that fact; it is never a fill.

## 7. Test environment strategy

| Environment | Broker access | Permitted test behavior |
|---|---|---|
| Unit | None | Deterministic fixtures, pure domain logic |
| Contract | Mock server / recorded redacted wire fixtures | Request/response compatibility |
| Integration | Ephemeral internal services + broker simulator | DB, outbox, events, retries, reconciliation |
| Paper trading | Internal simulated execution engine | Strategy, OMS, risk, position and UI flows with realistic costs |
| Capital.com DEMO | Explicitly selected DEMO account | Protected discovery first; mutations only after separate approval |
| LIVE | Explicit production environment | Only after all release gates and human activation |

Paper trading is not a Capital.com DEMO account and is not broker execution evidence. Capital.com DEMO is not proof of LIVE fills, slippage, margin or permissions.

### 7.1 Paper-trading simulator requirements

Simulator models:
- bid/ask spread, variable spread and spread widening;
- commission, financing/overnight funding, currency conversion and other applicable costs;
- latency distribution and order acknowledgement delay;
- market, limit, stop, pending and unsupported order types;
- partial fills, queue/price movement approximation, rejections and expiry;
- market hours, holidays, gaps, halts and session transitions;
- stop gaps and slippage beyond requested stop price;
- margin and account-currency conversions;
- instrument precision and min/max/step constraints;
- disconnects, delayed/duplicate/out-of-order broker messages;
- broker snapshot and transaction history for reconciliation.

Each simulation records immutable dataset digest, market-data source, seed, clock, fill-model version, cost-model version, instrument metadata version and strategy/risk versions. Simulator limitations are visible; it must not be represented as a broker guarantee.

## 8. Required automated test suites

### 8.1 Unit/property/state-machine tests
- decimal normalization, tick rounding and quantity step;
- instrument mapping versioning and invalidation;
- config parser rejects duplicate/conflicting profiles;
- DEMO/LIVE credential and endpoint separation;
- risk authorization expiry and digest mismatch;
- state machine legal/illegal transitions;
- retry classifier and backoff;
- idempotency key reuse with same/different payload;
- rate limiter and reserved reconciliation quota;
- WebSocket heartbeat and subscription restoration;
- stale data and missing-field fail-closed behavior.

### 8.2 Broker integration tests
- auth success/failure, session expiry and single-flight renewal;
- account list and explicit account identity verification;
- balances, margin and instrument discovery with unknown semantics preserved;
- REST market snapshot and historical pagination;
- WebSocket subscribe/unsubscribe, heartbeat, reconnect and gap repair;
- order submission and confirmation by broker reference;
- order amend/cancel races;
- partial fill, full fill and multiple affected deal IDs;
- stop/limit/take-profit capability and broker rejection;
- transaction history and position snapshots;
- rate-limit handling and API quota exhaustion.

### 8.3 Reconciliation tests
- local order missing at broker;
- broker order missing locally;
- partial fill delayed in transaction history;
- external/manual broker activity;
- duplicate deal reference;
- duplicate transaction and event;
- position quantity/average price discrepancy;
- stop/protection mismatch;
- session reconnect after missed stream events;
- reservation held while outcome ambiguous;
- reservation release only after authoritative terminal evidence.

### 8.4 Execution failure simulation matrix

| Failure | Expected behavior | Forbidden behavior |
|---|---|---|
| Timeout before request write | safe bounded retry if provably unsent | duplicate dispatch |
| Timeout after broker acceptance | `SUBMISSION_UNKNOWN`, reconcile | blind retry |
| HTTP 401 / expired session | pause mutation, refresh, verify account, reconcile | account switch |
| HTTP 403 | hard authorization failure and alert | retry storm |
| HTTP 429 | endpoint-aware throttle, preserve read quota | bypass quota |
| HTTP 5xx | classify ambiguity by request phase | assume rejection |
| WebSocket close / heartbeat loss | reconnect, backfill, reconcile | claim feed healthy immediately |
| Partial fill during cancel | preserve fill, reconcile remaining quantity | over-cancel/over-close |
| Broker stop rejection | protection remains unconfirmed, alert/risk policy | display stop as active |
| DB/outbox outage | do not dispatch unpersisted command | send unjournaled mutation |
| Risk service unavailable | deny new exposure | local fallback authorization |
| Clock skew / stale quote | block dependent exposure | price extrapolation as live |
| Instrument metadata changed | invalidate capability, revalidate | reuse old precision |

## 9. Controlled deployment and promotion

### 9.1 Pipeline
1. Protected branch and reviewed PR.
2. Reproducible build, static analysis, SAST, dependency/license/secret scans.
3. Unit, property, state-machine and contract tests.
4. SBOM, provenance and immutable artifact digest.
5. Internal integration and paper trading.
6. Isolated DEMO read-only discovery and capability verification.
7. Controlled DEMO mutation tests after separate approval.
8. DEMO soak, fault injection, reconciliation, restore and incident exercises.
9. Independent security, risk, operations, legal/compliance and architecture review.
10. LIVE release candidate and exact-account preflight.
11. Explicit operator activation, staged limits and active monitoring.

Promote the same immutable artifact digest; do not rebuild between validation and release. A change to source, configuration, secret scope, broker capability, instrument mapping or risk policy invalidates affected approvals.

### 9.2 LIVE eligibility dossier

Before LIVE activation, evidence must cover:
- current Capital.com terms, API permissions, supported products and account-specific capability;
- jurisdictional eligibility, applicable licensing/permits and regulatory obligations, verified by qualified compliance/legal reviewers;
- operator's account type, identity and permissions;
- exact LIVE account selected and independently verified;
- environment-specific credentials in protected secret vault;
- security review, penetration findings and supply-chain assurance;
- risk-policy limits, portfolio caps, daily loss/drawdown and instrument allowlist;
- OMS/EMS, unknown outcome, fill and reconciliation test evidence;
- backup, disaster recovery, incident and rollback evidence;
- on-call ownership, monitoring and alert delivery;
- independent engineering, risk, security and operations sign-offs;
- attributable human approval for the exact artifact, account, config and activation expiry.

No system can assert that permits or licensing requirements are satisfied based solely on a configuration flag. The platform records reviewed evidence and expiry; legal applicability remains a jurisdiction-specific determination.

### 9.3 One-action operator workflow

The UI may provide a single prominent **Request LIVE Activation** action. This starts a preflight and approval workflow; it does not directly set `CAP_ALLOW_TRADING=true` or dispatch an order.

The workflow:
1. verifies current user identity and step-up authentication;
2. displays exact LIVE account alias, masked account reference and environment;
3. checks release digest, legal/compliance evidence, broker capabilities and permission scope;
4. checks risk policy, reservations, limits, system health, data freshness and reconciliation;
5. presents unresolved blockers and evidence timestamps;
6. obtains required independent approvals;
7. requires explicit final operator confirmation of the exact activation scope;
8. creates a signed, expiring activation record;
9. enables only the authorized mutation scope through policy enforcement;
10. records every decision and notifies the operator.

The account remains accessible when activation is denied or expired. Deactivation revokes Airbase's trading permission only; it does not close or disable the broker account. Emergency suspension must preserve existing position visibility and follow the separate position disposition policy.

## 10. Deployment health and operational evidence

Readiness requires:
- process health, dependency health and broker session health separated;
- REST and stream health reported independently;
- account identity and environment displayed on every relevant view;
- market-data freshness and reconciliation age;
- rate-limit headroom and queue depth;
- unknown order outcome count and age;
- unresolved reconciliation discrepancies;
- active reservations and reserved risk;
- last successful backup/restore verification;
- release digest and config revision.

Alerts are actionable, deduplicated and assigned an owner. Critical unresolved financial state blocks new exposure and persists until resolved or explicitly accepted under a documented policy.

## 11. Reverse-engineering continuation

Continue component-level inspection of NautilusTrader, LEAN, Freqtrade and Hummingbot as references only. For broker testing/deployment, prioritize:
- NautilusTrader: ExecutionEngine, ExecutionClient adapters, risk engine, message bus, cache/reconciliation and integration tests;
- LEAN: IBrokerage, transaction handler, order tickets, brokerage message events and regression test harness;
- Freqtrade: exchange client, throttler, order lifecycle, dry-run behavior and exchange tests;
- Hummingbot: ConnectorBase, order tracker, throttler, REST/WS assistants and connector test harness.

For each inspected component, record pinned commit, source/test paths, exact license and transitive dependency implications, security advisories, reconnect/idempotency behavior, test coverage, benchmark/operational cost and adaptation decision. Do not import a framework as a dependency without ADR and legal/security review.

## 12. Acceptance checklist

- [ ] Config parser enforces one immutable environment and safe defaults.
- [ ] `CAP_ALLOW_TRADING` cannot bypass any independent gate.
- [ ] Canonical API/event schemas and broker wire fixtures are versioned.
- [ ] Instrument mapping and all risk-relevant metadata have provenance.
- [ ] REST, WebSocket and order state machines have deterministic tests.
- [ ] Paper trading models material CFD costs and execution failures.
- [ ] DEMO integration and reconciliation suites pass with sanitized evidence.
- [ ] Fault injection proves no blind retries, false fills or premature reservation release.
- [ ] Deployment pipeline produces signed/provenanced immutable artifacts.
- [ ] LIVE eligibility evidence is scoped, current and independently reviewed.
- [ ] One-action activation is a gated workflow, not an authorization bypass.
- [ ] Emergency suspension never changes broker-account lifecycle.
- [ ] Runbooks, dashboards, alerts, restore and incident drills are verified.
- [ ] Exact commit, config digest, test reports and approvals are linked in the release dossier.

## 13. Related specifications

- [Broker abstraction and Capital.com integration](../broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md)
- [Capital.com adapter baseline](../broker/CAPITAL-COM.md)
- [Validation strategy](VALIDATION-STRATEGY.md)
- [Deployment and environments](../architecture/DEPLOYMENT-AND-ENVIRONMENTS.md)
- [Release and real-capital gates](../operations/RELEASE-AND-REAL-CAPITAL-GATES.md)
- [Risk and ITME](../trading/RISK-ITME.md)
- [Execution](../trading/EXECUTION.md)


## Paper-trading evidence manifest

A paper-trading run is accepted only when its evidence bundle records:
- exact source commit, signed build/artifact digest, dependency lock and configuration digest;
- strategy artifact, strategy parameters, risk policy and event/API/schema contract versions;
- market-data source, immutable dataset manifest/digest, instrument mapping/capability revision and data-quality report;
- deterministic seed, virtual/real clock mode, scheduler policy, spread/slippage/fee/financing model and execution simulator version;
- broker environment explicitly identified as DEMO or simulator; opaque account reference and instrument scope;
- every TradeIntent, RiskDecision/Reservation, OMS Order, EMS ExecutionAttempt, broker response, unique fill fact and reconciliation result;
- start/end timestamps, CI/test run IDs, metrics, incidents, failure injections, operator actions and reviewer sign-off.

A run without these artifacts is exploratory, not acceptance evidence. Paper trading cannot authorize LIVE. The current repository has no executable simulator, broker adapter or paper-trading harness; this section defines a future gate and does not claim any paper-trading run has occurred.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Clarifies client-side read-only discovery profile and no broker read-only API-key assumption. |
