# Logging, Monitoring, Backup and Recovery Specification
**Document ID:** AIRBASE-BE-OPS-001  
**Version:** 1.1.0-proposed  
**Status:** Operational design baseline; RPO/RTO and retention require decisions  
**Owner:** Site Reliability Engineering / Operations  
**Last reviewed:** 2026-12-24

## 1. Observability
Use OpenTelemetry-compatible structured logs, metrics and traces. Correlation propagates across HTTP/gRPC, outbox events, workers and adapter. Telemetry must not block execution. Telemetry outage does not excuse loss of durable financial audit; audit persistence is separate.
Health endpoints: /health/live, /health/ready, /health/dependencies, /health/version. Version reports commit, artifact/config digest, schema versions, environment and workload identity; no secrets. Readiness reflects safe workload acceptance, not process liveness.

## 2. Logging contract
JSON fields: timestamp, level, service, version, environment, trace_id, span_id, correlation_id, causation_id, event_id, aggregate_type/id, operation, result, error_code, duration_ms, evidence_ref.
Never log access tokens, passwords, API keys, secret values, cookies, full account identifiers, payment credentials or unnecessary personal data. Redact before serialization. Separate operational logs from immutable Black Box evidence. Keep metric cardinality bounded.
Audit security-sensitive access, policy/config changes, authorization denials, order lifecycle, broker connectivity, reconciliation and emergency actions.

## 3. Metrics and alerts
Required metrics: API request rate/errors/duration/auth failures; risk decisions/denials/reservation age/invariant violations; OMS states/dispatch latency/SUBMISSION_UNKNOWN age; adapter session/quota/429/heartbeat/reconnect/sequence gaps; reconciliation drift/convergence; outbox age/consumer lag/retries/DLQ/dedupe; audit append/checkpoint/integrity/spool; DB connections/locks/replication/disk/backup; worker restarts/resources/quarantine; notification delivery/inbox backlog.
Alert on missing authorization, reservation invariant breach, stale broker/account state during exposure request, unknown submit, unresolved reconciliation, audit failure, environment mismatch, secret anomaly, critical DLQ and backup/replication failure.

## 4. Trace model
Root spans: operator command, strategy intent, risk evaluation, OMS dispatch, broker request, reconciliation and mission replay. Attributes include environment, broker, instrument ID, strategy version, mission ID, order ID and decision ID. Never include secrets/full account identifiers. Preserve trace context across event hops.

## 5. Backup architecture
PostgreSQL: encrypted base backups and continuous WAL/PITR where supported. Audit/evidence: versioned immutable object replication and signed manifests. Strategy/config artifacts: content-addressed immutable objects and signed provenance. Event transport: durable retention; outbox remains authority for unpublished events. Secrets: provider-native recovery, never plaintext export into app backups. Infrastructure/config: version-controlled manifests and encrypted state.
At least one recovery copy isolated from ordinary production credentials/admin privileges. Encrypt in transit/at rest; audit restore access.

## 6. RPO/RTO
Do not invent numeric RPO/RTO before topology, storage tier and business impact analysis. Assign each data class target RPO/RTO, consistency point, backup mechanism, restore owner, dependency order, validation query, retention and last drill. Risk/OMS/audit stricter than rebuildable analytics/cache. Cache can be rebuilt. Database restore alone never proves current exposure.

## 7. Recovery procedures
### Database restore
1. Declare incident and restrict new Airbase exposure for affected scopes.
2. Preserve volumes/logs and recovery point.
3. Provision isolated recovery environment; verify image/config provenance.
4. Restore backup and WAL to approved point.
5. Validate schema, references, ledger balance, outbox and audit checkpoints.
6. Replay events with dedupe; never replay broker side effects.
7. Reconnect adapter read-only.
8. Fetch current broker orders, executions, transactions, positions and account snapshot.
9. Reconcile restored state; classify discrepancies.
10. Re-enable exposure only after independent approval and safety preflight.

### Event transport
Restore transport, inspect offsets/outbox age, resume consumers with inbox dedupe, quarantine poison events, reconcile aggregates. Never mark consumed before transaction commit. Replay of notification/analytics must not trigger orders. NautilusTrader RC11 event-store replay is state reconstruction only and skips live engine/client/trader startup; Airbase must complete broker snapshot/order/position reconciliation and Risk Authority readiness independently before new exposure.

### Audit integrity
Stop new exposure if mandatory evidence durability/integrity unavailable. Preserve copies, verify external signed checkpoints, identify missing ranges, reconstruct from independent evidence and record explicit gaps. Never rewrite or conceal gaps.

### Broker reconnect
Treat last-known state as stale. Fetch complete snapshots/history, deduplicate executions, compare projections and retain unknowns. No blind resubmit.

### Credential compromise
Revoke Airbase workload grant and rotate secret; restrict new exposure and preserve position monitoring. Do not disable/delete/close broker account. Reconcile after reauthentication.

## 8. Restore testing
Proposed quarterly minimum and after material topology change: isolated DB restore, constraints and ledger balance, event hash checks, outbox duplicate replay, audit object restore, projection rebuild, DEMO read-only reconciliation, measured RPO/RTO and documented gaps. A green backup job alone is not restore evidence.

## 9. Runbooks
Every critical alert links owner, severity, diagnosis, containment, evidence preservation, safe recovery, escalation and closure checklist. Postmortem records impact, timeline, root cause, contributing conditions, detection gap, corrective actions and verification. Destructive commands require environment guard and peer approval.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds explicit distinction between event-store replay and broker-connected recovery readiness. |
