# Canonical OMS Order and EMS Execution-Attempt State Machines

**Document ID:** AIRBASE-TRD-STATE-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed canonical design; domain-owner approval, contract generation and implementation tests pending  
**Owner:** Trading Engineering (OMS) and Broker Integration (EMS)  
**Last reviewed:** 2026-12-24  
**Applicable baseline:** Airbase Trader Pro engineering baseline 1.x  
**Authority:** Canonical lifecycle semantics for Airbase order aggregates and external execution attempts. API, broker, UI, event and data documents are projections/mappings of this specification.

## 1. Purpose and non-negotiable boundary

Airbase MUST model the logical order and each external broker dispatch attempt as separate aggregates with separate state machines.

- **OMS Order** is the canonical Airbase business request. OMS owns order identity, requested terms, risk authorization linkage, aggregate fill accounting, cancellation intent, aggregate version and lifecycle history.
- **EMS ExecutionAttempt** is one immutable attempt to submit or amend/cancel an order through a broker adapter. EMS owns attempt identity, dispatch lease, transport outcome, broker references, raw response evidence, confirmation polling and reconciliation status.
- **Broker facts** (accepted broker order, execution/deal, cancellation, rejection, position) are external facts. They are only recorded when supported by broker response or reconciliation evidence.
- **Risk Authority** alone authorizes exposure-increasing requests and atomically reserves capacity. OMS cannot grant risk permission. EMS cannot modify approved order economics.
- **Position and accounting projections** consume confirmed execution facts; they do not infer fills from acknowledgements or local order state.

The OMS state is not a mirror of every EMS transport state. A single OMS order may have multiple sequential execution attempts, but at most one unresolved exposure-increasing attempt may exist for the same logical order/attempt chain unless an explicit, separately authorized order-group policy permits concurrency.

## 2. Aggregate identities and invariants

### 2.1 Order aggregate

Required identity/context: `order_id`, `intent_id`, account reference, environment, instrument reference, side, requested quantity/unit, normalized order terms, order version, risk decision/reservation references, idempotency scope/key, correlation ID, created/expiry timestamps and immutable transition history.

The exact normalized request digest binds account, environment, instrument, side, quantity, order type, prices, time-in-force, protection, policy version and expiry. A material amendment is a new version/command and requires fresh risk authorization where it can change exposure.

### 2.2 ExecutionAttempt aggregate

Required identity/context: `execution_attempt_id`, `order_id`, attempt sequence, command digest, risk authorization reference, adapter/capability revision, broker client reference where supported, broker order/deal references, dispatch state, transport timestamps, raw request/response evidence references, reconciliation run and immutable attempt transitions.

An attempt identity is never reused. A retry after conclusive broker absence is a new attempt identity, never a resend of an ambiguous attempt.

### 2.3 Cross-aggregate invariants

1. No dispatch without a current, unconsumed, exact-request risk reservation and valid scoped grant.
2. No blind retry after timeout, lost response or ambiguous acknowledgement.
3. Acknowledgement is not execution; only confirmed fills update executed quantity.
4. Cancel request is not cancellation; only confirmed broker cancellation establishes cancelled remaining quantity.
5. Duplicate delivery is idempotent; out-of-order facts cannot regress aggregate version or erase confirmed executions.
6. Partial fills are additive immutable facts with unique broker execution identity and cumulative quantity derived from facts.
7. Unknown, stale, contradictory or incomplete broker evidence remains explicitly unknown; it is not coerced to rejected, absent, cancelled or flat.
8. An unresolved attempt retains conservative risk reservation. Reservation release/reduction is driven by Risk Authority using confirmed remaining exposure and policy.
9. A broker-confirmed fill may arrive after cancel request or apparent terminal handling; late facts are appended and reconciled, never discarded.
10. No OMS/EMS state transition may disable, delete, deactivate or close a Capital.com DEMO or LIVE account. Airbase authorization restrictions are separate.

## 3. OMS Order state machine

### 3.1 State definitions

| State | Meaning | Class |
|---|---|---|
| `DRAFT` | Order aggregate created from an intent; not yet validated | Non-terminal |
| `VALIDATING` | OMS validates scope, instrument, terms, expiry and idempotency | Non-terminal |
| `RISK_PENDING` | Awaiting deterministic Risk Authority decision/reservation | Non-terminal |
| `RISK_AUTHORIZED` | Exact order digest has valid authorization and reservation | Non-terminal |
| `READY_TO_DISPATCH` | Order persisted and eligible for EMS attempt creation; dispatch still revalidates grants/reservation | Non-terminal |
| `EXECUTION_PENDING` | At least one attempt has been dispatched; external outcome not yet established | Non-terminal |
| `EXECUTION_UNCERTAIN` | An attempt has ambiguous outcome; reconciliation-first restriction applies | Non-terminal |
| `WORKING` | Broker-confirmed working order exists | Non-terminal |
| `PARTIALLY_FILLED` | One or more confirmed fills exist and remaining quantity is positive | Non-terminal |
| `CANCEL_REQUESTED` | Cancellation command accepted internally; broker cancellation not yet confirmed | Non-terminal |
| `REQUIRES_REAUTHORIZATION` | Previous attempt conclusively absent/rejected or authorization expired; new attempt requires fresh risk evaluation | Non-terminal |
| `RECONCILIATION_REQUIRED` | Broker/internal facts conflict or are incomplete; new exposure dispatch blocked | Non-terminal |
| `MANUAL_REVIEW` | Automated evidence cannot safely resolve the order | Non-terminal / operational hold |
| `FILLED` | Confirmed executions satisfy requested quantity under instrument precision rules | Terminal for requested quantity; late corrections remain append-only |
| `CANCELLED` | Broker-confirmed cancellation of all remaining quantity; prior partial fills remain recorded | Terminal for remaining quantity |
| `REJECTED` | Definitive rejection before any working/fill state for this order version | Terminal for this version |
| `EXPIRED` | Expiry reached before dispatch or broker-confirmed expiry semantics established | Terminal for this version |
| `FAILED_PRE_DISPATCH` | Local validation, authorization or persistence failure conclusively occurred before network dispatch | Terminal for this attempt/version |

### 3.2 Allowed transitions

| From | To | Trigger and guard |
|---|---|---|
| `DRAFT` | `VALIDATING` | Create/submit order command; authenticated actor and idempotency key |
| `VALIDATING` | `RISK_PENDING` | Local validation passed; exact normalized request persisted |
| `VALIDATING` | `FAILED_PRE_DISPATCH` | Invalid scope/terms/precision/expiry or local failure before dispatch |
| `RISK_PENDING` | `RISK_AUTHORIZED` | Risk Authority returns AUTHORIZED and atomic reservation for exact digest |
| `RISK_PENDING` | `REJECTED` | Definitive risk denial for this order version |
| `RISK_PENDING` | `FAILED_PRE_DISPATCH` | Risk authority unavailable/stale or command fails before dispatch; no broker request sent |
| `RISK_AUTHORIZED` | `READY_TO_DISPATCH` | Authorization, reservation and command committed |
| `READY_TO_DISPATCH` | `EXECUTION_PENDING` | EMS attempt durably created and dispatch initiated |
| `READY_TO_DISPATCH` | `FAILED_PRE_DISPATCH` | Final local pre-dispatch guard fails before any network send |
| `EXECUTION_PENDING` | `EXECUTION_UNCERTAIN` | EMS reports timeout/lost response/ambiguous transport outcome |
| `EXECUTION_PENDING` | `WORKING` | Broker working order fact confirmed |
| `EXECUTION_PENDING` | `PARTIALLY_FILLED` | Confirmed partial execution fact |
| `EXECUTION_PENDING` | `FILLED` | Confirmed full execution facts |
| `EXECUTION_PENDING` | `REJECTED` | Definitive broker rejection fact |
| `EXECUTION_UNCERTAIN` | `WORKING` | Reconciliation conclusively finds broker working order |
| `EXECUTION_UNCERTAIN` | `PARTIALLY_FILLED` | Reconciliation confirms partial fill |
| `EXECUTION_UNCERTAIN` | `FILLED` | Reconciliation confirms full fill |
| `EXECUTION_UNCERTAIN` | `REQUIRES_REAUTHORIZATION` | Authoritative evidence proves no broker acceptance/execution; original attempt remains immutable |
| `EXECUTION_UNCERTAIN` | `RECONCILIATION_REQUIRED` | Evidence conflicts or cannot establish final outcome |
| `WORKING` | `PARTIALLY_FILLED` | Confirmed execution increases cumulative filled quantity |
| `WORKING` | `FILLED` | Confirmed executions satisfy requested quantity |
| `WORKING` | `CANCEL_REQUESTED` | Authorized cancel command accepted; not yet broker-confirmed |
| `PARTIALLY_FILLED` | `FILLED` | Confirmed additional execution completes requested quantity |
| `PARTIALLY_FILLED` | `CANCEL_REQUESTED` | Authorized cancel remaining quantity |
| `CANCEL_REQUESTED` | `CANCELLED` | Broker-confirmed cancellation of remaining quantity after fill/cancel reconciliation |
| `CANCEL_REQUESTED` | `PARTIALLY_FILLED` | Fill race confirms additional but incomplete execution; cancellation remains unresolved/re-evaluated |
| `CANCEL_REQUESTED` | `FILLED` | Fill race completes requested quantity |
| Any non-terminal state | `RECONCILIATION_REQUIRED` | Material mismatch, missing sequence, stale position/order snapshot or contradictory broker evidence |
| `RECONCILIATION_REQUIRED` | `WORKING` / `PARTIALLY_FILLED` / `FILLED` / `CANCELLED` / `REJECTED` | Authoritative evidence resolves to corresponding broker fact |
| `RECONCILIATION_REQUIRED` | `REQUIRES_REAUTHORIZATION` | Conclusive absence is proven across required broker evidence horizon |
| `RECONCILIATION_REQUIRED` | `MANUAL_REVIEW` | Automated resolution exhausted or evidence remains contradictory |
| `MANUAL_REVIEW` | Any resolved state above | Explicit authorized resolution backed by recorded evidence and reviewer identity |

Transitions not listed are rejected. No wall-clock timeout alone may produce `FILLED`, `CANCELLED`, `REJECTED` or proven absence.

## 4. EMS ExecutionAttempt state machine

### 4.1 State definitions and transitions

| State | Meaning | Allowed next state(s) |
|---|---|---|
| `CREATED` | Immutable attempt record persisted; not yet sent | `DISPATCH_READY`, `ABORTED_PRE_SEND` |
| `DISPATCH_READY` | Outbox/lease claimed; immediate guards pending | `SENDING`, `ABORTED_PRE_SEND` |
| `SENDING` | Request may be in flight; network side effect may have occurred | `ACKNOWLEDGED_PENDING_CONFIRMATION`, `BROKER_REJECTED`, `SUBMISSION_UNKNOWN` |
| `SUBMISSION_UNKNOWN` | Request may have reached broker but response is missing/ambiguous | `RECONCILING` |
| `ACKNOWLEDGED_PENDING_CONFIRMATION` | Broker acknowledged/returned asynchronous reference; final order/execution status not established | `RECONCILING` |
| `RECONCILING` | Queries open orders, confirmation, transaction/deal history and position evidence | `WORKING`, `PARTIALLY_FILLED`, `FILLED`, `CANCELLED`, `BROKER_REJECTED`, `RECONCILED_ABSENT`, `MANUAL_REVIEW` |
| `WORKING` | Broker working order conclusively identified | `PARTIALLY_FILLED`, `FILLED`, `CANCEL_PENDING`, `RECONCILING` |
| `PARTIALLY_FILLED` | Confirmed execution quantity is positive but incomplete | `FILLED`, `CANCEL_PENDING`, `RECONCILING` |
| `CANCEL_PENDING` | Cancel request dispatched; cancellation not yet confirmed | `CANCELLED`, `PARTIALLY_FILLED`, `FILLED`, `RECONCILING` |
| `FILLED` | Confirmed execution quantity satisfies order quantity | Reconciliation may append corrections; never erase fill facts |
| `CANCELLED` | Broker cancellation of remaining quantity confirmed | Reconciliation may append late fills/corrections |
| `BROKER_REJECTED` | Definitive broker rejection received or reconciled | Terminal attempt; new attempt requires fresh authorization |
| `RECONCILED_ABSENT` | Authoritative evidence proves this attempt was not accepted/executed over required horizon | Terminal attempt; new attempt identity and fresh risk authorization required |
| `ABORTED_PRE_SEND` | EMS proved no network request was sent | Terminal attempt |
| `MANUAL_REVIEW` | Outcome cannot safely be established | Hold; explicit reviewed resolution only |

### 4.2 Dispatch and uncertainty rules

- Persist the attempt and outbox record before network dispatch. Do not hold a database transaction across network I/O.
- Revalidate exact command digest, grant scope/expiry/revocation, environment/account/instrument, broker capability revision, quote/account freshness, reconciliation health and reservation immediately before send.
- A transport timeout after a request may have been written is `SUBMISSION_UNKNOWN`, not `BROKER_REJECTED`.
- `ACKNOWLEDGED_PENDING_CONFIRMATION` is not a confirmed working order unless broker evidence establishes that state.
- Query broker confirmation (if a reference exists), open/working orders, transaction/deal history and position state using a bounded overlapping time window.
- `RECONCILED_ABSENT` requires authoritative evidence across all broker surfaces that could reveal acceptance/execution, and must respect broker-specific eventual-consistency limits. If those semantics are not verified, absence cannot be declared.
- A retry is a new `execution_attempt_id`, linked to the same logical order and prior attempt, with fresh risk decision/reservation and current pre-dispatch checks.
- Exactly-once delivery across the broker boundary is not claimed. Internal at-least-once delivery is made safe with inbox/outbox and idempotent fact processing.

### 4.3 OMS Order state diagram

~~~mermaid
stateDiagram-v2
  [*] --> DRAFT
  DRAFT --> VALIDATING
  VALIDATING --> RISK_PENDING
  VALIDATING --> FAILED_PRE_DISPATCH
  RISK_PENDING --> RISK_AUTHORIZED
  RISK_PENDING --> REJECTED
  RISK_PENDING --> FAILED_PRE_DISPATCH
  RISK_AUTHORIZED --> READY_TO_DISPATCH
  READY_TO_DISPATCH --> EXECUTION_PENDING
  READY_TO_DISPATCH --> FAILED_PRE_DISPATCH
  EXECUTION_PENDING --> EXECUTION_UNCERTAIN
  EXECUTION_PENDING --> WORKING
  EXECUTION_PENDING --> PARTIALLY_FILLED
  EXECUTION_PENDING --> FILLED
  EXECUTION_PENDING --> REJECTED
  EXECUTION_UNCERTAIN --> WORKING
  EXECUTION_UNCERTAIN --> PARTIALLY_FILLED
  EXECUTION_UNCERTAIN --> FILLED
  EXECUTION_UNCERTAIN --> REQUIRES_REAUTHORIZATION
  EXECUTION_UNCERTAIN --> RECONCILIATION_REQUIRED
  WORKING --> PARTIALLY_FILLED
  WORKING --> FILLED
  WORKING --> CANCEL_REQUESTED
  PARTIALLY_FILLED --> FILLED
  PARTIALLY_FILLED --> CANCEL_REQUESTED
  CANCEL_REQUESTED --> CANCELLED
  CANCEL_REQUESTED --> PARTIALLY_FILLED
  CANCEL_REQUESTED --> FILLED
  RECONCILIATION_REQUIRED --> WORKING
  RECONCILIATION_REQUIRED --> PARTIALLY_FILLED
  RECONCILIATION_REQUIRED --> FILLED
  RECONCILIATION_REQUIRED --> CANCELLED
  RECONCILIATION_REQUIRED --> REJECTED
  RECONCILIATION_REQUIRED --> REQUIRES_REAUTHORIZATION
  RECONCILIATION_REQUIRED --> MANUAL_REVIEW
  REQUIRES_REAUTHORIZATION --> RISK_PENDING
  MANUAL_REVIEW --> WORKING
  MANUAL_REVIEW --> PARTIALLY_FILLED
  MANUAL_REVIEW --> FILLED
  MANUAL_REVIEW --> CANCELLED
  MANUAL_REVIEW --> REJECTED
  MANUAL_REVIEW --> REQUIRES_REAUTHORIZATION
~~~

### 4.4 EMS ExecutionAttempt state diagram

~~~mermaid
stateDiagram-v2
  [*] --> CREATED
  CREATED --> DISPATCH_READY
  CREATED --> ABORTED_PRE_SEND
  DISPATCH_READY --> SENDING
  DISPATCH_READY --> ABORTED_PRE_SEND
  SENDING --> ACKNOWLEDGED_PENDING_CONFIRMATION
  SENDING --> BROKER_REJECTED
  SENDING --> SUBMISSION_UNKNOWN
  SUBMISSION_UNKNOWN --> RECONCILING
  ACKNOWLEDGED_PENDING_CONFIRMATION --> RECONCILING
  RECONCILING --> WORKING
  RECONCILING --> PARTIALLY_FILLED
  RECONCILING --> FILLED
  RECONCILING --> CANCELLED
  RECONCILING --> BROKER_REJECTED
  RECONCILING --> RECONCILED_ABSENT
  RECONCILING --> MANUAL_REVIEW
  WORKING --> PARTIALLY_FILLED
  WORKING --> FILLED
  WORKING --> CANCEL_PENDING
  PARTIALLY_FILLED --> FILLED
  PARTIALLY_FILLED --> CANCEL_PENDING
  CANCEL_PENDING --> CANCELLED
  CANCEL_PENDING --> PARTIALLY_FILLED
  CANCEL_PENDING --> FILLED
  WORKING --> RECONCILING
  PARTIALLY_FILLED --> RECONCILING
  CANCEL_PENDING --> RECONCILING
~~~

## 5. Fill, cancel, replace and correction semantics

- Fill facts are immutable, uniquely identified by broker execution/deal ID where available, and deduplicated by stable broker identity plus adapter-defined fallback fingerprint.
- Cumulative filled quantity is derived from accepted unique fill facts, not a mutable broker status string alone.
- Cancel request records intent. It does not reduce exposure or release reservation until broker-confirmed remaining quantity and any fill race are reconciled.
- Replace/amend creates a new order version/command and a linked execution attempt. Material changes require fresh risk authorization; broker support is capability-gated.
- Late fills after cancellation/rejection/terminal projection are appended, trigger reconciliation and accounting correction, and may move the *derived operational view* into a discrepancy/manual-review condition. Historical facts are never deleted.
- Corrections to accounting or execution attribution are compensating records, not mutation of original evidence.

## 6. Canonical event mapping

Canonical transport event types and payload schema versions are owned by [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md). OMS transitions emit `order.state.changed`; EMS attempt transitions emit `execution.attempt.state.changed`. Broker facts remain separate source-attributed events such as `broker.order.acknowledged`, `broker.order.rejected`, `broker.execution.confirmed` and `broker.order.cancelled`. The generic state-change payload carries `from_state`, `to_state`, `transition_id`, `reason_code`, aggregate version and evidence references.

The canonical event catalogue defines proposed schema versions and compatibility rules. Do not publish production wire events until each event's machine-readable schema and producer/consumer contract are frozen. An EMS state change to `SENDING` is not a broker confirmation; a broker acknowledgement does not imply OMS `WORKING`; only broker-confirmed execution facts update fills.
 
## 7. API, data and UI projections

- Public/client order APIs expose the OMS state and immutable transition history. They do not expose EMS transport internals as if they were order lifecycle states.
- Privileged operational diagnostics may expose linked attempt summaries and reconciliation evidence under separate authorization.
- Database schema persists separate `orders` and `execution_attempts` aggregates with explicit foreign key and unique attempt sequence scoped to order; exact DDL/migration remains owned by `docs/data/SCHEMA-SPECIFICATION.md`.
- UI must distinguish “submission outcome unknown”, “broker acknowledgement awaiting confirmation”, “working”, “partially filled”, “cancel requested”, “cancelled” and “filled”. Never label acknowledgement as filled or local cancel request as cancelled.
- Operator controls must not offer retry while an attempt is unresolved. Manual resolution requires reason, evidence, actor and review audit.

## 7.1 Canonical UI state projection

The Orders screen is a projection of the OMS aggregate. The following labels and action restrictions are normative:

| OMS state | User-facing label | Permitted UI behavior |
|---|---|---|
| `DRAFT` / `VALIDATING` | Draft / Validating | Show submitted terms; no claim of broker submission |
| `RISK_PENDING` | Risk review pending | Show pending; no dispatch/retry action |
| `RISK_AUTHORIZED` | Risk authorized | Show policy/reservation expiry; dispatch is backend-controlled |
| `READY_TO_DISPATCH` | Ready to submit | No client-side broker call; show exact authorized request |
| `EXECUTION_PENDING` | Submission pending | Show pending; poll/subscribe; do not repeat command |
| `EXECUTION_UNCERTAIN` | Submission outcome unknown | Persistent warning; disable retry and duplicate submit; provide reconciliation/evidence link |
| `WORKING` | Working at broker | Show broker reference and last confirmation time; allow authorized cancel request |
| `PARTIALLY_FILLED` | Partially filled | Show confirmed filled/remaining quantities and source time; allow policy-authorized cancel remaining |
| `CANCEL_REQUESTED` | Cancellation requested | Do not label cancelled or release risk; show pending confirmation |
| `REQUIRES_REAUTHORIZATION` | Broker absence confirmed — new authorization required | No one-click retry; a new request requires fresh risk evaluation and confirmation |
| `RECONCILIATION_REQUIRED` | Reconciliation required | Block new exposure in affected scope; show discrepancy and freshness |
| `MANUAL_REVIEW` | Manual review required | Disable retry; display accountable operator workflow and evidence |
| `FILLED` | Filled | Display only confirmed fill quantity and execution evidence |
| `CANCELLED` | Cancelled | Display confirmed cancelled remaining quantity; preserve prior fills |
| `REJECTED` | Rejected | Show normalized reason and source; new order is a new authorized request |
| `EXPIRED` | Expired | Distinguish local pre-dispatch expiry from broker-confirmed expiry |
| `FAILED_PRE_DISPATCH` | Not sent — failed before dispatch | Show that broker request was not sent only when EMS proves this |

EMS diagnostic states are not shown as OMS order states. Where privileged diagnostics are available, render a separate attempt timeline:
- `ACKNOWLEDGED_PENDING_CONFIRMATION`: “Broker acknowledged — confirmation pending”; not “Working” or “Filled”.
- `SUBMISSION_UNKNOWN`: “Submission outcome unknown”; retry disabled.
- `RECONCILING`: “Checking broker orders, transactions and positions”.
- `RECONCILED_ABSENT`: “No broker order found after required reconciliation”; any new attempt still requires fresh risk authorization.
- `BROKER_REJECTED`: “Broker rejected”; display broker evidence and normalized reason.
- `CANCEL_PENDING`: “Cancellation pending”; not “Cancelled”.

All financial state displays include environment/account scope, source authority, as-of time, freshness and correlation/evidence reference. The UI MUST NOT optimistically mutate an order into a broker-confirmed state.

## 8. Required verification matrix

| Test ID | Scenario | Expected invariant |
|---|---|---|
| OMS-STATE-001 | Illegal transition and optimistic version conflict | Reject without partial mutation |
| OMS-STATE-002 | Risk denial/stale/unavailable | No EMS attempt or broker request |
| OMS-STATE-003 | Authorization digest changes | Invalidate authorization; re-evaluate |
| EMS-ATT-001 | Timeout before send is proven | `ABORTED_PRE_SEND`; no broker side effect |
| EMS-ATT-002 | Timeout after request may have left process | `SUBMISSION_UNKNOWN`; no blind resend |
| EMS-ATT-003 | Broker accepts but response is lost | Reconcile to broker fact; do not duplicate order |
| EMS-ATT-004 | Delayed asynchronous acknowledgement | Remain pending confirmation until authoritative lookup |
| OMS-FILL-001 | Duplicate fill event | Exactly one accepted fill fact |
| OMS-FILL-002 | Out-of-order and partial fills | Cumulative quantity correct; no state regression |
| OMS-CANCEL-001 | Cancel request followed by fill race | Broker-confirmed outcome determines remaining quantity |
| OMS-CANCEL-002 | Cancel timeout/unknown response | Remain pending/reconciling; no false cancellation |
| OMS-REC-001 | Broker absence conclusively established | Attempt terminal absent; new attempt requires new identity and risk authorization |
| OMS-REC-002 | Conflicting order/transaction/position evidence | Reconciliation required/manual review; block new exposure in affected scope |
| OMS-REC-003 | Restart with unknown attempt | Restore unresolved state and continue reconciliation; never replay external send |
| OMS-SEC-001 | Strategy/AI attempts direct broker dispatch | Denied by network and authorization boundaries |
| OMS-ACC-001 | Emergency suspension | New Airbase exposure blocked; broker accounts remain intact |

All tests require deterministic fixtures, exact contract/schema versions, commit SHA, CI run and environment evidence. Broker-dependent assertions require official specification revision and controlled DEMO evidence; tag unverified behavior `VERIFY_AGAINST_BROKER_SPEC`.

## 9. Assumptions and decisions still required

1. **Broker absence semantics:** No universal absence guarantee is assumed. Capital.com confirmation/history consistency windows and client-reference query support must be verified against the current official specification and DEMO evidence.
2. **Attempt cardinality:** Default is one unresolved exposure-increasing attempt per order. Any parallel child/OCO execution requires explicit aggregate semantics and broker capability proof.
3. **Partial fill accounting:** Fill facts are additive and immutable; reservation treatment is Risk Authority policy, not hard-coded in OMS/EMS.
4. **Terminal corrections:** Historical attempt facts are immutable. Late facts trigger discrepancy handling and derived view correction.
5. **Order expiry:** Local expiry before dispatch can fail safely; broker-side expiry requires confirmed broker semantics.

These decisions require sign-off from OMS owner, EMS/Broker Integration owner, Risk Authority, Data Platform and Frontend Platform before freezing machine-readable contracts.

## 10. Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0-proposed | 2026-12-24 | Establish separate canonical OMS order and EMS execution-attempt state machines and cross-boundary invariants. |


## NautilusTrader compatibility and financial persistence

This state machine remains the canonical Airbase OMS aggregate and EMS attempt lifecycle. NautilusTrader's ExecutionEngine is a reference for routing and report application, not a reason to merge OMS and EMS. Compatibility mappings and differential tests are defined in [AIR-NT-COMPAT-001](../engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md). Persist aggregate transitions and broker execution facts according to [AIR-DB-001](../data/AIR-DB-001-UNIFIED-TRADING-DATABASE-AND-FINANCIAL-LEDGER.md); test generated transition sequences and races under [AIR-TEST-002](../quality/AIR-TEST-002-ENGINE-CONFORMANCE-AND-DIFFERENTIAL-TESTING.md).
