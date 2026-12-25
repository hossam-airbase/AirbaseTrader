# Black Box Trade Recorder and Mission Reconstruction Specification

**Document ID:** AIRBASE-AUD-BBX-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed engineering baseline  
**Owner:** Audit / Evidence Platform Engineering  
**Last reviewed:** 2026-12-24

## 1. Purpose and authority

Provide a durable, tamper-evident record of each trade's complete decision and execution lifecycle, from opportunity detection through final broker reconciliation and post-trade analysis. The Black Box is an evidence and reconstruction subsystem, not an execution authority or competing financial ledger.

Canonical authority remains separated: Market Data owns observed market events; Strategy/AI owns versioned proposals; Risk Authority owns authorization and reservations; OMS/EMS owns order lifecycle; broker reconciliation owns broker-confirmed state; Portfolio Accounting owns financial postings and P&L. Black Box correlates and preserves evidence from these authorities.

## 2. Non-negotiable invariants

1. Preserve observed facts, computed features, strategy decisions, AI recommendations, human approvals, risk decisions, OMS commands, broker acknowledgements, fills and accounting postings as distinct event classes.
2. Never infer execution from a signal, intent, approval, submit request or chart overlay. A fill requires broker-confirmed evidence or an explicitly provisional state.
3. Never overwrite historical evidence. Corrections are appended as linked correction/supersession events with actor, reason and source.
4. Every event carries stable event ID, trade correlation, causation/correlation IDs, schema version, event time, ingestion time, producer identity/version, source sequence where available and integrity metadata.
5. Preserve event-time and receive/ingest-time to expose latency, clock skew and late arrival.
6. Missing, delayed, contradictory or unreconciled evidence is explicit; never fabricate completeness.
7. Recorder capture must not block the execution critical path on report rendering. Mandatory authorization/order/fill evidence must be durably committed through transactional outbox/event-log semantics; if unavailable, Risk Authority fails closed for new exposure.
8. Redact secrets and minimize personal data. Never store passwords, API keys, session tokens or unrestricted broker credentials.
9. Retention, export and deletion follow approved legal/regulatory policy; integrity evidence and legal holds are not silently removed.
10. Broker account lifecycle/configuration is outside recorder control. Incident handling must never disable, delete, deactivate or close DEMO or LIVE accounts.

## 3. Trade and mission identity

Use a stable trade_case_id to correlate a logical trade across strategy intent, multiple orders, partial fills, position changes, reductions and closing orders. A mission_id groups a strategy run, portfolio objective or autonomous operation. Support one-to-many mappings where broker netting/aggregation requires it; Capital.com `GET /confirms/{dealReference}` returns `affectedDeals`, so persist every returned dealId and parent intent lineage. Netting/hedging allocation semantics still require selected-account DEMO verification; do not assume one order equals one position.

Aggregates/projections: TradeCase, MissionCase, DecisionEpisode, ExecutionEpisode and EvidenceManifest. IDs are globally unique and non-reusable. Account/environment identifiers are scoped references, never secrets.

## 4. Event envelope and taxonomy\n\nUse the canonical event envelope, event type and schema version in [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md). This document owns trade-case evidence families and reconstruction semantics; it does not define alternative transport event names.

Required envelope: event_id, event_type, schema_version, trade_case_id, optional mission_id, occurred_at, observed_at, recorded_at, producer, producer_version, environment, scoped account_ref, instrument_ref, correlation_id, causation_id, sequence, payload_hash, previous_hash or equivalent chain reference, classification, quality and trace_id.

Event families:
- **Market observation:** ticks/bars/order-book snapshots where licensed and available; spread, session state, source, timestamps, sequence/gap and quality.
- **Feature snapshot:** indicator values, algorithm/version, parameter hash, input window/watermark, warm-up and missing-data state.
- **Opportunity/thesis:** opportunity ID, strategy identity/version, artifact digest, configuration hash, original thesis, invalidation conditions, signal and alternatives.
- **Decision:** entry/hold/modify/reduce/exit, inputs, model/strategy versions, reason codes and rejected alternatives.
- **Risk:** policy version, evaluated exposure, limits, reservation ID, authorization/denial, reasons and expiry.
- **Human approval/intervention:** actor, authentication assurance, approved proposal hash, scope, reason, timestamp and outcome.
- **Order lifecycle:** intent, idempotency key, submit/modify/cancel request, OMS state, broker acknowledgement/reference, rejects and unknown outcomes.
- **Execution:** broker-confirmed fills, partial fills, price, quantity, fill time, fees/costs and source evidence.
- **Position/protection:** canonical AIR-EVT-POS-001..008 facts, reconciled position snapshots/deltas, broker dealId, source watermark, SL/TP/trailing changes, reductions and broker-confirmed outcomes. State semantics are owned by AIR-TRD-POSITION-STATE-001.
- **Accounting:** P&L/ledger posting references, currency, FX and cost methodology. Accounting ledger remains authoritative.
- **Operations:** warnings, errors, disconnect/reconnect, degraded state, risk intervention, strategy pause/quarantine and recovery.
- **Outcome:** final close/reconciliation, costs, realized P&L, exit rationale and completeness status.

Capture strategy configuration and model artifacts by immutable version/digest, not mutable display name. Preserve original thesis separately from subsequent explanations.

## 5. Capture and consistency architecture

Capture from authoritative producers through transactional outbox or durable event log. Mandatory authorization/order/fill events use durable at-least-once transport with idempotent consumers and sequence validation. High-rate market data may be sampled/windowed only if licensing permits and coverage, sampling policy, gaps and source pointers are retained. Derived analytics are asynchronous and reproducible.

Do not claim exactly-once delivery across broker/network boundaries. Deduplicate using producer event IDs/idempotency keys and reconcile broker references. Black Box never dispatches broker mutations.

If persistence is unavailable, Risk Authority rejects new exposure-increasing authorization when mandatory audit evidence cannot be durably committed. Existing positions continue under risk supervision. A bounded encrypted local spool is optional only with capacity, integrity, replay and recovery tests; exhaustion fails closed for new exposure and alerts operators.

## 6. Tamper evidence, durability and security

- Append-only event storage; restricted write identities; no ordinary update/delete path.
- Hash canonical payloads; chain events or Merkle-batch manifests. Periodically anchor signed manifest roots to an independently controlled store.
- KMS/HSM-managed signing keys with rotation and key-version metadata; no signing secrets in application configuration.
- Encrypt in transit/at rest; least privilege; separate ingestion, query, export and retention administration.
- Audit privileged reads, exports, retention changes, legal holds and key operations.
- Verify hashes, signatures, chain continuity, sequence gaps and manifest roots during reads, scrubs and exports.
- Tamper evidence detects alteration; it does not prove upstream truth. Preserve source identity and independent broker reconciliation.
- Define RPO/RTO, replication, immutable backups, restore tests and disaster-recovery drills.
- Retention, privacy, residency and market-data redistribution rules are jurisdiction- and license-dependent.

## 7. Reconstruction and replay

Build deterministic evidence graph/timeline ordered by event time with stable producer-sequence/recorded-time tie-breakers. Expose clock uncertainty and late-arriving events; allow event-time and ingestion-time ordering.

Users can reconstruct why a trade opened/held/modified/reduced/closed; inspect contemporaneous market/features; compare intended, acknowledged and filled quantity/price/cost; distinguish requested from broker-confirmed protection; identify strategy/config/model deviations; inspect failed/unknown/retried commands; replay captured events in an isolated deterministic simulator; and export reports with provenance, integrity verification and completeness.

Replay must not use future data, must pin algorithm/config versions and deterministic clock/order policy, and must preserve missing-data markers. Replay has no route to live broker adapters.

## 8. Execution, latency and cost reconciliation

Record requested, accepted, filled, remaining and reconciled quantities separately; requested/limit/stop price, broker-confirmed fill price, benchmark and timestamps; partial fills are first-class.

Costs include commission, spread/slippage methodology, financing, currency conversion and other evidenced charges. Avoid double-counting spread embedded in execution prices. Actual costs come from broker/accounting evidence; estimates remain labeled estimates.

Measure decision, risk evaluation, queue, submit-to-ack, ack-to-fill and fill-to-reconcile latency separately with clock source/uncertainty. P&L comes from canonical accounting ledger and reconciled broker statements, not a competing Black Box balance.

## 9. APIs and UX

Proposed read APIs: GET /blackbox/trades/{trade_case_id}; GET /blackbox/trades/{trade_case_id}/timeline; GET /blackbox/trades/{trade_case_id}/evidence; GET /blackbox/missions/{mission_id}/reconstruction; POST /blackbox/replay-sessions; GET /blackbox/reports/{report_id}. Mutations are limited to annotations, bookmarks and report jobs. No endpoint mutates orders, positions, risk limits or broker account configuration.

UI: chronological timeline, event-class filters, provenance panel, market-context chart, intended-vs-actual execution comparison, integrity/completeness detail, strategy-deviation view and report export. Unknown/incomplete states are explicit.

## 10. Failure handling and operations

| Failure | Required behavior |
|---|---|
| Outbox publish delayed | Retain durable outbox; expose lag; idempotent retry |
| Duplicate/out-of-order event | Deduplicate; sequence-check; preserve original timestamps |
| Missing broker acknowledgement | Mark UNKNOWN; reconcile before retry or declaring failure |
| Recorder unavailable | Fail closed for new exposure if mandatory evidence cannot be committed; continue position supervision |
| Hash/chain mismatch | Quarantine affected manifest, alert critical, preserve forensic copy |
| Market-data gap | Record gap/coverage; never fabricate replay continuity |
| Clock skew | Preserve source clocks and uncertainty |
| Export failure | Preserve job state and evidence manifest; retry safely |
| Key-service failure | Apply explicit signing policy; alert; never silently downgrade |
| Storage pressure | Alert, bounded spool, deny new exposure at mandatory durability boundary |

Monitor ingestion lag, event gaps/loss, duplicates, outbox depth, spool capacity, hash verification, manifest anchoring, reconciliation lag, storage growth, restore-test age, export jobs and query latency.

## 11. Acceptance evidence

Contract/schema-evolution tests for every producer; property tests for idempotency/order/deduplication/reconstruction; fault injection for crash, broker timeout, duplicate/out-of-order delivery, partition, spool exhaustion, clock skew and KMS outage; security tests for privilege separation, tampering, exports, redaction and account isolation; independent manifest verification and backup restore; golden fixtures for partial fills, modify/cancel races, trailing protection, reductions, rejects, unknown outcomes and reconciliation; deterministic replay parity; and measured SLOs for capture durability, latency, query and recovery before release.

## 12. Reverse-engineering evaluation

Evaluate targeted components:
- **NautilusTrader:** event store/message bus, order/fill event models, identifiers, clock/replay and portfolio projections; inspect persistence, sequencing, adapter truth, license and tests.
- **LEAN:** transaction/order events, algorithm state and backtest history; assess forensic provenance, live reconciliation, licensing and storage coupling.
- **Freqtrade:** trade persistence, order history, callbacks and backtest export; assess mutable DB semantics, granularity, crash recovery and exchange assumptions.
- **Hummingbot:** event logs, executor lifecycle, order/fill tracking and telemetry; assess durability, async ordering, connector semantics and operational burden.

Pin source commit; record SPDX/license, advisories/dependency scan, data-model mapping, failure semantics, tests, performance, storage/ops complexity and adaptation cost. Reference patterns do not authorize adoption; record decisions in ADRs.

## 13. Traceability

Canonical requirements: REQ-BBX-001 through REQ-BBX-014 in SRS. Related: REQ-AUD-*, REQ-EXE-*, REQ-REP-*, REQ-DEP-*, REQ-MOD-*, REQ-CHT-* and broker reconciliation, accounting, autonomous operations and incident-response specifications.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds canonical position event/identity mapping and Capital.com affectedDeals fan-out evidence. |
