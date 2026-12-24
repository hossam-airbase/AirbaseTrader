# Order Management and Execution Specification

## Responsibility split
- OMS: canonical order intent, lifecycle, idempotency and reservation linkage.
- EMS: dispatch, broker request mapping, response normalization and execution tracking.
- Broker adapter: authentication, endpoint semantics, precision, transport and raw response capture.
- Position service: projection from confirmed fills and reconciliation.
- Risk authority: approval of exposure and policy-controlled amendments.

## Canonical order command
Fields: intent ID, account reference, environment, instrument, side, order type, decimal quantity, optional limit/stop price, time-in-force, protection, strategy version, mission ID, risk authorization ID, idempotency key, created/expiry timestamps. Validate broker precision and constraints before dispatch.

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
 SUBMISSION_UNKNOWN --> ACKNOWLEDGED: confirmation found
 SUBMISSION_UNKNOWN --> PARTIALLY_FILLED: fills found
 SUBMISSION_UNKNOWN --> FILLED: full fill found
 SUBMISSION_UNKNOWN --> RECONCILIATION_REQUIRED: unresolved
 ACKNOWLEDGED --> PARTIALLY_FILLED
 ACKNOWLEDGED --> FILLED
 ACKNOWLEDGED --> CANCEL_PENDING
 PARTIALLY_FILLED --> FILLED
 PARTIALLY_FILLED --> CANCEL_PENDING
 CANCEL_PENDING --> CANCELLED
 CANCEL_PENDING --> PARTIALLY_FILLED: race fill
 CANCEL_PENDING --> FILLED: race fill
~~~

Do not regress terminal state due to stale/out-of-order broker events. Validate transitions against aggregate version and broker event identity.

## Idempotency
Unique idempotency key per account/action. Database uniqueness rejects duplicates. Reservation binds to normalized order parameters and policy version. Amendments create versioned commands; they do not mutate original submitted payload. Cancel/close races resolve against broker-confirmed fills and open quantity.

## Execution quality
Record decision, dispatch, broker response, broker execution and receive timestamps; requested/average fill prices; spread, slippage, commissions, financing and reported costs. Report internal latency separately from broker/network latency.

## Reconciliation
After reconnect, ambiguous response, missed event or periodic interval: fetch open positions/orders and transaction history; map references; detect unknown external activity; compare quantity, price, protection and status; classify discrepancies; freeze new exposure in affected scope if risk state is uncertain; resolve by broker truth or approved correction; append audit evidence. Never fabricate missing fills.
