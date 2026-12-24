# Operational Runbook Catalog and Service Operations
**ID:** AIR-OPS-RUN-003 | **Version:** 1.0.0-proposed | **Status:** Proposed; bind commands/thresholds to release

## Operating model
Every service publishes owner/on-call, tier, liveness/readiness, dependency health, build/config/schema digest, redacted logs, metrics/traces, queue age/retry/DLQ, saturation, shutdown and recovery behavior. Tier 0: Risk, reservations, OMS/EMS, broker adapter, reconciliation, ledger/audit. Tier 1: market data, IAM/policy, API, notifications, strategy orchestration. Tier 2: analytics, research, backtesting, AI and optional UI modules. Tier 0 write paths fail closed if integrity controls fail.

## Required runbook structure
ID/version, services, alert/symptom, severity, owner/commander, prerequisites, impact scope, safe containment, evidence, release-specific commands, expected output, rollback/recovery, reconciliation criteria, stop conditions, verification, escalation and closure. Destructive operations require environment guard and peer approval.

## Runbook index
| ID | Scenario | Initial safe action | Closure evidence |
|---|---|---|---|
| RB-001 | Broker REST/stream disconnect | mark stale; suspend new exposure in affected scope | snapshots/history, gap recovery, reconciled state |
| RB-002 | Ambiguous order submission | persist UNKNOWN, retain reservation, block duplicate | broker confirmation/order/execution reconciliation |
| RB-003 | Risk service unavailable | deny exposure increase | restored policy digest and reconciled reservations |
| RB-004 | Stale/corrupt market data | quarantine source/instrument | freshness/provenance and affected-decision review |
| RB-005 | Database/ledger outage | stop affected writes/exposure | restore, integrity, outbox replay and broker reconciliation |
| RB-006 | Audit sink unavailable | deny consequential actions requiring audit | durable audit restored and evidence gap disposition |
| RB-007 | Credential compromise | P0, suspend Airbase exposure, authorized secret rotation | access review and account/order/position reconciliation |
| RB-008 | Strategy/AI compromise | quarantine workload, revoke grants and egress | forensic review and trusted rebuild |
| RB-009 | Risk breach | suspend new exposure in affected scope | approved recovery and independent resumption |
| RB-010 | Unauthorized access | revoke session/grant, preserve evidence | root cause and access review |
| RB-011 | Queue/provider outage | bounded backpressure and critical-event priority | source events accounted for and DLQ disposition |
| RB-012 | Failed deployment/migration | stop promotion, preserve artifacts/state | compatible rollback/forward fix and reconciliation |
| RB-013 | Data corruption/audit tamper | isolate store and preserve checkpoint | verified restore/integrity proof |
| RB-014 | Notification channel failure | persistent inbox/alternate channel | end-to-end critical alert delivery |
| RB-015 | Disaster recovery | declare DR, freeze unsafe mutations | RTO/RPO evidence, integrity and broker reconciliation |

## Common incident sequence
DETECT → TRIAGE → DECLARE → CONTAIN → PRESERVE → RECONCILE → RECOVER → VERIFY → RESUME → POSTMORTEM. Record UTC timeline, release/config digest, environment/account/instrument scope, correlation IDs, broker references and decisions. Never record secrets or full sensitive account identifiers.

## Health signals
Track request success/latency, dependency spans, consumer lag, queue age, retry/DLQ, market freshness, risk decision latency, reservation violations, UNKNOWN age, reconciliation drift, audit checkpoint age, backup age, secret access anomalies, policy denials and resource saturation. Segment by service/environment; avoid high-cardinality labels.

## Operational readiness
Named owner/on-call, dashboard, actionable alerts, tested runbook, restore procedure, capacity envelope, SLO/error budget, dependency map, security review and evidence retention are required before Operational status. Placeholder commands and unmeasured thresholds are not executable procedures.
