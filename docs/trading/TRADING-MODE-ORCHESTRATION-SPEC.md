# Trading Mode Orchestration and Authorization Specification

**Document ID:** AIRBASE-TRD-MODE-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed engineering baseline  
**Owner:** Trading Platform / Authorization Engineering  
**Last reviewed:** 2026-12-24

## 1. Purpose and authority

Define implementable contracts for Manual, Assisted and Autonomous trading. Mode is an operating policy, not a UI preference. It governs who may originate decisions and which approvals are required; it never removes deterministic risk authorization, broker reconciliation, audit or environment isolation. Risk Authority, OMS/EMS and Autonomous Operations remain authoritative for execution and safety.

## 2. Non-negotiable invariants

1. Every exposure-increasing order, amendment or replacement passes central deterministic Risk Authority and obtains an atomic reservation before OMS/EMS dispatch.
2. All modes use the same canonical intent, risk, reservation, OMS/EMS, broker reconciliation and immutable audit path.
3. A UI click, agent output, strategy signal, mode flag or environment variable is never sufficient authorization.
4. Operator suspension blocks new platform-originated autonomous exposure at the authorization boundary. It must never disable, delete, deactivate, close or alter the existence/configuration of a broker account.
5. Suspension does not imply liquidation or bypass hard risk limits. Existing positions remain supervised under protective policy; close/reduce requests follow bounded emergency policy.
6. Mode transitions do not change broker account identity, credentials, account status or DEMO/LIVE environment. Position supervision and lifecycle states remain governed by AIR-TRD-POSITION-STATE-001; changing MANUAL/ASSISTED/AUTONOMOUS mode never changes broker position identity or terminal state.
7. Unknown, stale, unreconciled or conflicting state fails closed for new exposure. Bounded risk-reducing actions follow separately approved policy.
8. Transitions, approvals, denials, overrides and actions are attributable, timestamped, correlated and durably recorded.

## 3. Domain model

### 3.1 Operating modes

| Mode | Decision origin | Approval | Execution path |
|---|---|---|---|
| Manual | Human operator | Explicit operator submission | Intent -> Risk -> reservation -> OMS/EMS |
| Assisted | Strategy/analytics/AI recommendation | Human approves exact bounded proposal | Same path; approval is scoped and expires |
| Autonomous | Registered strategy or authorized agent | Prior scoped grant; no per-trade click | Same path; policy and Risk evaluate every intent |

Scope is explicit across operator, environment, account, strategy/agent, instrument universe and action class. No implicit authorization inheritance is allowed.

### 3.2 Records

- TradingModeAssignment: scope, mode, version, effective time, expiry, issuer, approvals and status.
- ModeTransitionRequest: source/target mode, scope, reason, requester, policy snapshot and expected assignment version.
- ExecutionApproval: proposal hash, account/environment, instrument, side, quantity ceiling, order type, protection bounds, max risk, expiry, approver and authentication context.
- AutonomyGrant: strategy/agent identity and artifact digest, allowed scopes/actions, risk-policy version, limits, validity and revocation state.
- OperatorIntervention: suspend/resume/override action, scope, reason, actor, effective sequence and resulting state.
- ModeDecisionRecord: evaluated policy, decision, evidence references, correlation ID and audit sequence.

Use decimal/fixed-point quantities and monetary values. Records are versioned and immutable after commit; corrections are compensating events.

## 4. State machines

### 4.1 Mode assignment

Allowed transitions: UNASSIGNED to MANUAL, ASSISTED or AUTONOMOUS; MANUAL <-> ASSISTED; ASSISTED -> AUTONOMOUS; AUTONOMOUS -> ASSISTED or MANUAL. Every transition is an audited command, not a direct field update. Use optimistic concurrency and idempotent request IDs.

Reject a transition if identity/entitlement/step-up authentication or required dual approval is absent; account/environment is ambiguous; target mode is disabled for the deployment; risk policy, strategy artifact, instrument scope or grant is missing/expired; required data, reconciliation, risk, audit or broker readiness is unhealthy; or an incident/intervention prohibits it.

### 4.2 Autonomous control state

Mode and intervention state are separate dimensions. AUTONOMOUS may be ACTIVE, SUSPENDED, DEGRADED or QUARANTINED.

- ACTIVE: scoped autonomous intents may be evaluated.
- SUSPENDED: reject new autonomous exposure; preserve position supervision and reconciliation.
- DEGRADED: block new exposure when a required dependency is stale/unavailable; permit safe observation and policy-approved risk reduction.
- QUARANTINED: revoke affected grant and block new intents pending investigation/reapproval.

Suspension takes effect at the authorization boundary. Resume requires audited operator action, fresh readiness checks, current reconciliation, unexpired grants and fresh risk-policy evaluation. Expired grants and stale approvals cannot be restored.

## 5. Authorization semantics

### 5.1 Manual mode

The operator creates and submits an order. Server-side checks verify identity, scope, account/environment, current market/account state and risk. Manual operation cannot bypass hard limits, margin checks, duplicate prevention, instrument constraints or execution safety.

### 5.2 Assisted mode: single-action approval

The UI may offer one deliberate **Approve and Execute** action. This is one interaction, not a shortcut around controls. Before enabling it, the server must produce an immutable proposal preview showing:
- exact environment and selected broker account;
- instrument, side, quantity, order type and price constraints;
- stop/limit protection and whether broker-confirmed or merely requested;
- estimated gross/net risk, margin impact, costs and portfolio concentration;
- data timestamps/freshness, rationale, source and model/strategy version;
- approval expiry and partial-fill/replace behavior.

The click approves only the proposal hash and bounded fields displayed. Server execution revalidates identity, expiry, hash, account binding, market/account freshness, risk policy, available reservation and instrument constraints. Any material change invalidates approval. Risk denial is final. Never trust client-side permissions or stale previews.

### 5.3 Autonomous mode

Requires an approved strategy/agent artifact digest and isolated runtime identity; explicit narrow AutonomyGrant; allowed environment/account/instrument/timeframe/action scopes; bounded order size, per-trade risk, gross/net exposure, leverage/margin, loss/drawdown, order-rate and concurrent-position limits; approved strategy/risk versions and expiry; verified DEMO soak and fault evidence before LIVE; independent production approval, jurisdiction/broker eligibility evidence and explicit operator activation for LIVE.

AI agents may propose and prioritize intents but have no broker credentials, raw broker endpoints or authority to grant themselves permissions. AI output is an untrusted proposal subject to the same deterministic gates.

## 6. Human intervention and emergency behavior

Commands:
- SUSPEND_NEW_AUTONOMOUS_EXPOSURE: immediate deny for new autonomous exposure in selected scope.
- REVOKE_AUTONOMY_GRANT: invalidate a grant and its pending approvals.
- PAUSE_STRATEGY: stop intent generation; not a substitute for risk suspension.
- REQUEST_RISK_REDUCTION: create a bounded close/reduce request evaluated under emergency policy.
- RESUME_AUTONOMY: allowed only after revalidation and audited approval.

Display scope, effective state, time, actor, in-flight commands and reconciliation status. An in-flight order is not assumed cancelled: query/reconcile broker state and represent UNKNOWN until resolved; never blindly retry. Suspension must not close or disable the Capital.com DEMO/LIVE accounts.

## 7. Service boundaries and contracts

Suggested commands: RequestTradingModeTransition, ApproveAssistedProposal, IssueAutonomyGrant, RevokeAutonomyGrant, SuspendAutonomousTrading, ResumeAutonomousTrading, PauseStrategy, RequestEmergencyRiskReduction.

Suggested events: TradingModeTransitionRequested/Approved/Rejected/Applied, AssistedProposalCreated/Approved/Expired/Invalidated, AutonomyGrantIssued/Revoked/Expired, AutonomousTradingSuspended/Resumed, ModePolicyViolationDetected.

Mode Policy owns assignments and grants, not broker execution. Identity/Policy authenticates actors. Risk Authority owns exposure decisions/reservations. OMS/EMS owns dispatch and lifecycle. Reconciliation owns broker truth. Black Box owns durable evidence. Frontend and agents use versioned APIs and read models only.

## 8. Failure handling

| Failure | Required behavior |
|---|---|
| Risk service unavailable | Fail closed for new exposure; retain suspension |
| Audit persistence unavailable | Reject authorization-changing commands and new exposure |
| Stale quote/account/margin | Invalidate assisted approval; block autonomous exposure |
| Broker stream disconnect | Mark degraded; reconcile before new exposure |
| Ambiguous submit/cancel | Keep UNKNOWN; query/reconcile before retry |
| Agent crash/heartbeat loss | Quarantine agent; revoke or suspend scoped grant |
| Duplicate command/event | Idempotent processing; no duplicate order |
| Clock skew/expired approval | Reject; require fresh proposal |
| Suspension/dispatch race | Serialize at authorization boundary and test linearization outcomes |

## 9. Security and observability

Use least-privilege identities, short-lived signed approvals, step-up authentication, dual control where policy requires, immutable audit, secret isolation and server-side enforcement. Broker secrets never enter UI, strategy or agent contexts.

Measure mode by scope; transition outcomes/latency; grants/expiries; assisted approval-to-submit; denials by reason; suspended exposure attempts; stale approvals; risk denials; unknown broker outcomes; reconciliation lag; agent heartbeat/quarantine. Redact tokens and account secrets.

## 10. Acceptance tests

- State-machine/property tests prove no unauthorized transition or execution path.
- Race tests prove suspension wins against not-yet-dispatched autonomous intents at the defined authorization linearization point.
- Replay reproduces transitions from immutable history.
- Contract tests verify proposal hash binding, expiry, changed-field invalidation and scope isolation.
- Fault injection covers risk/audit outage, stale data, partitions, duplicate/out-of-order events, agent crash, ambiguous submit/cancel and restart.
- Integration tests prove all modes share Risk Authority and OMS/EMS.
- UI E2E verifies exact preview, one-action approval, scope and intervention state.
- DEMO soak validates transitions, intervention latency and recovery; LIVE remains blocked until independent release gates pass.

## 11. Reverse-engineering evaluation

Evaluate components, not whole-platform adoption:
- **NautilusTrader:** event-driven execution, strategy lifecycle, portfolio/account models and risk integration. Verify license obligations, extension boundaries, event ordering, persistence/replay and test coverage.
- **LEAN:** brokerage/execution abstractions, risk models and algorithm lifecycle. Assess .NET integration cost, lifecycle semantics, broker fit, licensing and operational footprint.
- **Freqtrade:** callbacks, protections, dry-run/live separation and configuration. Assess single-process assumptions, exchange-specific semantics, concurrency and safety boundaries.
- **Hummingbot:** Strategy V2 controllers/executors and orchestration. Assess connector model, executor lifecycle, async complexity, observability and CFD fit.

For each candidate record source commit, SPDX/license/notices, advisories/dependency tree, test evidence, failure semantics, performance, operational burden, adaptation cost and ADR. Reference patterns are not dependencies until approved.

## 12. Traceability

Canonical requirements: REQ-MOD-001 through REQ-MOD-010 in SRS. Related: REQ-GOV-001/002/008, REQ-CMD-004, REQ-FLT-004, REQ-EXE-*, REQ-AI-*, REQ-DEP-* and Risk/OMS/Autonomous Operations specifications.


## Canonical position state reference

Trading mode controls decision origin and approval only. It does not redefine position states, broker position identity or close/protection behavior. All modes consume AIR-TRD-POSITION-STATE-001 and the registered AIR-EVT-POS-001..008 fact events.
