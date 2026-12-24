# Incident Response and Disaster Recovery Plan
**ID:** AIR-OPS-IR-004 | **Version:** 1.0.0-proposed | **Status:** Proposed; RTO/RPO TBD pending BIA

## Command roles
Incident Commander coordinates; Risk Owner controls Airbase exposure restrictions/resumption; Security Lead handles forensics/identity/secrets; Broker Operator handles broker contact/account evidence; SRE/Platform Lead restores services; Data/Audit Custodian verifies integrity; Compliance/Communications Owner assesses notification duties. Independent approvals remain mandatory.

## Severity
P0: unauthorized LIVE order/exposure, credential compromise, environment mismatch, risk bypass, audit tamper or inability to establish financial state. P1: Tier 0 degradation, reconciliation drift, worker escape, corruption or material access-control failure. P2: non-critical degradation with Tier 0 intact. P3: cosmetic/isolated defect. Severity reflects capital/control integrity and uncertainty, not availability alone.

## Response
1. Declare incident; appoint commander and secure channel.
2. Suspend Airbase exposure-increasing actions for affected scope; do not alter broker account existence/configuration.
3. Preserve logs, traces, command digests, approvals, policy versions, broker references, stream cursors, snapshots and audit checkpoints.
4. Revoke compromised Airbase sessions/grants and rotate secrets through approved procedures. Broker credential action is only by authorized account owner/operator under verified broker procedure.
5. Establish actual working orders, executions, transactions, positions and balances from broker evidence; unknown remains unknown.
6. Quarantine compromised workloads; preserve forensic copies.
7. Restore trusted services; replay outbox idempotently; reconcile all in-flight commands and broker state.
8. Validate security, risk, audit and position invariants; independent approval before resuming exposure.
9. Assess broker/customer/regulatory notification obligations with counsel and preserve notification evidence.
10. Postmortem with timeline, root cause, detection gaps and verified corrective actions.

## Evidence handling
Use UTC, incident ID, chain-of-custody log, source digest, acquisition identity, access log and integrity hash. Store evidence outside compromised production identity. Restrict export; redact secrets/PII in working copies; never overwrite originals.

## Recovery objectives
RTO/RPO are **TBD — not production-approved** until business-impact analysis approves values by service/data class. Define RPO for ledger, dispatch, reservations, audit, market data, config and analytics; RTO for Tier 0/1/2; maximum tolerable outage; degraded mode; replication lag; backup cadence/retention; key recovery; alternate-region dependencies and recovery order. Do not assume asynchronous replicas preserve accepted financial state.

## Recovery sequence
Declare DR and freeze exposure increases; validate site, identity, keys and trusted release; restore identity/policy, audit/ledger/outbox, risk/reservations, OMS/EMS, adapter/reconciliation, market data, APIs/UI, analytics/AI; verify WAL/transaction continuity, checksums, schema and hash checkpoints; replay idempotently; reverify operator-selected broker account/environment; reconcile orders, executions, transactions, positions, balances and protection; run smoke/auth/risk/OMS/audit tests; resume read-only first. Exposure resumes only after Risk, Security, Operations and operator approvals.

## Exercises
Exercise regional loss, corrupted backup, unavailable KMS, credential compromise, PITR, duplicate event replay, broker outage and stale replica. Record measured RTO/RPO, data loss, reconciliation differences, failed assumptions, owner and retest. Backup-job success is not proof of recoverability.
