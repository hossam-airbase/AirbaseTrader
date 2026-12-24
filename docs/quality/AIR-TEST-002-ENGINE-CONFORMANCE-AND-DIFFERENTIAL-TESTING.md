# AIR-TEST-002 — Engine Conformance and Differential Testing Specification

**Document ID:** AIR-TEST-002  
**Version:** 0.2.0-rc11-conformance  
**Status:** Proposed test specification; implementation and execution evidence pending  
**Owner:** Quality Engineering / Engine Architecture  
**Last reviewed:** 2026-12-24  
**Authority:** Defines engine conformance, safety, recovery and NautilusTrader differential verification. Test execution is recorded separately with exact commit, command, environment and artifacts.  
**Related:** `docs/quality/VALIDATION-STRATEGY.md`, `docs/engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md`, `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md`.

## 1. Purpose

Prove Airbase engine behavior against its own canonical contracts and, for the declared supported subset, compare normalized behavior with the pinned NautilusTrader reference. A differential match is not automatically correct: Airbase-specific Risk Authority, OMS/EMS boundaries, account preservation and immutable financial evidence remain normative even when the reference differs.

## 2. Evidence and test status vocabulary

- **Specified:** test and acceptance criteria documented.
- **Implemented:** test code exists at a reviewable commit.
- **Executed:** exact command ran in a named environment.
- **Passed / Failed / Blocked:** result supported by raw output/artifact.
- **Verified:** reviewer confirms test scope, oracle, fixtures and result.
- **Not run:** no execution evidence.

Never infer test success from CI workflow presence, static documentation checks or a source test path in a third-party repository.

Every result record includes test ID, requirement IDs, source commit, test commit, dependency lock digest, runtime/toolchain, OS/architecture, command, start/end time, exit status, fixture/data hashes, output artifact, reviewer and deviations.

## 3. Required test layers

| Layer | Scope | Mandatory techniques |
|---|---|---|
| Unit | Value objects, arithmetic, parsers, policy rules | Boundary tests, negative tests, exact decimal assertions |
| Contract | REST, event, broker, Python FFI, schema | Consumer/provider compatibility and schema evolution |
| Integration | DB, outbox/inbox, cache, engine modules, adapters | Ephemeral infrastructure, migrations, dedupe and ordering |
| Property-based | Financial arithmetic, order/position transitions, reconciliation | Generators, invariants, shrinking and retained regression seeds |
| Model/state-machine | OMS, EMS, Risk, Position, Component, TradingMode | Generated transition sequences and illegal-transition rejection |
| Deterministic replay | Event log, clock, strategy and simulator | Fixed data/config/seed/version and event-sequence hash |
| Differential | NautilusTrader mapped subset | Same normalized inputs, event traces, state snapshots and divergence reports |
| Broker DEMO | Capital.com supported capability subset | Official-spec mapping, actual DEMO account/instrument evidence and explicit approvals |
| Fault injection | Network, persistence, worker and broker failure | Crash points, delayed/duplicate/reordered events, timeout and partial outage |
| Concurrency | Risk reservation, OMS idempotency, projections | Linearizability/model checking, race detection and stress |
| Performance | Hot loop, data ingest, risk, OMS/EMS, FFI | p50/p95/p99/max, throughput, queue depth, CPU, memory and workload manifest |
| Security | IAM, secrets, agent tools, dependency chain | Deny-by-default, SAST, dependency/license scan, secret scan and penetration |
| Recovery / operations | Restore, replay, reconnect, reconciliation | RTO/RPO evidence, backup restore, runbook execution and controlled failover |

## 4. Financial and execution invariants

1. No exposure-increasing dispatch exists without an approved, committed risk reservation.
2. Total active reservations plus consumed exposure never exceed the configured portfolio/account limit under concurrent requests.
3. A broker timeout after possible write is UNKNOWN, never automatically treated as rejected or failed.
4. No blind retry for unresolved order mutation.
5. Confirmed filled quantity is derived from broker-confirmed execution facts and explicit corrections.
6. Partial fill, cancel race and amend race cannot create negative remaining quantity or impossible terminal transitions.
7. Duplicate broker facts are idempotent; conflicting duplicates create discrepancies.
8. Missing or incomplete broker position reports do not imply flat.
9. Stale snapshots cannot overwrite later execution facts.
10. Position and portfolio projections are rebuildable from immutable evidence and versioned calculation rules.
11. Ledger entries balance per currency and posted history is append-only.
12. DEMO and LIVE scopes cannot cross through IDs, caches, queues, database queries, credentials or worker configuration.
13. Strategies and AI agents cannot access broker mutation ports or credentials.
14. Emergency suspension blocks new Airbase exposure while preserving broker account existence/configuration and authorized position visibility/management.
15. No test fixture may be labeled broker-confirmed unless sourced from broker evidence.

## 5. Required scenario catalog

| Test family | Scenarios | Expected result |
|---|---|---|
| Order lifecycle | Market/limit/stop, TIF, reject, expire, partial/full fill | Valid canonical transitions; invalid transitions rejected |
| Cancellation | Cancel before ack, fill during cancel, cancel rejected, cancel timeout | Final state determined by broker facts; unknown remains explicit |
| Amendment | Amend before/after partial fill, amend rejected, amend timeout | Original terms and attempted terms both auditable |
| Submission ambiguity | Timeout before write, after write, after broker accept but before response | No blind resubmit; reconcile by order/history/execution |
| Execution correction | Duplicate fill, corrected price/qty, bust/void | Append correction/reversal; preserve original |
| Netting/hedging | Multiple same-side/opposite-side positions, partial closes | Correct account mode semantics and allocation |
| Protection | Stop attach/reject/replace/gap/partial fill | Active protection shown only on broker confirmation |
| Risk | Stale FX, missing margin, instrument step violation, drawdown breach | Fail closed for new exposure; reason codes persisted |
| Portfolio | Spread, slippage, fee, financing, conversion, margin and mark changes | Exact expected calculations and provenance |
| Reconciliation | External trade, unknown order, missing position, stale snapshot, incomplete history | Discrepancy taxonomy and safe readiness state |
| Strategy/AI | Expired intent, revoked permission, timeout, prompt injection, tool abuse | Deny or expire; no direct broker mutation |
| Recovery | Process crash at each write boundary, DB restore, reconnect | Durable state replayed and broker reconciled before exposure |
| Market data | Gap, duplicate, out-of-order, stale quote, clock skew | Quality state propagated; unsafe signal suppressed |
| Environment | DEMO/LIVE misconfiguration, wrong credential, cache key collision | Fail closed; no cross-environment data or command leakage |

## 6. NautilusTrader differential methodology

The reference revision and supported behavior are declared in AIR-NT-COMPAT-001. For each test:
- Run Airbase and NautilusTrader in isolated harnesses.
- Normalize input data, instrument precision, timestamps, environment, account model and supported order types.
- Record complete ordered command/event traces and state snapshots after every transition.
- Compare exact values for identifiers after normalization, decimal arithmetic, order states, filled/remaining quantity, position quantities, portfolio values and rejection categories.
- Apply only documented mapping transforms. No hidden rounding, event dropping or state collapsing is permitted.
- Report first divergence and downstream effects.
- Classify divergence as Airbase defect, reference difference, intentional Airbase extension, unsupported subset or insufficient evidence.
- Store fixtures and outputs with SHA-256 hashes and immutable run manifests.

## 7. Acceptance thresholds

| Area | Acceptance criterion |
|---|---|
| Risk safety | Zero oversubscription in all model-based and stress workloads; reservation invariant proven for declared concurrency envelope |
| Order correctness | Zero illegal state transitions accepted across generated scenario corpus |
| Idempotency | Duplicate commands/events produce no duplicate broker mutation or ledger posting |
| Recovery | All acknowledged internal facts recoverable under declared crash model; unknown external outcomes remain unresolved until reconciliation |
| Ledger | 100% per-currency debit/credit balance; no in-place mutation of posted history |
| Environment isolation | 100% of negative cross-environment tests denied |
| Agent isolation | 100% of forbidden broker mutation and credential access attempts denied |
| Deterministic replay | Identical canonical input manifest yields identical normalized event and projection hashes for deterministic model subset |
| Differential | Every mismatch classified; zero unexplained divergence in declared compatible subset |
| Performance | Meets approved workload-specific SLO with hardware, concurrency and sample size declared; no unmeasured HFT/nanosecond claim |
| Broker capability | Every enabled broker capability has current official-spec evidence and actual-account DEMO verification |
| Documentation | Requirement, contract, schema, state machine, test and evidence IDs trace bidirectionally |

Thresholds for latency, throughput, availability, RTO/RPO and broker reconciliation delay must be approved in workload-specific SLO/ADR documents. This specification does not invent a universal performance target.

## 8. Test data and oracle governance

Fixtures must be versioned and classified as synthetic, historical licensed, broker DEMO capture or broker LIVE evidence. Synthetic fixtures test deterministic logic only; they are never represented as actual market/broker observations. Expected-value oracles for money, FX, margin, financing and CFD contract valuation require independent quantitative/accounting review and broker-specific verification.

## 9. Execution report template

For every test run, record:

```yaml
test_run_id: <immutable-id>
test_id: <stable-test-id>
status: NOT_RUN
airbase_commit: <sha>
reference_engine:
  repository: https://github.com/nautechsystems/nautilus_trader
  release: v2.0.0rc11
  commit: 94490f6e9c61db83253c19a082f45c4ab1079772
environment: <OS/arch/runtime>
command: <exact-command>
started_at: <UTC>
finished_at: <UTC>
exit_code: null
fixture_manifest_sha256: <sha256>
artifact_uri: <immutable-artifact-reference>
reviewer: <identity>
deviations: []
```

## 10. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-conformance-baseline | 2026-12-24 | Defined test layers, invariants, scenario catalogue, differential methodology and measurable acceptance criteria. |


## RC11-specific differential requirements

The current compatibility baseline is NautilusTrader v2.0.0rc11 commit `94490f6e9c61db83253c19a082f45c4ab1079772`. Add these conformance cases to the existing test plan:

| Test ID | Scenario | Required assertion |
|---|---|---|
| NT-COMP-037 | Execution algorithm child order dispatch | Every spawned child is independently authorized by Airbase Risk Authority and enters OMS/EMS; local algorithm cancel is not broker confirmation. |
| NT-COMP-038 | TWAP schedule and restart | Parent quantity is conserved at instrument precision; failed child submit and timer stop/resume cannot lose or duplicate quantity. |
| NT-COMP-039 | Python execution-algorithm callbacks | Wrapper thread-affinity, exclusive access, callback exception and lifecycle re-entry failures cannot corrupt engine state. |
| NT-COMP-040 | Event-store durability and corruption | High watermark advances only after backend acknowledgement; backpressure halts safely; hash/sequence corruption is detected; replay has no broker side effects. |
| NT-COMP-041 | Reconciliation snapshot and netting replay | Replayed fills already covered by snapshots are not applied twice; synthetic reconciliation adjustments never become broker-confirmed execution facts. |

**Evidence limitation:** These are specification-level cases. NautilusTrader and Airbase test suites were not executed in this audit.

| 0.2.0-rc11-conformance | 2026-12-24 | Re-pins the differential test baseline to NautilusTrader v2.0.0rc11 and adds NT-COMP-037..041 source-verified cases. |
