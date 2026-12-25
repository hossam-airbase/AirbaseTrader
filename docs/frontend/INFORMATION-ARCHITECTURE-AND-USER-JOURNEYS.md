# Information Architecture and User Journey Specifications

**Document ID:** AIRBASE-UX-IA-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed information architecture and user journeys; E2E acceptance pending  
**Owner:** Product Experience / Frontend Architecture  
**Last reviewed:** 2026-12-24

## 1. Navigation hierarchy

### Global shell
- Persistent environment/account rail
- Command header: mode, Airbase permission, risk state, broker/API/stream health, market session and incidents
- Primary navigation grouped by task
- Workspace canvas
- Context inspector
- Persistent alert/activity center
- Search and command palette

### Navigation groups
1. **Operate:** Command Center, Mission Control, Live Terminal, Orders, Positions, ITME.
2. **Understand:** Market Intelligence, Charts, Portfolio, Risk, Analytics, Black Box.
3. **Build:** Strategy Fleet, Research/Backtesting, AI/Agents.
4. **Operate platform:** Broker Connections, System Health, Notifications, Settings, Help.

Navigation visibility is permission-aware but not a substitute for backend access control. Hidden routes remain protected server-side.

## 2. Primary user journeys

### J1 — Establish safe operating context
1. Authenticate to Airbase with MFA as policy requires.
2. Select an existing broker account reference; do not create, close, switch or alter broker account settings.
3. Confirm environment label (DEMO/LIVE), masked account identity and broker-reported identity match.
4. Inspect session, REST, stream, data freshness and reconciliation status.
5. Review risk policy, trading permission and active incidents.
6. Reach READY only when required evidence is current; otherwise show explicit blocker list.

Acceptance: account mismatch or unknown environment blocks exposure-increasing commands; the selected Capital.com account remains intact.

### J2 — Discover instruments and monitor markets
1. Search by name/symbol/epic.
2. Inspect instrument identity, mapping revision, precision, trading hours, capability and source.
3. Add to watchlist or open chart.
4. Inspect quote bid/offer, event/receive timestamps, delay and freshness.
5. If stale/gapped/unknown, show warning and disable actions that depend on fresh prices.

Acceptance: ambiguous symbols never silently map; unknown contract metadata prevents trade preview from becoming executable.

### J3 — Manual trade request
1. Select instrument and open trade ticket.
2. Enter side, order type, quantity, price constraints and desired protection.
3. Review account/environment, quote age, spread, estimated margin and risk preview.
4. Submit proposal with idempotency key.
5. Display risk evaluation and reservation separately.
6. Display dispatch and broker confirmation as distinct stages.
7. Show fills only from broker execution evidence and position only after reconciliation.

Acceptance: modified proposal invalidates prior approval; timeout becomes UNKNOWN and links to reconciliation status; no optimistic fill.

### J4 — Assisted approval
1. Open immutable proposal with exact payload digest.
2. Inspect thesis, evidence, sizing, risk, protection and expiry.
3. Approve the exact digest using deliberate confirmation/step-up where required.
4. Backend revalidates proposal, grant, quote and reservation at dispatch.

Acceptance: changed, expired or revoked proposal cannot use the previous approval.

### J5 — Autonomous fleet supervision
1. Review mission, strategy artifact digest, scope, allocation and grant expiry.
2. Inspect proposals, risk decisions, reservations and broker outcomes.
3. Suspend Airbase-originated new exposure when necessary.
4. Continue monitoring existing positions and reconciliation.
5. Resume only through authorized policy workflow.

Acceptance: UI suspension does not close/disable broker account or discard open-position monitoring.

### J6 — Manage an existing position

Use the canonical position ID/broker dealId, account mode, aggregate version and source watermark from AIR-TRD-POSITION-STATE-001. A close is a proposal/request until broker confirmation and reconciliation. Partial close is offered only when the selected broker/account/instrument capability explicitly supports it; Capital.com partial close is not documented and must not be assumed.
1. Open position from broker-reconciled portfolio.
2. Compare broker-confirmed quantity/protection with internal desired state and ITME recommendation.
3. Review proposed amend/reduce/close action and incremental risk.
4. Submit authorized command.
5. Show request, broker acknowledgement, execution and reconciled position separately.

Acceptance: close requested is not flat; partial close updates only after broker evidence.

### J7 — Investigate discrepancy or incident
1. Open alert and identify severity, scope, age and source.
2. Inspect evidence timeline and last-known broker/internal state.
3. View reconciliation diff and related orders/transactions.
4. Acknowledge or assign incident; acknowledgement does not resolve it.
5. Apply authorized operational action and verify post-action reconciliation.

Acceptance: unknown state remains visible until evidence resolves it; UI cannot manually mark a broker position flat.

### J8 — Research and validate a strategy
1. Select immutable dataset and instrument mapping revisions.
2. Configure strategy version, parameters, costs and simulation fidelity.
3. Run reproducible experiment and inspect metrics, drawdown, costs and robustness.
4. Compare out-of-sample and paper/DEMO evidence.
5. Request promotion; independent policy gates remain authoritative.

Acceptance: backtest environment cannot access LIVE broker endpoints or mutate accounts.

### J9 — Request LIVE activation
1. Open activation readiness page.
2. Inspect exact blockers, artifact/config digests, account identity, legal/eligibility evidence and risk limits.
3. Collect independent engineering/risk/compliance approvals.
4. Perform explicit human authorization with expiry and scope.
5. Display active authorization and revocation controls.

Acceptance: no UI action, model output or CI job can bypass missing gates; the LIVE broker account remains intact if authorization is denied/revoked.

## 3. Journey instrumentation

Record journey step events with pseudonymous actor/session ID, environment label, route, command correlation ID and result category. Do not record credentials, raw account identifiers, passwords, API tokens or sensitive free text. Instrument failures and abandonment without capturing form secrets.

## 4. Usability and safety tests

Task-test environment recognition, account mismatch, stale quote recognition, order pending/unknown interpretation, risk denial, approval invalidation, partial fill, protection discrepancy, emergency suspension, keyboard-only operation and screen-reader announcements. Measure task success, critical error rate, time-to-detect, time-to-recover and false-confidence incidents.
