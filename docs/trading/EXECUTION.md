# Order Management and Execution Specification

**Document ID:** AIRBASE-TRD-EXEC-001  
**Version:** 1.0.0-proposed  
**Status:** Historical execution overview; canonical OMS/EMS specifications and state machines govern  
**Owner:** OMS / EMS Engineering  
**Last reviewed:** 2026-12-24  **Last reviewed:** 2026-12-24

## Responsibility split
- OMS: canonical order intent, lifecycle, idempotency and reservation linkage.
- EMS: dispatch, broker request mapping, response normalization and execution tracking.
- Broker adapter: authentication, endpoint semantics, precision, transport and raw response capture.
- Position service: projection from confirmed fills and reconciliation.
- Risk authority: approval of exposure and policy-controlled amendments.

## Canonical order command
Fields: intent ID, account reference, environment, instrument, side, order type, decimal quantity, optional limit/stop price, time-in-force, protection, strategy version, mission ID, risk authorization ID, idempotency key, created/expiry timestamps. Validate broker precision and constraints before dispatch. The authorization must be scoped to the exact normalized order parameters, account, environment, instrument, quantity, policy version and expiry.

## State machines

The canonical order/attempt lifecycle authority is [ORDER-LIFECYCLE-STATE-MACHINES.md](ORDER-LIFECYCLE-STATE-MACHINES.md). Position identity, netting/hedging, protection and broker-confirmed position transitions are owned by [AIR-TRD-POSITION-STATE-001](AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md). It defines two separate state machines: the OMS logical order aggregate and the EMS immutable execution attempt. The OMS state is the public order lifecycle; EMS states describe a single broker dispatch/confirmation attempt and are exposed only in privileged operational diagnostics.

### OMS order lifecycle (normative summary)

- Validate order terms and scope, then obtain a deterministic Risk Authority decision and atomic reservation for the exact normalized request.
- Persist the authorized order and transition to `READY_TO_DISPATCH`; EMS creates a new attempt and transitions the OMS order to `EXECUTION_PENDING` when dispatch begins.
- An ambiguous transport result moves the order to `EXECUTION_UNCERTAIN`; the EMS attempt enters `SUBMISSION_UNKNOWN` and then `RECONCILING`.
- Reconciliation may establish `WORKING`, `PARTIALLY_FILLED`, `FILLED`, definitive rejection, or proven absence. Proven absence moves the OMS order to `REQUIRES_REAUTHORIZATION`; any retry uses a new attempt identity and fresh risk authorization/reservation.
- Cancellation is represented by `CANCEL_REQUESTED` until broker-confirmed cancellation and fill-race reconciliation establish `CANCELLED`, `PARTIALLY_FILLED` or `FILLED`.
- Unresolved/contradictory evidence remains `RECONCILIATION_REQUIRED` or `MANUAL_REVIEW`; no timer-only terminal transition is permitted.

### EMS execution-attempt lifecycle (normative summary)

`CREATED → DISPATCH_READY → SENDING`; then `ACKNOWLEDGED_PENDING_CONFIRMATION`, `BROKER_REJECTED` or `SUBMISSION_UNKNOWN`. Both ambiguous and asynchronous acknowledgement paths enter `RECONCILING`. Reconciliation resolves to broker-confirmed working/partial/full fill/cancel/rejection, `RECONCILED_ABSENT` (only with authoritative absence evidence), or `MANUAL_REVIEW`. An attempt is immutable and never resent under the same attempt identity.

No database transaction is held across broker I/O. Broker facts are normalized and persisted with source evidence; internal outbox/inbox processing is idempotent. See the canonical state-machine document for the full transition table and mandatory tests.

## Idempotency
Unique idempotency key per account/action/attempt. Database uniqueness rejects duplicate dispatch attempts. Reservation binds to normalized order parameters and policy version. Amendments create versioned commands; they do not mutate original submitted payload. Cancel/close races resolve against broker-confirmed fills and open quantity.

## Execution quality
Record decision, dispatch, broker response, broker execution and receive timestamps; requested/average fill prices; spread, slippage, commissions, financing and reported costs. Report internal latency separately from broker/network latency.

## Reconciliation
After reconnect, ambiguous response, missed event or periodic interval: fetch open positions/orders and transaction history; map references; detect unknown external activity; compare quantity, price, protection and status; classify discrepancies; freeze new exposure in affected scope if risk state is uncertain; resolve by broker truth or approved correction; append audit evidence. Never fabricate missing fills.
