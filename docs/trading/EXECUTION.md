# Order Management and Execution Specification

## Responsibility split
- OMS: canonical order intent, lifecycle, idempotency and reservation linkage.
- EMS: dispatch, broker request mapping, response normalization and execution tracking.
- Broker adapter: authentication, endpoint semantics, precision, transport and raw response capture.
- Position service: projection from confirmed fills and reconciliation.
- Risk authority: approval of exposure and policy-controlled amendments.

## Canonical order command
Fields: intent ID, account reference, environment, instrument, side, order type, decimal quantity, optional limit/stop price, time-in-force, protection, strategy version, mission ID, risk authorization ID, idempotency key, created/expiry timestamps. Validate broker precision and constraints before dispatch. The authorization must be scoped to the exact normalized order parameters, account, environment, instrument, quantity, policy version and expiry.

## State machine
~~~mermaid
stateDiagram-v2
 [*] --> DRAFT
 DRAFT --> RISK_PENDING
 RISK_PENDING --> REJECTED: risk denied
 RISK_PENDING --> AUTHORIZED: approved and reserved
 AUTHORIZED --> DISPATCH_PENDING
 DISPATCH_PENDING --> SUBMISSION_UNKNOWN: ambiguous response
 DISPATCH_PENDING --> ACKNOWLEDGED: broker ack
 DISPATCH_PENDING --> REJECTED: broker reject
 SUBMISSION_UNKNOWN --> ACKNOWLEDGED: broker order confirmed
 SUBMISSION_UNKNOWN --> PARTIALLY_FILLED: broker fill evidence
 SUBMISSION_UNKNOWN --> FILLED: full fill evidence
 SUBMISSION_UNKNOWN --> RECONCILIATION_REQUIRED: unresolved
 RECONCILIATION_REQUIRED --> ACKNOWLEDGED: working order conclusively found
 RECONCILIATION_REQUIRED --> PARTIALLY_FILLED: partial fill conclusively found
 RECONCILIATION_REQUIRED --> FILLED: full fill conclusively found
 RECONCILIATION_REQUIRED --> RECONCILED_ABSENT: authoritative absence proven
 RECONCILIATION_REQUIRED --> MANUAL_REVIEW: evidence conflicts or remains incomplete
 RECONCILED_ABSENT --> RISK_PENDING: new attempt after fresh risk evaluation
 ACKNOWLEDGED --> PARTIALLY_FILLED
 ACKNOWLEDGED --> FILLED
 ACKNOWLEDGED --> CANCEL_PENDING
 PARTIALLY_FILLED --> FILLED
 PARTIALLY_FILLED --> CANCEL_PENDING
 CANCEL_PENDING --> CANCELLED: broker confirms cancellation
 CANCEL_PENDING --> PARTIALLY_FILLED: race fill
 CANCEL_PENDING --> FILLED: race fill
~~~

RECONCILED_ABSENT is valid only when authoritative broker order, transaction/fill and position evidence covers the relevant reconciliation horizon. It does not itself authorize a retry. A retry is a new dispatch attempt with a new attempt identity, fresh risk evaluation/reservation and a documented link to the original intent. If evidence cannot establish presence or absence, remain in RECONCILIATION_REQUIRED or MANUAL_REVIEW; do not retry or release the reservation.

Do not regress terminal state due to stale/out-of-order broker events. Validate transitions against aggregate version and broker event identity. A broker acknowledgement is not a fill; only confirmed fills change filled quantity.

## Idempotency
Unique idempotency key per account/action/attempt. Database uniqueness rejects duplicate dispatch attempts. Reservation binds to normalized order parameters and policy version. Amendments create versioned commands; they do not mutate original submitted payload. Cancel/close races resolve against broker-confirmed fills and open quantity.

## Execution quality
Record decision, dispatch, broker response, broker execution and receive timestamps; requested/average fill prices; spread, slippage, commissions, financing and reported costs. Report internal latency separately from broker/network latency.

## Reconciliation
After reconnect, ambiguous response, missed event or periodic interval: fetch open positions/orders and transaction history; map references; detect unknown external activity; compare quantity, price, protection and status; classify discrepancies; freeze new exposure in affected scope if risk state is uncertain; resolve by broker truth or approved correction; append audit evidence. Never fabricate missing fills.
