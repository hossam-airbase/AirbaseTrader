# Release Governance and Real-Capital Authorization

**Document ID:** AIRBASE-OPS-RELEASE-001  
**Version:** 1.0.1-proposed  
**Status:** Mandatory proposed release-control specification; does not authorize LIVE trading  
**Owner:** Release Engineering / Risk / Security / Operations  
**Last reviewed:** 2026-12-24

**Status:** Mandatory release-control specification. This document does not authorize LIVE trading.

## 1. Release state model

DRAFT → BUILT → VERIFIED → INTEGRATION_TESTED → DEMO_VALIDATED → SECURITY_REVIEWED → RISK_APPROVED → OPERATIONS_READY → RELEASE_CANDIDATE → PRODUCTION_APPROVED → OPERATOR_ACTIVATED.

Each transition requires immutable evidence for exact artifact digest, source commit, configuration, schemas, broker capability set and environment. Later code/config changes invalidate affected evidence and require revalidation.

## 2. Non-bypassable conditions

- LIVE credentials are absent from development, CI, research, simulation and DEMO.
- No model, strategy, agent, UI or deployment workflow can activate LIVE.
- Risk authorization and atomic reservation are enforced in the execution path.
- Airbase never disables, deletes, closes or deactivates broker accounts. Airbase may suspend its own trading permission.
- Unknown account/order/position state blocks new exposure.
- Rollback cannot destroy broker accounts, financial history or audit evidence.
- Emergency suspension and broker-account lifecycle are separate control planes.

## 3. Release evidence package

The OMS/EMS lifecycle evidence must reference [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md) and its mandatory transition/failure test IDs. Broker-specific state claims must carry official specification revision and controlled DEMO evidence.

1. Source commit, signed artifact digest and reproducible build provenance.
2. SBOM, dependency/license inventory, vulnerability disposition and secret-scan report.
3. Requirement-to-test traceability and accepted ADR list.
4. Unit, property, contract, integration, E2E, fault and performance reports.
5. Risk concurrency proof, sizing golden fixtures and negative bypass tests.
6. OMS/EMS state-machine, ambiguous-submit and reconciliation evidence.
7. Broker capability registry with official spec revision, account/region/instrument scope and DEMO tests.
8. DEMO soak with realistic spread, financing, fees, slippage, gaps, rejects and outages.
9. Backup/restore, audit-integrity and incident-exercise evidence.
10. Security threat review and independent penetration/architecture review.
11. Legal, regulatory, tax, privacy and broker eligibility review for operator jurisdiction/account.
12. Operator manual, runbooks, monitoring dashboards, on-call ownership and rollback plan.
13. Independent engineering, risk, security and operations approvals.
14. Explicit operator authorization for exact LIVE account/environment and release version.

## 4. Release gates

| Gate | Scope | Pass criteria | Not sufficient |
|---|---|---|---|
| G0 Foundation | Requirements, ADRs, CI and repo controls | Protected main, review policy, deterministic build | Markdown link check |
| G1 Engine | Types, event loop, clock, replay | Determinism, state/property tests and benchmark | Compiles once |
| G2 Data | Market/instrument ingestion | Provenance, freshness, gaps and precision | Chart renders |
| G3 Persistence | Ledger, outbox and audit | Crash/replay/restore and tamper evidence | Database accepts writes |
| G4 Risk | Central authorization/reservation | Atomic concurrency, fail-closed and bypass tests | Backtest risk metrics |
| G5 Broker DEMO read | Protected account/instrument discovery | Correct operator-selected demo account and verified capabilities | API authentication alone |
| G6 Simulator execution | OMS/EMS and fault simulation | Partial fill, ambiguous submit, cancel race and reconciliation | Mock happy path |
| G7 DEMO execution | Controlled demo mutations | Explicit approval, soak and reconciliation | One successful demo order |
| G8 Fleet and ITME | Strategy sandbox and position lifecycle | Replayable management, isolation and cost-aware validation | Signal accuracy |
| G9 Workstation/AI | Operator UX and AI governance | Accessibility, permission enforcement and safe degradation | Visual prototype |
| G10 Production readiness | Security, legal, operations and risk | Complete evidence package and independent sign-offs | Profitability claim |
| G11 LIVE activation | Exact account and release | Explicit operator action after G10; staged limits | Automatic promotion or AI recommendation |

## 5. Staged LIVE activation

Only after G10, activation is a separate attributable operator action bound to exact broker/account reference, LIVE environment, instruments/strategies, risk-policy version, order/strategy/portfolio caps, daily loss/drawdown thresholds, sessions/event restrictions, software/configuration digest, activation time/expiry and approving identities.

Start with restricted scope. Expand only after measured evidence and renewed approval. Strategy, model, broker capability, risk policy, account or infrastructure changes trigger impact review and possible reauthorization.

## 6. Stop and rollback

On breach, stale state, reconciliation drift, audit failure, unauthorized access or unsafe deployment: suspend new Airbase exposure; preserve account existence and visibility; reconcile orders/positions; execute only approved risk-reducing actions; retain evidence; restore last known-good artifact/config; require explicit approval before resumption.

## 7. Jurisdiction and broker verification

CFD eligibility, leverage, margin, investor classification, marketing, tax, reporting and automated trading permissions vary by jurisdiction and account. Verify current broker terms and obtain qualified legal/compliance advice for the operator's circumstances. Generic API availability does not prove account eligibility.


## Operator-facing LIVE activation workflow

The workstation may expose a prominent **Request LIVE Activation** action, but it starts the preflight/approval workflow and does not directly enable trading. The complete workflow is specified in [Broker Testing, Deployment and Operational Readiness](../quality/BROKER-TESTING-DEPLOYMENT-SPEC.md) and [Command Center and Customizable Trading Workstation](../frontend/COMMAND-CENTER-AND-WORKSPACE-SPEC.md). A signed, expiring activation record must bind exact account, environment, artifact/configuration digest, risk policy, instrument/strategy scope, limits and approving identities. The account remains intact and accessible when Airbase permission is denied, suspended or expired.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.1-proposed | 2026-12-25 | Corrects a literal escaped-newline defect in the release-evidence section; no release gate or LIVE authorization semantics changed. |
