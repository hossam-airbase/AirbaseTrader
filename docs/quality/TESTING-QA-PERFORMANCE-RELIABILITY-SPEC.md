# Testing, QA, Performance and Reliability Specification
**ID:** AIR-QA-ENG-003 | **Version:** 1.0.0-proposed | **Status:** Proposed; performance baselines not yet measured

## Quality evidence
Bind results to exact commit, artifact, configuration, schema, dataset, environment, tool versions and random seed. A green unit suite does not establish broker correctness, security, latency suitability or production readiness.

## Test layers
| Layer | Required coverage |
|---|---|
| Static | format, lint, types, SAST, secret, license, dependency, IaC, container scans |
| Unit | decimal math, state machines, policy, parsers |
| Property/model | idempotency, reservation bounds, accounting invariants, state transitions |
| Contract | OpenAPI/AsyncAPI/JSON Schema, broker wire fixtures |
| Component | outbox/inbox, DB transactions, migrations, cache isolation |
| Integration | IAM→Risk→OMS→Adapter, reconciliation, audit, notifications |
| E2E | account selection, approval, stale/unknown states, suspension |
| Fault | timeout, partial fill, 429, disconnect, DB failover, clock skew |
| Security | IDOR, privilege escalation, prompt injection, SSRF, egress and secret leakage |
| Performance | market fanout, risk decision, order command, reconciliation, streams |
| Soak | queue stability, reconnects, leaks, long-running DEMO read-only |
| Recovery | PITR, backup restore, replay, failover and broker reconciliation |

## Critical invariants
No broker mutation without valid authorization and atomic reservation. Duplicate commands cannot create duplicate exposure. UNKNOWN is not failure/absence; reconcile before retry. Broker acknowledgement ≠ fill; fill ≠ reconciled position; position ≠ ledger settlement. Partial fill/cancel races preserve every execution. DEMO/LIVE data/secrets/stores/caches never cross. Stale/unknown state blocks new exposure. Emergency suspension preserves broker account existence/configuration and position visibility. Audit is append-only. Strategy/AI has no broker egress, secrets or risk mutation.

## Benchmark protocol
Manifest includes hardware/VM, CPU/memory, OS/kernel, runtime/compiler, artifact/config digest, fixture, warmup, duration, concurrency, sample count, load shape, network topology, mode and measurement method. Report p50/p90/p95/p99/p99.9/max, throughput, errors, queue age, CPU, RSS, GC/allocator and dropped events. Separate internal processing from broker/provider/network latency.

Benchmark market ingest→normalization→fanout; signal→intent→risk→reservation; OMS acceptance→EMS dispatch (broker RTT separately); broker event→reconciliation→position projection; API/stream fanout; notification enqueue→channel attempt; cold start, replay and recovery.

No universal latency SLO is asserted before workload baseline. Establish SLOs from measured distributions and business criticality. Proposed regression investigation trigger: repeated statistically stable >10% p95 or p99 regression on equivalent hardware/config; a single noisy run is not a release decision.

## Latency/load/reliability methodology
Use monotonic clocks for durations and synchronized UTC for cross-service correlation. Decompose queue, serialization, scheduler, DB, policy, adapter and network spans. Test burst, steady, ramp, overload and recovery; measure tails/deadline misses, not averages. Use open-loop load where needed to avoid coordinated omission. Respect broker limits; broker tests use mocks/sandbox/DEMO under explicit approval.

Inject process kill at transaction boundaries; duplicate/reorder/drop events; partitions; DNS/TLS errors; slow/hung providers; 429/5xx; clock skew; DB failover; disk full; queue saturation; KMS outage; revoked grants; corrupt snapshot and lagging restore. Verify bounded resources, no blind retry, no lost financial evidence and deterministic recovery.

## Release dossier
Requirement traceability; test plan/reports; flaky test disposition; critical transition coverage; security scans; SBOM; benchmark distributions; fault/recovery reports; broker spec revision/fixtures; DEMO evidence; defects/risk acceptances; exact artifact digest. Coverage is diagnostic; invariant/state coverage matters more than aggregate line coverage. Critical defects block release; high defects need owner, mitigation, expiry and independent acceptance. Never claim pass without exact CI evidence.
