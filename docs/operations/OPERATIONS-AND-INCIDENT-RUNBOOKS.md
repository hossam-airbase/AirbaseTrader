# Operations, Monitoring and Incident Runbooks

**Document ID:** AIRBASE-OPS-RUNBOOK-001  
**Version:** 1.0.1-proposed  
**Status:** Proposed procedures; release-specific commands, thresholds and owners must be bound before operational use  
**Owner:** Site Reliability Engineering / Operations  
**Last reviewed:** 2026-12-24

**Status:** Proposed procedures. Commands, thresholds and owners must be bound to the deployed release before operational use.

## 1. Service operating contract

Every service publishes liveness/readiness separately, dependency status, build/config digest, structured redacted logs, metrics, traces, queue age/retry/dead-letter metrics, graceful shutdown, recovery semantics, owner and runbook. Readiness fails when a dependency is unsafe for that service's responsibility. Broker outage must not erase local position/order visibility.

## 2. Core SLIs

| SLI | Measurement | Segmentation |
|---|---|---|
| API availability | Successful eligible requests / eligible requests | Internal vs broker-dependent |
| Market freshness | Age of last valid event | Source/instrument/environment |
| Event processing | Queue age and consumer lag | Event class/consumer |
| Risk service | Decision latency, denials, stale-state failures | Policy/reason |
| Reservation integrity | Capacity invariant violations | Account/portfolio |
| OMS/EMS | Dispatch, ack, unknown and fill transitions | Broker/environment/instrument |
| Reconciliation | Drift, incomplete runs and convergence | Account/scope |
| Audit durability | Commit latency, checkpoint age, restore result | Store/partition |
| UI health | Interaction latency, errors and stale states | Device/module |
| AI safety | Tool denials, schema failures and drift | Agent/model/tool |

Set SLO thresholds only after measured baselines and business-impact review. Separate Airbase latency from broker/network latency.

## 3. Incident lifecycle

DETECT → TRIAGE → DECLARE → CONTAIN → PRESERVE EVIDENCE → RECONCILE → RECOVER → VALIDATE → CLOSE → POSTMORTEM.

Incident commander coordinates; risk owner controls Airbase trading restrictions; broker operator handles broker contact; security owner preserves evidence and credential response. Record timeline, affected account/environment, instruments, order/decision IDs and dependencies. Never record secrets.

## 4. Broker disconnect or stream gap

1. Mark connection/data DEGRADED or STALE; stop new exposure for affected scope.
2. Preserve last-known account/order/position/sequence checkpoints and timestamps.
3. Do not assume orders or positions are absent.
4. Recover session and resubscribe using verified broker procedure.
5. Fetch complete snapshots/history for working orders, executions, transactions and positions.
6. Reconcile against OMS and position projections.
7. Resolve duplicates, gaps and external/manual activity without rewriting history.
8. Resume only after completeness/freshness criteria pass and policy/operator permits.

## 5. Ambiguous order submission

Follow the canonical OMS/EMS lifecycle and evidence requirements in [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md).

1. Set SUBMISSION_UNKNOWN; retain reservation and block duplicate dispatch.
2. Record request digest, attempt ID, timestamps and transport outcome.
3. Query confirmation, working orders, transaction history, executions and positions.
4. If found, attach broker reference and advance only from evidence.
5. If presence/absence cannot be established, remain RECONCILIATION_REQUIRED or MANUAL_REVIEW.
6. Only authoritative absence permits consideration of a new linked attempt with fresh risk evaluation/reservation.
7. Timeout or missing position alone never proves non-execution.

## 6. Risk breach or emergency suspension

1. Suspend Airbase exposure-increasing dispatch for affected scope.
2. Preserve broker account existence, visibility and credentials; never disable/delete/deactivate the account.
3. Pause/quarantine intent-producing workers while keeping monitoring/reconciliation active.
4. Reconcile working orders, fills, positions and margin.
5. Apply only pre-approved risk-reducing actions through OMS/EMS and verified capabilities.
6. If broker is unreachable, display last-known state and uncertainty; do not claim closure.
7. Require risk-owner and operator approval before resumption.

## 7. Stale or corrupted market data

Quarantine source/instrument; propagate stale state to strategies, ITME and risk; block new exposure; retain raw evidence; compare approved independent sources; correct through versioned data revision; replay affected decisions; document impacted orders. Never overwrite historical inputs silently.

## 8. Credential compromise or unauthorized access

Declare P0; suspend Airbase new exposure; preserve account existence and audit evidence; revoke/rotate compromised credentials through authorized broker/account-owner procedure; inspect access and order history; reconcile positions/orders; notify security and accountable operator; assess reporting obligations; restore with scoped secrets and independent approval.

## 9. Database or audit-store failure

Fail closed for new exposure if risk reservation, OMS persistence or audit durability is unavailable. Restore from tested backup; verify transaction log and hash checkpoints; replay outbox/inbox idempotently; reconcile broker state before resuming. Never reconstruct financial truth from cache alone.

## 10. Failed deployment or migration

Stop promotion; preserve artifacts/logs; assess schema compatibility; roll back application only when backward-compatible, otherwise use tested compensation. Keep execution suspended if state consistency is uncertain. Verify risk, OMS, audit and reconciliation invariants before resuming.

## 11. Recovery exercises

Before production, test broker disconnect, ambiguous submit, partial fill/cancel race, risk service loss, database outage, audit restore, stale market data, secret compromise, strategy sandbox escape and failed deployment. Record injected fault, expected invariant, recovery evidence, residual risk and approver. Repeat after material architecture changes and on approved cadence.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.1-proposed | 2026-12-25 | Corrects a literal escaped-newline defect in the ambiguous-submission section; no operational procedure or command authority changed. |
