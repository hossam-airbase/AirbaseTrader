# Broker Adapter Contracts and Internal Messaging
**Document ID:** AIRBASE-BE-BROKER-001 | **Version:** 1.1.0-proposed | **Status:** Canonical broker-neutral port; Capital.com mapping VERIFY_AGAINST_BROKER_SPEC.  
**Owner:** Broker Integration / EMS Engineering  
**Last reviewed:** 2026-12-24

## 1. Adapter boundary

This BrokerPort is an **adapter-private** interface. It is callable by EMS for mutation operations and by approved reconciliation/read consumers for read operations only. It is not a public REST API, worker API or AI tool. See [INTERFACE-BOUNDARY-REGISTRY.md](../governance/INTERFACE-BOUNDARY-REGISTRY.md) for the complete caller/provider classification.
Strategies, AI, UI and Risk Authority never import vendor SDKs or access broker credentials. OMS/EMS invoke narrow BrokerPort; adapter owns vendor protocol, auth/session, rate limiting, normalization, raw evidence and reconnect. Separate adapter process is preferred for credential/network isolation; early DEMO read-only in-process adapter requires equivalent controls.

## 2. Canonical port
~~~text
BrokerPort
  discover_accounts(scope) -> AccountDiscoveryResult
  get_account_snapshot(account_ref) -> BrokerAccountSnapshot
  list_instruments(scope) -> InstrumentCatalogPage
  get_instrument_capabilities(instrument_ref) -> CapabilitySnapshot
  subscribe_market_data(instruments, subscriptions) -> StreamHandle
  get_market_history(instrument, range, resolution) -> HistoryPage
  list_orders(account_ref, cursor) -> BrokerOrderPage
  list_executions(account_ref, cursor, range) -> BrokerExecutionPage
  list_positions(account_ref) -> BrokerPositionSnapshot
  submit_order(AuthorizedBrokerOrder) -> SubmitOutcome
  cancel_order(AuthorizedCancel) -> CancelOutcome
  amend_order(AuthorizedAmend) -> AmendOutcome
  close_position(AuthorizedClose) -> CloseOutcome
  health() -> AdapterHealth
~~~
Only capability-enabled methods callable. Discovery/read permissions separate from mutation permissions. No method disables/deletes/deactivates/closes a broker account.

## 3. Authorization envelope
Every mutation receives integrity-protected authorization: authorization ID, decision ID, reservation ID, canonical request digest, broker/account/environment binding, instrument, side, quantity/order constraints, allowed operation, policy version, expiry, audience, approver/grant context, correlation ID and nonce. Adapter validates signature, expiry, audience, environment/account, operation scope and replay.

## 4. Outcome and state semantics
Submit outcomes are adapter command results, not domain event names: ACCEPTED (broker acknowledgement only), REJECTED (definitive broker rejection), UNKNOWN (ambiguous; no blind retry), NOT_SENT (adapter proves no network send). OMS Order and EMS ExecutionAttempt use the separate state machines in [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md). Canonical transport events are registered in [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md): `execution.attempt.state.changed` for attempt transitions and source-attributed broker facts such as `broker.order.acknowledged`, `broker.order.rejected`, `broker.execution.confirmed` and `broker.order.cancelled`. Raw broker state is retained. Executions are separate immutable facts with broker reference, order, quantity, price, currency, costs, broker time and raw evidence hash. Deduplicate by stable execution ID where available.

## 5. Ambiguous submit algorithm
1. Persist order intent, request digest, authorization and dispatch outbox.
2. Adapter claims attempt ID and persists SUBMIT_STARTED.
3. Submit once.
4. Persist definitive response and raw payload.
5. On timeout/connection loss/malformed response after possible send, persist SUBMISSION_UNKNOWN.
6. Query broker order/transaction/execution/position sources.
7. Match using verified client reference, broker reference and request attributes; classify accepted, rejected, not found after authoritative consistency window or unresolved.
8. Retry only if proven NOT_SENT or documented broker idempotency allows same identity; otherwise reconciliation/operator decision.
Capital.com client-reference behavior, lookup coverage, consistency delay and idempotency: VERIFY_AGAINST_BROKER_SPEC.

## 6. Reconnect and quotas
Track session expiry, auth refresh, REST quotas, streaming heartbeat, subscription state, sequence gaps, jittered backoff, circuit breaker and snapshot recovery. Rate limit per credential/account/endpoint class as verified. Retries must not amplify outage. Preserve safe quota headers and raw response evidence.

## 7. Internal messaging
Synchronous commands use typed interface or gRPC; events use durable transport with outbox/inbox. Event key is aggregate ID for ordered transitions; market data may partition by instrument/source. At-least-once delivery; inbox receipt and projection update commit atomically. Poison events enter bounded DLQ with alert and authorized replay.
Command envelope: command ID/type/schema, actor/workload identity, issued_at/deadline, environment/account scope, expected aggregate version, idempotency key, correlation/causation IDs, payload digest and authorization reference.
Event envelope and `schema_version` semantics are canonical in [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md). Internal messages MUST use registered event types and the complete event envelope; command envelopes remain separate and MUST NOT be emitted as completed facts.

## 8. Capability matrix
For each broker/instrument/account record market data/history, order types, time-in-force, min/max quantity, increment, precision, stop/limit/guaranteed-stop rules, attached protection, amend/cancel semantics, hedging/netting, margin, financing, fees, trading hours, market status, quotas, idempotency, stream coverage and reconciliation endpoints. Each field is SUPPORTED/UNSUPPORTED/UNKNOWN with evidence URL/spec version/time/test. UNKNOWN blocks dependent action.

## 8.1 Position-specific BrokerPort semantics

`close_position(AuthorizedClose)` is an adapter-private EMS operation, not a public API or direct strategy/AI capability. The authorization envelope MUST bind broker/account/environment, instrument, Airbase position ID, broker position reference where available, verified account mode, side, exact quantity, risk decision/policy version, reservation, idempotency key, capability revision and expiry. The adapter MUST reject an unresolved `UNKNOWN` account mode or ambiguous hedging position identity. For Capital.com, the documented DELETE route is full-position close and exposes no partial-size field; a partial close request MUST be rejected rather than silently mapped to full close. The `dealReference` returned by DELETE/PUT MUST be confirmed and reconciled before the position projection changes.

For HEDGING accounts, close/modify requests MUST target the verified broker position reference when the broker requires it. Instrument-only close is forbidden as a fallback when it could affect another same-instrument position. For NETTING accounts, zero-crossing semantics and close/open accounting legs must be explicit. Broker-specific reduce-only, close-by-ID and attached protection support remain `VERIFY_AGAINST_BROKER_SPEC` until official specification and controlled DEMO evidence exist.

A close request, API acknowledgement or timeout does not close the Airbase position projection. Only broker-confirmed execution/position evidence followed by reconciliation may transition the canonical position to CLOSED. Unknown submission outcomes require query/reconciliation before retry. No BrokerPort method may disable, delete, deactivate or close the broker account itself.

## 9. Security and verification
Adapter has least-privilege identity, secret references, egress allowlist, no general browsing, encrypted evidence and token redaction. DEMO/LIVE use separate deployments and secret namespaces. Test official schema fixtures, DEMO read-only discovery, auth expiry, 401/403/429, before/after-send timeout, duplicate/out-of-order stream, partial-fill/cancel race, reconnect/gap/backfill, quota exhaustion, malformed payload, unknown capability, account/environment mismatch and absence of account lifecycle methods. All unverified broker details remain VERIFY_AGAINST_BROKER_SPEC.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds position-scoped close authorization, netting/hedging restrictions and broker-confirmed close semantics. |
