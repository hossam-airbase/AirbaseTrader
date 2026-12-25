# Capital.com Order Execution and Position Synchronization Specification

**Document ID:** AIRBASE-BRK-EXEC-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed execution/position sync contract; official route semantics documented, DEMO behavior tests pending  
**Owner:** EMS / Broker Integration  
**Last reviewed:** 2026-12-24

## 1. Authority

OMS owns Airbase order aggregate and idempotency. EMS owns dispatch attempts and broker mutation access. Capital.com owns broker-side order/deal/position facts. Reconciliation owns convergence between broker facts and internal projections. Portfolio Accounting owns financial postings. The adapter translates; it does not make risk decisions.

## 2. Pre-dispatch authorization

Immediately before network dispatch, EMS validates:
- exact account/environment/instrument binding;
- current broker capability and instrument mapping revision;
- risk decision and unconsumed atomic reservation;
- command digest over all material order fields;
- grant audience, operation, expiry, nonce and revocation state;
- operator/mode policy and release/environment state;
- current quote/account freshness and reconciliation status;
- idempotency record and prior dispatch attempt.

Any changed quantity, side, price, order type, stop, target, account, instrument or expiry invalidates the authorization and requires a new risk decision.

## 3. Dispatch protocol

1. Persist canonical command, authorization reference and immutable dispatch attempt in a DB transaction.
2. Commit outbox event with dispatch attempt; dispatcher claims with lease.
3. Revalidate grant and current environment immediately before sending.
4. Send once using broker-specific request schema.
5. Persist response and raw evidence.
6. If broker returns asynchronous reference, mark `ACKNOWLEDGED_PENDING_CONFIRMATION`; query confirmation endpoint.
7. Reconcile orders, positions and transaction history before declaring execution state final.
8. Publish canonical events through outbox; consumers are idempotent.

Do not hold a DB transaction open across broker network I/O. A timeout after request transmission is `SUBMISSION_UNKNOWN`, not rejected and not safe to retry.

## 4. EMS execution-attempt state machine

The broker adapter's dispatch lifecycle is the EMS **ExecutionAttempt** state machine, not a second definition of the OMS Order aggregate. Canonical state definitions and transitions are maintained in [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md).

EMS attempt progression: `CREATED → DISPATCH_READY → SENDING`. A synchronous definitive broker rejection becomes `BROKER_REJECTED`; an ambiguous transport result becomes `SUBMISSION_UNKNOWN`; an asynchronous broker acknowledgement becomes `ACKNOWLEDGED_PENDING_CONFIRMATION`. Both uncertain and asynchronous paths proceed to `RECONCILING`. Authoritative evidence resolves to `WORKING`, `PARTIALLY_FILLED`, `FILLED`, `CANCELLED`, `BROKER_REJECTED`, `RECONCILED_ABSENT`, or `MANUAL_REVIEW`.

The OMS order is updated only from normalized broker facts and reconciled attempt outcomes. An attempt is immutable; no resend under the same attempt identity. The full allowed-transition table, terminality and tests are in the canonical state-machine document.

## 5. Unknown outcome resolution

On ambiguous submit:
- freeze retries for that idempotency identity;
- query deal confirmation if a reference exists;
- query open/working orders and positions;
- query transaction/activity history over a bounded overlapping time window;
- correlate by broker IDs, epic, side, quantity, price/time and any broker-supported client reference;
- persist all raw evidence and classify MATCHED, REJECTED, NOT_FOUND_CONFIRMED or UNRESOLVED;
- only retry if authoritative evidence proves the original request was not accepted and broker-specific semantics support safe retry;
- otherwise escalate to operator review and keep risk reservation conservative.

No exactly-once claim is made across the broker boundary.

## 6. Position synchronization

Position identity MUST preserve broker `dealId`/position references, canonical account/environment/instrument and parent `dealReference` lineage. Official API documentation exposes `GET /positions/{dealId}`, `PUT /positions/{dealId}` (protection amendment), `DELETE /positions/{dealId}` (full close) and `GET /confirms/{dealReference}` with `affectedDeals`; the adapter MUST persist all affected deal IDs and MUST NOT assume one opening submit maps to one position. The DELETE route documents no partial-size parameter; Capital.com partial close is therefore NOT_SUPPORTED_BY_DOCUMENTED_API until the broker provides an explicit supported route and controlled DEMO evidence. Reconciliation compares:
- open positions and quantities;
- working orders and remaining quantity;
- executions/affected deals;
- average/open price and direction;
- stop-loss/take-profit values and whether broker-confirmed;
- realized/unrealized P&L, currency and costs where documented;
- account balance/equity/margin snapshots with explicit field semantics.

Position projection is rebuildable. Broker evidence wins over stale local projection, but contradictions are retained as discrepancies, not silently overwritten. External/manual broker activity is imported as externally-originated activity with unknown strategy attribution.

A close request is not flatness. Partial close is represented as a separate execution/quantity change. Position transitions to canonical `CLOSED` only after broker-confirmed zero remaining quantity and current reconciliation, as defined in [AIR-TRD-POSITION-STATE-001](../trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md). An ambiguous or multiple-match broker identity remains `UNKNOWN`/`RECONCILIATION_REQUIRED`; do not guess by epic/side/quantity/price-time alone.

## 7. Protection truth

Track separately:
- desired protection;
- authorized protection command;
- submitted amendment;
- broker acknowledgement;
- broker-confirmed stop/limit values;
- last verification timestamp;
- unsupported/rejected/unknown state.

Never display internal stop logic as a broker-held stop. Do not assume stop/limit behavior for real-stock instruments or all CFDs. Verify guaranteed stop, trailing stop, distance/freeze rules, amendment semantics and fill behavior per instrument/account.

## 8. Reservation lifecycle

Reservation is committed atomically with risk decision. Release/reduce reservation only from authoritative state transitions and recalculated residual exposure. Partial fills retain proportional or policy-defined reservation. Unknown submit retains conservative reservation until reconciled. Cancellation request alone does not release reserved risk; broker-confirmed cancellation and reconciliation are required.

## 9. Required tests

Partial fills; multiple affected deals; duplicate confirmation; delayed confirmation; timeout before/after request write; fill-vs-cancel race; reject unsupported partial-close request without issuing full close; external broker order; stop amendment rejection; gap through stop; account switch attempt; duplicate transaction history; inconsistent position snapshot; and unknown outcome persisting across process restart.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Aligns position terminal state to canonical CLOSED; adds dealReference/affectedDeals fan-out and broker dealId close mapping. |
