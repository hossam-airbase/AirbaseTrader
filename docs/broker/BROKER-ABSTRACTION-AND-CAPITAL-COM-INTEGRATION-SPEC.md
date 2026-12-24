# Broker Abstraction and Capital.com Integration Engineering Specification

**Document ID:** AIRBASE-BROKER-002  
**Version:** 1.0.0-proposed  
**Status:** Proposed implementation specification; broker contract verification and architecture-owner acceptance required  
**Authority:** Master Engineering Mandate, seven-domain architecture, API Contracts, Event Contracts, Execution Specification and Capital.com Capability Verification Matrix  
**Owner:** Domain IV — Execution & Engagement, with Domain VI — Infrastructure & Security  
**Initial adapter:** Capital.com  
**Implementation posture:** Read-only DEMO discovery first; order mutations remain separately gated

> **Evidence rule:** Every Capital.com endpoint, payload field, quota, order semantic, precision rule and streaming behavior is marked `VERIFY_AGAINST_BROKER_SPEC` until pinned to the current official specification and proven by contract tests against the operator-selected DEMO account and target instrument. This document records a documentation review on 2026-12-24; it is not a substitute for runtime verification.

## 1. Purpose and outcomes

Define an extensible broker integration boundary and the concrete engineering requirements for the first Capital.com adapter. The adapter must provide secure connectivity, account and instrument discovery, market data, historical data, order lifecycle operations, position/protection management, execution evidence, reconciliation, health monitoring and controlled recovery.

The implementation must:

1. isolate broker-specific behavior behind a stable internal port;
2. normalize broker data into canonical Airbase contracts without losing raw evidence;
3. preserve exact broker semantics, precision and capability limitations;
4. ensure only authorized OMS/EMS commands can cause broker mutations;
5. recover safely from session expiry, disconnects, rate limits and ambiguous outcomes;
6. support future brokers without changes to strategy, ITME or Risk Authority;
7. keep DEMO and LIVE credentials, sessions, endpoints, state and permissions isolated;
8. never disable, delete, deactivate, close or otherwise alter the existence/configuration of either Capital.com broker account.

This specification does not authorize LIVE trading, account setting changes, leverage changes, account switching, API-key lifecycle actions, deposits/top-ups, withdrawals or any other account-administration operation.

## 2. Non-negotiable invariants

| ID | Invariant | Enforcement |
|---|---|---|
| BRK-INV-001 | Strategies, AI agents and ITME never possess broker credentials or call broker endpoints. | IAM, network policy, dependency boundaries and negative tests |
| BRK-INV-002 | OMS/EMS is the only path for broker mutations. | Adapter command gateway; no public write methods to other domains |
| BRK-INV-003 | Risk Authority authorizes the exact normalized command, account, environment, instrument, quantity, protection, policy version and expiry. | Signed/immutable authorization reference checked immediately before dispatch |
| BRK-INV-004 | DEMO and LIVE are separate security and runtime contexts; no implicit fallback or cross-environment retry. | Separate secret references, session stores, endpoint allowlists, labels and deployment policy |
| BRK-INV-005 | An acknowledgement or `dealReference` is not a fill or proof of final position state. | Confirmation workflow and broker reconciliation |
| BRK-INV-006 | Unknown mutation outcome is reconciled before any retry. | OMS state machine and durable dispatch attempt |
| BRK-INV-007 | Broker-confirmed positions, fills, transactions and balances are facts; internal projections are rebuildable. | Evidence ledger and reconciliation |
| BRK-INV-008 | Unsupported or unverified capabilities fail closed; no silent emulation. | Capability registry and explicit result codes |
| BRK-INV-009 | Adapter cannot disable, delete, deactivate, close or modify the existence/configuration of Capital.com DEMO or LIVE accounts. | No such port methods; command allowlist; static and integration tests |
| BRK-INV-010 | Local trading suspension is distinct from broker-account lifecycle. | Airbase authorization controls only |
| BRK-INV-011 | No credentials, session tokens, full account identifiers or sensitive payloads appear in logs, traces, events or client-visible errors. | Redaction and security tests |
| BRK-INV-012 | Broker facts and capability evidence carry environment, account scope, timestamp and source. | Typed evidence envelopes |

**Account preservation:** Emergency controls may revoke Airbase's permission to submit new orders, pause strategy missions, cancel eligible working entry orders, or request policy-authorized position management. They must not invoke a broker-account disable/delete/deactivate/close operation or change account preferences. A local API session may be invalidated only as a transport-security action and must never be represented as account closure.

## 3. System context and authority flow

```mermaid
flowchart LR
  Strategy[Strategy / AI / ITME] -->|TradeIntent or proposal| Gateway[Intent / Management Gateway]
  Gateway --> Risk[Deterministic Risk Authority]
  Risk -->|Authorize + reserve| OMS[OMS]
  OMS --> EMS[EMS Dispatch Gateway]
  EMS --> Port[Broker Port]
  Port --> Adapter[Capital.com Adapter]
  Adapter -->|REST / WebSocket| Broker[Capital.com]
  Broker -->|acks / fills / snapshots / stream| Adapter
  Adapter --> Normalize[Normalization + Raw Evidence]
  Normalize --> OMS
  Normalize --> Recon[Reconciliation]
  Recon --> Position[Position / Account Projections]
  Position --> ITME
  Adapter --> Telemetry[Health / Metrics / Audit]
```

The adapter is an infrastructure integration component. It translates canonical commands and queries into broker protocol messages and translates broker responses into canonical results/events. It does not calculate strategy signals, size positions, grant risk permission, decide exits or allocate capital.

### 3.1 Deployment boundary

Initial implementation should be a modular adapter package/service behind a typed internal interface. Do not introduce a separately deployed microservice solely for abstraction if the current runtime is a modular monolith; preserve process isolation and secret/network boundaries first. Extract a service only when independent scaling, blast-radius reduction, ownership or operational evidence justifies it.

The adapter runtime has:
- outbound network access only to allowlisted broker REST and streaming hosts for its configured environment;
- access to only the credential references for its own environment/account scope;
- durable dispatch-attempt and broker-reference storage through OMS/EMS-owned persistence;
- bounded connection pools and request concurrency;
- independent health/readiness state;
- redacted structured telemetry and immutable raw-response evidence references.

## 4. Canonical broker abstraction

### 4.1 Core types

Use broker-neutral domain types. Decimal financial values and quantities must not use binary floating point in authoritative calculations.

| Type | Required fields |
|---|---|
| `BrokerId` | stable broker code, e.g. `CAPITAL_COM` |
| `BrokerEnvironment` | `DEMO` or `LIVE` |
| `BrokerAccountRef` | opaque internal ID, broker account ID encrypted/tokenized at rest, environment, account type, currency |
| `BrokerInstrumentRef` | canonical instrument ID, broker symbol/epic, asset class, mapping revision |
| `BrokerCapability` | operation, supported/unsupported/unknown, constraints, evidence ref, verified_at, expiry |
| `BrokerMoney` | decimal amount and ISO currency |
| `BrokerQuantity` | decimal value and unit/contract semantics |
| `BrokerPrice` | decimal value, price side/type and instrument precision context |
| `BrokerOrderRef` | broker order/deal identifiers, original dispatch attempt |
| `BrokerPositionRef` | broker deal ID and canonical position ID |
| `BrokerTimestamp` | broker event time, UTC-normalized instant, receive time, source timezone/precision |
| `BrokerEvidenceRef` | immutable raw response/event pointer, digest, redaction profile |
| `BrokerError` | stable category, broker code, HTTP/WebSocket status, retry class, ambiguity flag |
| `BrokerHealth` | connectivity, auth, stream, rate-limit, reconciliation freshness and degraded reasons |

JSON contracts serialize decimal values as strings. Preserve the broker's original numeric representation in raw evidence; do not round before normalization. Apply currency, scale, precision and unit conversion only through explicit instrument/account metadata.

### 4.2 Port interface

The following is a logical port, not a final language-specific signature:

```text
BrokerAdapter
  identity()
  capabilities(scope)
  authenticate(environment, credential_ref)
  get_session_state()
  list_accounts()
  get_active_account()
  get_account_snapshot(account_ref)
  list_instruments(query, account_ref)
  get_instrument(instrument_ref, account_ref)
  get_market_snapshot(instrument_ref)
  subscribe_market_data(instruments, subscription_options)
  unsubscribe_market_data(subscription_ref)
  get_historical_bars(instrument_ref, interval, range)
  submit_order(authorized_order, dispatch_context)
  get_order_confirmation(broker_reference)
  get_order(broker_order_ref)
  list_working_orders(account_ref)
  cancel_order(authorized_cancel, broker_order_ref)
  amend_order(authorized_amendment, broker_order_ref)
  get_positions(account_ref)
  close_position(authorized_close, position_ref, quantity)
  amend_position_protection(authorized_protection, position_ref, protection)
  get_transactions(account_ref, range, cursor)
  reconcile(account_ref, scope, horizon)
  health()
```

Every method returns a typed result with normalized value, capability status, broker timestamp where applicable, correlation ID, request ID, raw evidence reference and structured error. Methods that can mutate broker state require an authorization envelope and are callable only from EMS. Read methods do not imply that their output is fresh enough for risk authorization; freshness is checked by Risk Authority.

The interface intentionally excludes:
- disable/delete/deactivate/close broker account;
- change account leverage, trading mode or preferences;
- switch active broker account;
- API-key generation, pause, launch, rotation or deletion;
- deposit, withdrawal or demo balance top-up;
- direct capital transfer between broker accounts.

### 4.3 Multi-broker extension

A new broker must implement the same port and publish its own capability registry. Strategy, Risk Authority, OMS and ITME consume canonical types only. Broker-specific extensions must be namespaced adapter metadata and cannot alter canonical state semantics.

Adding a broker requires:
1. adapter implementation and protocol mapping;
2. authentication/secret model and environment isolation;
3. instrument/account mapping;
4. capability and precision evidence;
5. order/position lifecycle mapping;
6. rate-limit and recovery policy;
7. contract, fault-injection and reconciliation tests;
8. security, license, SBOM and operational review;
9. adapter conformance suite passing against a sandbox/demo environment.

No strategy engine or risk-engine redesign is acceptable as a prerequisite for a new broker.

## 5. Capital.com adapter protocol mapping

### 5.1 Environment endpoints

| Environment | REST base URL | Streaming endpoint | Status |
|---|---|---|---|
| DEMO | `https://demo-api-capital.backend-capital.com/api/v1` | `wss://api-streaming-capital.backend-capital.com/connect` | VERIFY_AGAINST_BROKER_SPEC + DEMO contract test |
| LIVE | `https://api-capital.backend-capital.com/api/v1` | `wss://api-streaming-capital.backend-capital.com/connect` | VERIFY_AGAINST_BROKER_SPEC; not enabled by this specification |

The streaming host and session-token binding must be verified against current broker docs. Environment selection is immutable for a running adapter session. No automatic DEMO-to-LIVE or LIVE-to-DEMO fallback is permitted.

### 5.2 Authentication and session lifecycle

Official documentation describes API-key authentication using `X-CAP-API-KEY`, account login identifier and API-key password via `POST /session`. It also documents an encrypted-password flow using `GET /session/encryptionKey` followed by password encryption using the returned key and timestamp. The successful session returns `CST` and `X-SECURITY-TOKEN` response headers. Current documented idle validity is 10 minutes after last use. **VERIFY_AGAINST_BROKER_SPEC** at implementation time.

Requirements:
- Store API key, API-key password and session tokens only in a managed secret vault or protected in-memory secret provider; never in source, configuration committed to Git, browser storage, database plaintext or logs.
- Use the vendor-documented encrypted-password flow where supported by the selected SDK/runtime; use vetted cryptographic primitives and test vectors. Do not invent or hand-roll cryptographic protocols.
- Keep credential references separate by environment. A DEMO credential must not be accepted by a LIVE adapter instance and vice versa.
- Treat `CST` and `X-SECURITY-TOKEN` as secrets. Bind them to one environment and selected account scope.
- Track session creation time, last successful authenticated activity, expected expiry and observed invalidation.
- Refresh before expiry with a single-flight session coordinator. Prevent parallel login storms.
- On invalid/expired token, pause mutations, re-authenticate within bounded retry policy, revalidate active account identity and reconcile before resuming dispatch.
- A session failure never triggers account switching.
- Do not use `PUT /session` to switch accounts automatically. The selected account must be explicitly verified by the operator and pinned to the adapter instance.
- Local logout/session invalidation is a credential/session action only; it must not be coupled to broker-account lifecycle.

**Important security limitation:** Capital.com documentation currently states that generated API keys have trading privileges and no read-only API key type is available. Therefore the Airbase E5 read-only phase must enforce read-only behavior inside Airbase: no mutation methods enabled, no write command route, outbound policy/allowlist controls where feasible, and negative contract tests. It must not assume the broker key itself is read-only. **VERIFY_AGAINST_BROKER_SPEC**.

### 5.3 Account discovery and account state

Documented account discovery includes `GET /accounts`; session state includes `GET /session`; account preferences are exposed by `GET /accounts/preferences`. Account switching is documented via `PUT /session` and is excluded from automated Airbase operations.

Normalize and retain, where actually returned:
- broker account identifier (store encrypted/tokenized; display masked);
- account type and environment;
- account status as observed, not modified;
- currency;
- balance, deposit, profit/loss and available balance;
- equity, margin, available margin and margin utilization only where the broker response explicitly provides verified semantics;
- trading mode/hedging mode and leverage preferences as read-only observations;
- snapshot timestamp and evidence reference.

Do not equate `balance.available` with free margin without an explicit verified definition. Do not infer equity or margin from similarly named fields. Missing values remain unknown; never substitute zero. Account status is informational and must not be changed by Airbase.

### 5.4 Instrument discovery and capability catalog

Use the documented market search/navigation APIs (including `GET /markets`, `GET /marketnavigation` and navigation-node lookup) as discovery inputs. Map broker `epic` to a canonical Airbase instrument.

Persist per account/environment/instrument:
- epic, display name, symbol and asset class;
- market status and session/calendar metadata;
- bid/offer and quote timestamp where present;
- streaming availability and delay indicator;
- decimal precision/scaling factor;
- lot size, contract size, minimum and maximum deal size, quantity step where supplied;
- minimum/maximum stop or profit distance and units where supplied;
- guaranteed-stop, trailing-stop, stop-loss and take-profit support;
- market/working-order type support and restrictions;
- expiry, currency, margin factor and other valuation metadata where supplied;
- source spec revision, evidence reference, verification timestamp and expiry.

No precision, min-size, contract multiplier, market hours, margin or stop-distance value may be guessed from a symbol or cached example. A missing critical bound makes the instrument non-tradable by Airbase until verified. Capability records are versioned and invalidated on material metadata changes.

### 5.5 Market data and history

REST market snapshots and historical prices are the recovery and backfill source; WebSocket is the low-latency update path where the instrument supports it.

Current official docs describe:
- historical prices at `GET /prices/{epic}`, with resolutions including MINUTE, MINUTE_5, MINUTE_15, MINUTE_30, HOUR, HOUR_4, DAY and WEEK, and a maximum of 1,000 returned bars per request;
- WebSocket `marketData.subscribe` for quote updates;
- WebSocket `OHLCMarketData.subscribe` for OHLC updates;
- a maximum of 40 epics for each subscription type per connection;
- WebSocket ping heartbeat and connection closure after 5 minutes without messages in either direction;
- close code `4500` for an overloaded/slow client, requiring reconnect and resubscription;
- account/session invalidation may revoke streaming connections (current changelog documents close code `1008`, reason `session revoked`).

All above are **VERIFY_AGAINST_BROKER_SPEC** at implementation time.

Data pipeline requirements:
1. Normalize bid/offer and OHLC values without silently changing side semantics.
2. Preserve source timestamps and receive timestamps separately.
3. Detect out-of-order events, duplicate events, stale quotes, sequence gaps where sequence identifiers exist, and subscription loss.
4. Maintain a per-instrument freshness watermark.
5. Backfill after reconnect with REST snapshots/history; mark unresolved intervals as gaps.
6. Never synthesize a quote or candle to conceal missing data.
7. Use bounded queues and backpressure. If the client cannot keep up, reduce/coalesce only where semantically safe; preserve trade-critical state changes and record dropped/coalesced market updates.
8. Apply explicit subscription sharding for more than 40 instruments per subscription type/connection; do not assume unlimited subscriptions.
9. Do not treat a delayed quote as real-time. Surface delay metadata to Risk and UI.
10. Market data loss blocks new exposure in affected scope. Existing positions remain visible and subject to deterministic risk policy and broker-side protection.

### 5.6 Orders, amendments, cancellation and protection

Canonical order commands must be broker-neutral. Capital.com mapping is contained in the adapter.

Documented trading endpoints include:
- `POST /positions` to create a position;
- `GET /confirms/{dealReference}` to resolve the result of a submission;
- `GET /positions` and `GET /positions/{dealId}` for position state;
- `PUT /positions/{dealId}` for position amendment;
- `DELETE /positions/{dealId}` for position closure;
- `GET /workingorders` and corresponding create/amend/delete endpoints for working orders;
- `GET /history/transactions` for transaction history.

Exact request fields, endpoint semantics, supported order types and amend behavior remain **VERIFY_AGAINST_BROKER_SPEC** per API version and instrument.

Rules:
- Persist the immutable OMS command and dispatch attempt before sending a network mutation.
- Bind each dispatch to a unique idempotency identity, risk authorization, reservation and normalized payload digest. Do not assume Capital.com provides a broker-native idempotency key unless verified.
- Treat a successful HTTP response and `dealReference` as submission evidence only. Poll the documented confirmation endpoint and reconcile affected deal IDs, working orders, fills and positions.
- A single submission may result in multiple affected deals; normalize each deal and reconcile the aggregate.
- Distinguish market position, pending working order, position protection and close command. Do not collapse them into one generic broker order.
- Cancel is a request, not a guaranteed final state. Handle fill/cancel races using broker-confirmed open quantity.
- Amendments are versioned commands. Do not overwrite the original request or assume the broker preserved every field.
- Partial close quantity must be validated against actual open quantity, broker quantity step and pending exits. Prevent over-close.
- Position close confirmation is not complete until broker position and transaction evidence reconcile.
- Stop-loss and take-profit support is instrument-specific. The broker docs state that stop loss/take profit values cannot be set for real stocks; this restriction must be capability-gated and verified for the actual product.
- Guaranteed stop and trailing stop may be mutually exclusive under documented request rules; verify all incompatibility constraints before mapping.
- A stop request accepted by the broker is not proof that protection is active. Track protection state as requested, pending, confirmed, rejected, internal-only or unknown.
- If an instrument does not support the requested protection, return `UNSUPPORTED_CAPABILITY`; never simulate broker-side protection while displaying it as broker-confirmed.

### 5.7 Execution reports and transaction history

Normalize:
- broker order/deal reference and affected deal identifiers;
- status and status transition;
- requested, accepted, filled, remaining and cancelled quantities;
- direction, instrument, execution price and average fill price;
- broker event timestamp and Airbase receive timestamp;
- commission, financing/swap, spread or other costs only when supplied with known semantics;
- source transaction ID and pagination/cursor;
- raw evidence reference.

Do not infer fills from position deltas alone when transaction or confirmation evidence is available. Do not fabricate missing fees, fills or timestamps. Reconcile execution reports against open positions and transaction history.

## 6. Rate limiting, retries and resilience

### 6.1 Rate-limit policy

Official Capital.com documentation currently describes:
- general maximum of 10 requests/second per user for each endpoint;
- `POST /session`: 1 request/second and 20 requests per 5 minutes per API key, plus a client-IP limit;
- `GET /session/encryptionKey`: 1 request/second and 20 requests per 5 minutes per API key;
- `POST /positions` and `POST /workingorders`: 1,000 requests/hour per user for each endpoint, separately counted for DEMO and LIVE;
- a pending-order `PUT /workingorders/{dealId}` counts against the working-order creation quota;
- selected bulk epic lists capped at 50 items;
- WebSocket market and OHLC subscriptions capped at 40 epics per type/connection.

All quotas are **VERIFY_AGAINST_BROKER_SPEC**. Maintain versioned endpoint-specific token buckets and a quota ledger keyed by the broker's actual quota principal. The principal may be user-scoped, API-key-scoped, client-IP-scoped, or environment-scoped depending on the endpoint; it is not necessarily the selected trading account. The broker response remains authoritative.

Requirements:
- centralize throttling by broker + documented quota principal + environment (where quota is environment-separated) + endpoint; account identity remains an audit/authorization dimension, not a substitute for the broker quota key;
- reserve quota for safety-critical reads, confirmation and reconciliation;
- prevent retry storms and session-login storms;
- honor `429` and broker error codes; apply bounded exponential backoff with full jitter for eligible reads;
- do not automatically retry mutations unless prior outcome is proven absent or broker-native idempotency semantics are verified;
- expose quota headroom, throttling events, queue age and denied request count;
- treat quota exhaustion as degraded broker capability, not as a reason to bypass controls.

### 6.2 Error taxonomy

Map broker-specific responses to stable categories:

| Category | Examples | Default action |
|---|---|---|
| `AUTH_INVALID` | invalid/expired session token, revoked key | pause dispatch; single-flight re-auth; reconcile |
| `AUTH_FORBIDDEN` | permission/account scope rejected | hard stop affected scope; operator review |
| `RATE_LIMITED` | HTTP 429 / broker quota error | throttle; bounded read retry only |
| `VALIDATION_REJECTED` | invalid field, precision, quantity or distance | no retry until command corrected and reauthorized |
| `INSTRUMENT_UNAVAILABLE` | unknown epic, closed market, unsupported product | mark capability/session state; no blind retry |
| `MARGIN_REJECTED` | insufficient margin or broker risk rejection | record broker truth; re-evaluate risk |
| `BROKER_REJECTED` | explicit broker rejection | terminal attempt; preserve reason |
| `NETWORK_TRANSIENT` | connection reset, DNS, timeout before write | retry safe reads; mutation ambiguity analysis |
| `SUBMISSION_UNKNOWN` | timeout/connection loss after mutation may have reached broker | reconcile before retry |
| `STREAM_DISCONNECTED` | WebSocket closed or heartbeat failure | reconnect and resubscribe; REST gap repair |
| `DATA_STALE` | stale quote, delayed feed, incomplete backfill | block new exposure in affected scope |
| `RECONCILIATION_MISMATCH` | broker/internal state diverges | freeze new exposure; preserve evidence; resolve |

Unknown broker errors map to `BROKER_UNKNOWN`, fail closed for mutations and trigger evidence capture. Never classify an unknown error as transient solely to make a retry succeed.

### 6.3 Reconnection and recovery

REST:
- use bounded connection timeouts, retries for safe reads and circuit-breaker states;
- refresh sessions under a single-flight coordinator;
- never run unbounded loops or parallel login attempts;
- after re-authentication, verify the active account identity and environment before any dispatch;
- perform open-order, position and transaction reconciliation before restoring execution readiness.

WebSocket:
- ping at an interval shorter than the broker's documented idle timeout;
- detect heartbeat loss and connection closure;
- reconnect with exponential backoff and jitter;
- create a new connection with valid session tokens;
- restore desired subscriptions from Airbase's subscription registry;
- perform REST snapshot/history backfill and gap checks;
- only mark feed healthy after freshness and continuity checks pass.

A connected socket alone is not a healthy market-data feed. A healthy REST API alone is not proof that stream subscriptions are restored.

### 6.4 Circuit-breaker states

`HEALTHY → DEGRADED → RECOVERING → HEALTHY`; severe or persistent faults enter `OPEN` / `OPERATOR_REVIEW`.

The breaker is scoped by broker, environment and affected account/instrument where possible. Opening a circuit blocks new exposure and uncertain mutations; it does not disable the broker account. Existing broker-side stops remain broker-managed. Airbase must continue to display last-known positions with explicit staleness/uncertainty.

## 7. Reconciliation and source of truth

Reconciliation is a first-class workflow, not a periodic convenience.

Trigger reconciliation:
- after every mutation with a deal reference;
- after timeout or ambiguous response;
- after session renewal or reconnect;
- after stream gap or missed execution event;
- after cancel/amend/close race;
- on a configured periodic schedule;
- after external/manual account activity is detected.

Reconciliation reads account snapshot, open positions, working orders, confirmation status and transaction history over a defined time horizon. It then:
1. captures immutable broker evidence and timestamps;
2. maps broker account, epic, order/deal and transaction identifiers;
3. compares orders, fills, positions, protection and balances;
4. classifies discrepancies (missing, duplicate, delayed, external, stale, mapping error, quantity/price mismatch);
5. updates projections only from authoritative evidence or approved correction records;
6. holds affected reservations and freezes new exposure while material state is unknown;
7. resolves or escalates discrepancies with a traceable operator decision;
8. emits a reconciliation completion event with scope, evidence refs and residual exceptions.

Do not release a risk reservation solely because a local order timed out, a position disappeared from a stream, or an internal timer expired. Reservation release requires evidence that the corresponding broker order/position risk is absent or terminal.

## 8. Events and observability

Suggested events (all use the common event envelope and contain no secrets or full account identifiers):

- `broker.session.established`, `broker.session.expired`, `broker.session.revoked`
- `broker.account.snapshot.received`
- `broker.instrument.capability.updated`
- `broker.market.quote.received`, `broker.market.data.stale`, `broker.market.stream.disconnected`, `broker.market.stream.restored`
- `broker.order.dispatch.started`, `broker.order.acknowledged`, `broker.order.rejected`, `broker.order.submission_unknown`
- `broker.execution.confirmed`, `broker.position.snapshot.received`
- `broker.protection.confirmed`, `broker.protection.rejected`
- `broker.rate_limit.applied`, `broker.health.degraded`, `broker.health.restored`
- `broker.reconciliation.started`, `broker.reconciliation.completed`, `broker.reconciliation.discrepancy`

Required metrics:
- REST request count/latency/status by endpoint and environment;
- rate-limit responses and quota utilization;
- auth refresh count/failure and session age;
- WebSocket connection age, heartbeat age, reconnect count, close codes and subscription count;
- quote freshness, delay, gap duration, dropped/coalesced messages and queue depth;
- order dispatch-to-ack latency, confirmation latency, unknown submissions, rejection rate and partial-fill rate;
- reconciliation age, discrepancy count and unresolved exposure;
- broker adapter readiness and degraded reason.

Every trace/log/event carries correlation ID, causation ID, environment label, opaque account reference, adapter version and evidence reference. Secrets, token headers, passwords and unmasked account identifiers are prohibited.

## 9. Security and threat controls

Threats include credential theft, token leakage, environment confusion, SSRF, endpoint spoofing, replay, duplicate dispatch, malicious/stale broker payloads, log injection, dependency compromise, excessive API use and compromised adapter identity.

Controls:
- secret vault, least privilege and environment-specific credential references;
- TLS certificate validation; no insecure fallback;
- strict outbound host allowlist; no arbitrary user-provided base URL;
- schema validation and size limits for all REST/stream payloads;
- no deserialization of untrusted payloads into executable types;
- redact secrets before logging, exception formatting or evidence indexing;
- scoped service identity and authorization checks at mutation gateway;
- signed/pinned build artifacts and dependency lockfiles;
- SBOM, vulnerability scanning and license review;
- immutable audit trail for credential reference changes, permission changes and operator actions;
- rate limits and circuit breakers to contain runaway consumers;
- security tests proving strategy/AI identities cannot reach broker network or read secret material.

Because broker API keys may have trading privileges even in the read-only discovery phase, Airbase's read-only restriction must be enforced independently and verified by negative tests. Do not rely on UI hiding alone.

## 10. Testing strategy and acceptance criteria

### 10.1 Unit and contract tests

- canonical decimal parsing and serialization;
- account/environment mapping and masking;
- instrument epic mapping and capability versioning;
- precision, min/max/step and stop-distance validation;
- session expiry, invalid token, revoked key and concurrent refresh;
- endpoint-specific rate limiter behavior;
- broker error normalization and unknown-error handling;
- WebSocket heartbeat, disconnect, 4500/1008 handling, subscription restore and backfill;
- duplicate, delayed and out-of-order messages;
- confirmation workflow for one-to-many affected deals;
- partial fills, cancel/replace races, partial/full close and protection amendments;
- idempotency and unknown submission recovery;
- reconciliation completeness and external activity;
- secret redaction and environment isolation.

### 10.2 Fault injection

Inject DNS failure, TLS failure, slow REST response, timeout before request write, timeout after broker acceptance, HTTP 401/403/429/5xx, invalid JSON, stale quote, dropped stream, overloaded consumer, duplicate fill event, delayed confirmation, partial fill, market close, margin rejection, stop rejection, database outage and event-bus outage.

Expected outcomes must prove no duplicate mutation, no false fill/closure, no premature reservation release, no environment crossover and no broker-account lifecycle action.

### 10.3 DEMO phase gates

| Gate | Scope | Exit evidence |
|---|---|---|
| B0 | Static adapter and contract design | Port conformance and schema review |
| B1 | Read-only DEMO session/account/instrument discovery | Operator-selected account, environment isolation, secret handling, no mutation path |
| B2 | DEMO market data/history | REST/stream parity, timestamp/freshness, gap recovery, quota compliance |
| B3 | DEMO order lifecycle in a separately approved phase | Authorized submit, confirmation, partial fills, cancel/amend race, broker truth reconciliation |
| B4 | DEMO position/protection management | Broker-confirmed protection and close semantics, unsupported product behavior |
| B5 | Soak/recovery/security | agreed soak, fault-injection, restore/reconcile, no critical/high unresolved findings |
| B6 | LIVE readiness assessment | independent release dossier and human approval; not granted by this document |

### 10.4 Definition of done

- [ ] Adapter implements the canonical broker port; no Capital.com types leak into strategy, ITME or Risk Authority.
- [ ] Every requested capability is mapped to a documented endpoint or explicitly marked unsupported/not verified.
- [ ] DEMO/LIVE isolation is tested, and no automatic environment/account fallback exists.
- [ ] Read-only phase has no callable mutation route despite broker API key privilege characteristics.
- [ ] Authentication/session renewal and secret redaction pass tests.
- [ ] Account, balance, margin and instrument fields have documented semantics and evidence.
- [ ] Precision, min/max size, quantity increment, stop distance and market sessions are capability-gated.
- [ ] Market data and historical data freshness/gap recovery pass.
- [ ] Order submission, amendment, cancellation, protection, closure and execution reporting pass controlled DEMO tests.
- [ ] Unknown outcomes reconcile before retry; no duplicate dispatch in fault injection.
- [ ] Transactions and broker snapshots reconcile with OMS and position projections.
- [ ] Rate-limit and reconnect behavior pass current quota tests.
- [ ] Metrics, alerts, runbooks, audit and SBOM/license/security review are attached to the exact commit.
- [ ] Capital.com DEMO and LIVE account existence/configuration remains untouched.
- [ ] No LIVE capability is enabled without independent release approval.

## 11. Reverse-engineering and reference-engine review

NautilusTrader, LEAN, Freqtrade and Hummingbot remain **reference architectures, not runtime dependencies**. Evaluate component fit rather than importing whole frameworks.

| Reference | Components to inspect | Potential design value | Evaluation risks and required evidence |
|---|---|---|---|
| NautilusTrader | DataClient/ExecutionClient adapters, message bus, ExecutionEngine, OrderFactory, RiskEngine, cache and reconciliation | Strong event-driven adapter patterns, normalized market/execution events, order lifecycle and deterministic replay | Verify Rust/Python boundary, adapter extension API, LGPL-3.0 obligations, dependency/SBOM, async backpressure, replay and venue conformance tests |
| LEAN | IDataQueueHandler, IDataProvider, IBrokerage, BrokerageMessageEvent, transaction handler, order tickets and security/market-hours models | Clear brokerage/data provider seams, order-ticket amendment model, market-hours and security metadata abstractions | Apache-2.0 is permissive but inspect transitive dependencies; evaluate runtime/configuration footprint, CFD/OTC semantics and broker confirmation differences |
| Freqtrade | Exchange abstraction, REST/websocket clients, throttling, order lifecycle and exchange precision/limits | Practical exchange client normalization, rate-limit handling, dry-run contract and precision validation | GPL-3.0 obligations; spot/crypto semantics do not map directly to leveraged CFD; inspect async/reconnect/retry correctness and test coverage |
| Hummingbot | ConnectorBase, RESTAssistant, WSAssistant, throttler, trading rules, order tracker and user-stream data source | Connector modularity, throttler patterns, trading-rule cache and stream/order tracking | Inspect exact repository/component license; crypto venue assumptions, order identity and persistence/recovery may differ; validate fault tests and maintenance burden |

Required review record for each component:
- exact repository URL, commit SHA/tag and inspected source/test paths;
- license for the exact component, companion package and transitive dependency tree;
- security advisories, dependency/SBOM and secret-handling model;
- protocol behavior, timeout/retry/idempotency and rate-limit implementation;
- test evidence for disconnects, duplicate/out-of-order events, partial fills and reconciliation;
- benchmark/operational complexity and upgrade burden;
- decision: adopt pattern, adapt pattern, reject, or defer—with ADR and rationale.

No reference component is copied, linked or added as a dependency until legal, security, architecture and test review is complete.

## 12. Implementation work packages and dependency order

| Work package | Deliverables | Depends on | Exit gate |
|---|---|---|---|
| BRK-01 Canonical port and domain types | typed interfaces, normalized account/instrument/order/execution types, adapter conformance tests | E1 domain model | no broker-specific leakage |
| BRK-02 Credential/session boundary | vault integration, session state machine, environment-specific clients, secret redaction | E3 IAM/secrets | auth/expiry/isolation tests |
| BRK-03 Read-only discovery | account snapshot, instrument search, capability registry, read-only command boundary | BRK-01/02 | B1 |
| BRK-04 Market data | REST snapshots/history, WebSocket quote/OHLC, freshness/gap repair, subscription manager | BRK-03 | B2 |
| BRK-05 OMS/EMS mutation gateway | authorization binding, durable dispatch, order mapping, confirmation resolution | E4 Risk, E6 OMS/EMS, BRK-03 | controlled B3 |
| BRK-06 Positions/protection | position snapshots, close/reduce, protection mapping and confirmation | BRK-05 | B4 |
| BRK-07 Reconciliation and resilience | transaction history, reconciliation engine, throttling, recovery, circuit breakers | BRK-04/05/06 | B5 |
| BRK-08 Security/operations assurance | threat tests, SBOM/license, alerts, runbooks, soak and evidence dossier | all prior | B5/B6 assessment |

Implementation order is dependency-driven. Do not begin broker mutation work before read-only DEMO discovery, identity/secrets, Risk Authority and OMS durable dispatch are accepted.

## 13. Official source register

Primary source reviewed on 2026-12-24:
- Capital.com Public API documentation: https://open-api.capital.com/
- Capital.com API Postman collection: https://github.com/capital-com-sv/capital-api-postman
- Capital.com API setup guidance: https://help.capital.com/hc/en-us/articles/6630772720402-How-to-start-using-Capital-com-API

Useful documentation areas in the public API specification include authentication/session, accounts, market navigation, markets, historical prices, positions, working orders, confirmations, transaction history and WebSocket API.

**Verification discipline:** Re-open the official documentation before implementation and before each broker-facing release. Record the API document revision/date and exact verified field/endpoint. Examples and sample payloads in public docs are not production guarantees.

## 14. Related Airbase specifications

- [Capital.com adapter baseline](CAPITAL-COM.md)
- [Capital.com capability verification matrix](CAPITAL-COM-CAPABILITY-MATRIX.md)
- [Canonical API contracts](../interfaces/API-CONTRACTS.md)
- [Event contracts](../interfaces/EVENT-CONTRACTS.md)
- [Order management and execution](../trading/EXECUTION.md)
- [Risk authority and ITME](../trading/RISK-ITME.md)
- [Autonomous operations architecture](../architecture/AUTONOMOUS-OPERATIONS-SPEC.md)
- [Engineering epics and acceptance](../roadmap/ENGINEERING-EPICS-AND-ACCEPTANCE.md)
- [Reference engine evaluation](../research/REFERENCE-ENGINE-EVALUATION.md)
