# Engineering Epics, Dependencies and Acceptance Gates

**Document ID:** AIRBASE-DELIVERY-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed delivery baseline  
**Owner:** Engineering Program / System Architecture  
**Last reviewed:** 2026-12-24  
**Purpose:** Turn the seven-domain architecture into an ordered, verifiable implementation backlog.

## 1. Delivery principles

- Build a modular core before extracting independently deployable services.
- Implement contracts and invariants before UI breadth or strategy count.
- Keep broker discovery read-only until identity, environment isolation, secrets and audit controls pass.
- DEMO execution is a gated capability, not a default.
- LIVE execution is unavailable until independent release approval and exact-evidence gates pass.
- Every epic produces code, tests, documentation, telemetry and a rollback/runbook artifact.
- A green CI run is necessary but not sufficient for financial correctness.

## 2. Dependency graph

```mermaid
flowchart TD
  E0[E0 Repository governance and reproducible workspace] --> E1[E1 Domain model and event kernel]
  E1 --> E2[E2 Persistence, audit and replay]
  E2 --> E3[E3 Identity, policy and secrets]
  E3 --> E4[E4 Risk authority and atomic reservation]
  E4 --> E5[E5 Read-only broker adapter and account discovery]
  E5 --> E6[E6 OMS/EMS and reconciliation]
  E6 --> E7[E7 Position projection and ITME]
  E4 --> E8[E8 Strategy SDK and isolated fleet]
  E8 --> E9[E9 Mission control and allocation]
  E7 --> E10[E10 Backtest/simulation/analytics]
  E9 --> E11[E11 Operator workstation and AI governance]
  E10 --> E12[E12 DEMO soak, security and recovery]
  E11 --> E12
  E12 --> E13[E13 Independent LIVE release gate]
```

## 3. Epics

### E0 — Repository governance and reproducible workspace
**Domains:** VI, VII  
**Deliverables:** pinned toolchains; deterministic builds; lint/type/test gates; dependency policy; CODEOWNERS/review policy; SBOM and provenance workflow; branch protection/ruleset evidence.  
**Acceptance:** clean checkout builds with documented commands; CI checks exact PR head; dependency changes produce license/security review; release artifacts map to source commit.  
**Blocked by:** none.

### E1 — Domain model and event kernel
**Domains:** I–VII  
**Deliverables:** canonical IDs/decimals/instruments; aggregate versioning; injected clock; event envelope; command validation; state machines; in-process modular message bus.  
**Acceptance:** deterministic replay fixture; invalid transitions rejected; schema compatibility tests; no floating-point money/quantity arithmetic in authoritative domain calculations.  
**Depends on:** E0.

### E2 — Persistence, audit and replay
**Domains:** VI, IV, V, VII  
**Deliverables:** transactional persistence; outbox/inbox; append-only audit; evidence references; correction/compensation records; backup/restore; replay CLI.  
**Acceptance:** crash between transaction and publish cannot lose committed event; duplicate delivery is idempotent; restore/replay yields explainable state; corrections preserve original facts.  
**Depends on:** E1.

### E3 — Identity, policy and secrets
**Domains:** I, V, VI  
**Deliverables:** human/service identities; RBAC/ABAC; environment scoping; deny-by-default tool gateway; secret vault; credential rotation; break-glass audit.  
**Acceptance:** strategy and AI identities cannot access secrets or broker network; DEMO/LIVE identities are isolated; policy grants expire and revoke.  
**Depends on:** E2.

### E4 — Risk authority and atomic reservation
**Domains:** V, I  
**Deliverables:** pre-trade risk API; sizing; portfolio exposure; drawdown; margin and concentration; risk reservation ledger; kill/circuit controls.  
**Acceptance:** concurrent stress tests never exceed configured budget; stale/missing inputs fail closed; risk denial cannot be bypassed; reservation expiry reconciles broker state.  
**Depends on:** E3.

### E5 — Read-only broker adapter and account discovery
**Domains:** IV, VI  
**Deliverables:** Capital.com discovery adapter using Airbase client-side read-only method/path allowlist; instrument/account capability records; read-only hedgingMode discovery; session lifecycle; rate-limit handling; normalized errors; audit. The API credential may be trading-capable; no broker read-only key is assumed.  
**Acceptance:** operator explicitly selects account; environment/account visible in every screen/log; no account lifecycle or account-preference mutation exposed; DEMO account and LIVE account remain untouched; capabilities marked official-doc verified or DEMO verified separately. Capital.com partial-close requests are rejected unless a supported route is documented; never fall back to full close.  
**Depends on:** E3; risk authority available for subsequent execution.

### E6 — OMS/EMS and reconciliation
**Domains:** IV, V  
**Deliverables:** canonical orders; authorization binding; idempotency; broker adapter write path; order state machine; fills; position reconciliation; external activity handling.  
**Acceptance:** ambiguous submit cannot duplicate; partial fills and cancel races pass; broker truth reconciles after reconnect; unsupported capability fails closed.  
**Depends on:** E4, E5.

### E7 — Position projection and ITME
**Domains:** V, IV, II, VII  
**Deliverables:** thesis contract; position context; management proposal; protection planner; partial/full exit; position journal; residual risk calculation.  
**Acceptance:** ITME cannot execute; all proposals expire and carry evidence; hard gates dominate scores; broker-confirmed flatness required; tests cover stop reject, gap and partial close.  
**Depends on:** E6.

### E8 — Strategy SDK and isolated fleet
**Domains:** III, II, V  
**Deliverables:** strategy contract; worker supervisor; signed artifact; sandbox/resource limits; TradeIntent Gateway; strategy lifecycle.  
**Acceptance:** worker has no broker credentials; intent schema/scope validation; crash and runaway rate quarantine; central position management unaffected.  
**Depends on:** E1, E4.

### E9 — Mission control and allocation
**Domains:** I, III, V  
**Deliverables:** mission state machine; fleet registry/orchestration; capital hierarchy; operator approval; mission termination procedure.  
**Acceptance:** no mission exceeds parent allocation; approval checks artifact/account/environment/policy; termination does not abandon positions or disable broker account.  
**Depends on:** E4, E8.

### E10 — Backtest, simulation and mission analysis
**Domains:** VII, II, IV, V  
**Deliverables:** deterministic historical replay; execution/cost models; walk-forward evaluation; attribution; data manifests; model/strategy evaluation.  
**Acceptance:** no lookahead; fees/spread/slippage/financing included; experiment reproducible by digest; backtest cannot access LIVE endpoints.  
**Depends on:** E1, E2, E7, E8 (shared strategy SDK and lifecycle contract must be identical across backtest, simulation and live).

### E11 — Workstation and AI governance
**Domains:** I, VI, VII  
**Deliverables:** Command Center, Mission Control, Fleet, Position, Risk, Execution and Incident views; AI registry/context/tool gateway/evaluation.  
**Acceptance:** account/environment/risk/protection status visible; UI distinguishes broker fact from estimate; AI cannot change risk, permissions or LIVE state; operator overrides audited.  
**Depends on:** E3, E7, E9, E10.

### E12 — DEMO soak, security and recovery
**Domains:** all  
**Deliverables:** controlled DEMO deployment; fault injection; incident runbooks; DR drill; penetration/dependency review; execution quality report.  
**Acceptance:** agreed soak duration and workload passed; zero unresolved critical/high findings; reconciliation and restore drills passed; all discrepancies resolved; operator approval recorded.  
**Depends on:** E6–E11.

### E13 — Independent LIVE release gate
**Domains:** all  
**Deliverables:** release dossier; independent review; account/environment confirmation; explicit human authorization; rollback and emergency procedures.  
**Acceptance:** all LIVE gates in RELEASE-AND-REAL-CAPITAL-GATES.md passed against exact commit, configuration, infrastructure and broker capability evidence. No AI or CI workflow may self-authorize LIVE.  
**Depends on:** E12.

## 4. Work item definition of done

Each implementation issue/PR must include:
- domain owner and epic ID;
- requirement IDs and traceability links;
- architecture/API/event/schema impact;
- threat and permission impact;
- deterministic unit/property/state-machine tests;
- integration/contract tests where boundaries change;
- fault-injection evidence for financial workflows;
- logs/metrics/traces and alert changes;
- migration, rollback and recovery procedure;
- exact commit and CI run evidence;
- docs and ADR updates.

## 5. Release status vocabulary

`Specified` means written requirements exist. `Implemented` means code exists. `Tested` means relevant tests passed. `Integrated` means components operate together. `Operational` means deployed with runbooks/monitoring and observed evidence. `Production-approved` requires independent approval and all release gates. Never collapse these statuses.

## 6. Initial execution order

1. Verify repository policy and CI on the exact PR head.
2. Complete E0 governance and workspace.
3. Build E1/E2 core, persistence and immutable replay.
4. Complete E3 identity, policy and secrets.
5. Complete E4 deterministic risk authority.
6. Deploy E5 read-only DEMO discovery and verify operator-selected account.
7. Complete E6 OMS/EMS and reconciliation.
8. Complete E7 ITME and position protection.
9. Complete E8/E9 strategy fleet and mission control.
10. Complete E10/E11 research, workstation and AI.
11. Complete E12 DEMO soak/security/recovery.
12. Only then assess E13 LIVE approval.


### E14 — Broker verification, deployment and paper trading
**Domains:** IV, V, VI  
**Deliverables:** versioned broker wire/canonical/OMS contracts; instrument mapping; REST/WebSocket/order state machines; paper-trading execution model; broker DEMO integration, reconciliation and fault-injection suites; environment config validation; signed release evidence.  
**Acceptance:** `CAP_ENV` is immutable and isolated; `CAP_ALLOW_TRADING` cannot bypass independent gates; unknown submissions reconcile before retry; instrument constraints are verified; DEMO integration and paper-trading results are separately labeled; no broker-account lifecycle operation is exposed.  
**Depends on:** E3, E4, E5 and E6; LIVE readiness remains blocked until E13.

### E15 — Command Center and customizable workstation
**Domains:** I, VI, VII  
**Deliverables:** global shell; 20 modules; responsive terminal; workspace/layout service; drag/resize/dock; saved and multi-monitor layouts; watchlists/favorites/chart templates/alerts/shortcuts; safe import/export; accessibility and E2E workflows.  
**Acceptance:** all modules distinguish broker facts from estimates and pending state; server-side authorization is enforced; account/environment/risk state cannot be hidden; workspace import cannot grant permissions or change account/risk settings; critical workflows pass accessibility and browser tests.  
**Depends on:** E3, E7, E9, E10, E11 read models and command contracts.


### E16 — Trading mode orchestration and authorization
**Domains:** I, III, IV, V, VI  
**Deliverables:** server-authoritative mode assignment and transition state machine; scoped autonomy grants; assisted proposal hash/approval; operator suspension/resume; intervention audit; policy APIs and UI read models.  
**Acceptance:** Manual, Assisted and Autonomous share Risk Authority/reservation/OMS/EMS; stale or modified assisted proposals cannot execute; autonomous grants are narrow, expiring and revocable; suspension wins defined dispatch races and blocks new exposure; account existence/configuration is never altered; fault-injection and replay evidence pass.  
**Depends on:** E1, E2, E3, E4, E6, E8 and E11. LIVE autonomy additionally depends on E12 and E13.

### E17 — Advanced charting, market analysis and analytics
**Domains:** II, IV, V, VI, VII  
**Deliverables:** canonical chart query/realtime APIs; bars and indicator/feature engine; multi-chart workstation; drawing/annotation/templates; strategy/order/fill/position overlays; replay integration; portfolio, drawdown, correlation and execution-quality analytics.  
**Acceptance:** indicators and analytics pass golden-vector/determinism/no-lookahead tests; chart overlays match reconciled OMS/ledger state; stale/gapped feeds are visible and block chart-originated exposure approvals; replay is isolated from live execution; performance is benchmarked under documented workload; custom indicators are sandboxed.  
**Depends on:** E1, E2, E5, E6, E7, E10, E11 and canonical market-data/portfolio read models.


### E18 — Black Box trade recorder and mission reconstruction
**Domains:** I, II, III, IV, V, VI, VII  
**Deliverables:** canonical event envelope and producer adapters; transactional outbox; append-only evidence store; integrity manifests/anchoring; trade/mission projections; reconstruction timeline; deterministic isolated replay; report/export service.  
**Acceptance:** every mandatory risk/order/fill/position/accounting event is traceable to source authority; partial fills and unknown outcomes reconstruct correctly; hash/manifest verification and restore drills pass; recorder outage fails closed for new exposure at mandatory audit boundary; replay cannot reach live broker adapters; P&L remains sourced from accounting ledger.  
**Depends on:** E1, E2, E3, E4, E5, E6, E7, E8, E10, E11 and E17.

### E19 — Intelligent notifications and audio alerting
**Domains:** I, III, IV, V, VI, VII  
**Deliverables:** canonical event adapters; notification policy engine; persistent inbox/delivery store; desktop/in-app fanout; semantic audio catalogue; preference/rule service; deep-link resolver; escalation and observability.  
**Acceptance:** signal/order/ack/fill/position semantics have distinct sounds and labels; P0 critical routing survives quiet hours and ordinary filters; deduplication preserves distinct fills/incidents; permission failures are visible; deep links enforce authorization; notification failure cannot affect execution or risk.  
**Depends on:** E1, E2, E4, E6, E8, E11, E16 and E18.



### E20 — Architecture conformance, deployment topology and NFR verification
**Domains:** I–VII  
**Deliverables:** implementation baseline conformance; maintained C4/component/deployment/network/data-flow diagrams; service dependency map; architecture review checklist; registered NFR-ARCH requirements; workload profiles and benchmark harnesses; SLO dashboards; trust-boundary and cross-environment negative tests; infrastructure and recovery ADRs.  
**Acceptance:** every critical component has a single state owner and forbidden responsibilities; every service boundary has a versioned contract; all trust boundaries have enforced network/IAM policies and negative tests; all NFRs map to tests and operational evidence; latency/throughput targets are measured under a versioned workload; RPO/RTO are approved only after topology selection; architecture diagrams match implementation; no unapproved upstream dependency or copied code is introduced.  
**Depends on:** E0–E4 for foundational authority and event semantics; E5–E12 for broker, strategy and operational evidence. E20 conformance is a prerequisite to E12 sign-off and E13 LIVE release approval.


### E21 — Backend contracts, persistence, security and recovery
**Domains:** I, III, IV, V, VI, VII  
**Deliverables:** service/module manifests; owner and dependency registry; schema migrations and data ownership; transactional outbox/inbox; OpenAPI 3.1 and protobuf contracts; WebSocket stream envelope/topic authorization/replay; broker-neutral adapter port and capability evidence; OIDC/RBAC/ABAC and secret references; immutable configuration registry; OpenTelemetry instrumentation; backup/restore automation and recovery runbooks.  
**Acceptance:** all critical services have authoritative ownership and tested health/readiness; no cross-context database writes; decimal and currency invariants are enforced; risk reservation and outbox commits are atomic; APIs enforce object/environment/account scope and idempotency; WebSocket sequence gaps can be recovered without trading side effects; only broker adapter has broker credentials/egress; ambiguous broker submit is reconciled before retry; secret scans pass; config activation is versioned and approved; restore drill verifies data integrity and reconciles broker state before exposure is re-enabled. Capital.com account lifecycle operations are absent.  
**Depends on:** E0–E4, E5–E7, E18 and E20. E21 must be accepted before DEMO execution soak and is a prerequisite to E12 operational sign-off and E13 LIVE release approval.


### E22 — Trading and quantitative engine contracts
**Domains:** II, III, IV, V, VII  
**Deliverables:** strategy SDK/sandbox; lifecycle state machine; signal/feature pipeline and lineage; canonical TradeIntent; OMS aggregate; EMS authorization/dispatch; position projection/protection truth; deterministic Risk Authority/atomic reservation; hierarchical allocation; ITM proposals; reproducible backtest; fidelity-labelled simulation; staged validation; ledger-based attribution; execution analytics; reference-engine decision records.  
**Acceptance:** strategy/AI workers cannot reach broker credentials/endpoints; SDK parity passes across backtest/simulation/runtime; feature/strategy outputs are deterministic and no-lookahead; intents are immutable and cannot route directly; concurrent reservations respect parent budgets; unknown broker outcomes reconcile before retry; positions are broker-reconciled and flatness confirmed; ITM is proposal-only; backtests are content-addressed and isolated from LIVE; simulation fidelity is explicit; promotion requires out-of-sample/robustness/cost/operational evidence and human approval; analytics reconcile to source facts; no broker account lifecycle operations exist.  
**Depends on:** E1, E2, E3, E4, E6, E7, E8, E9, E10, E18, E20 and E21. E22 is required before E12 DEMO soak acceptance and is a prerequisite to E13 LIVE release assessment. E22 does not itself authorize DEMO or LIVE trading.

### E23 — AI engineering platform, governance and audit

**Domains:** I, II, III, V, VI, VII  
**Deliverables:** AI system architecture; immutable agent manifests/lifecycle; isolated runtime and orchestrator; agent message schemas; provider/model registry and adapters; authenticated inference APIs; deny-by-default Tool Gateway and grant policy; context/retrieval/memory isolation; AI safety and incident controls; model evaluation/red-team/shadow/canary pipeline; append-only AI decision audit and reconstruction; provider privacy and cost governance.  
**Acceptance:** agents cannot access broker credentials, broker endpoints or trading write stores; every tool call is externally authorized and revocation checked at dispatch; child agents cannot inherit privileges; messages are scoped, expiring and replay-safe; provider/model/prompt/context versions are auditable; context ACLs are enforced before retrieval; stale broker state cannot be used as current truth; model outages do not impair risk/reconciliation/position monitoring; AI cannot mutate risk, grants, account lifecycle, LIVE activation or audit; evaluation gates and rollback are evidenced; audit reconstruction distinguishes model claims, tool results, human decisions and broker/accounting facts.  
**Depends on:** E1, E2, E3, E4, E7, E8, E10, E11, E18, E20, E21 and E22. E23 is required for AI-assisted operational capabilities; it does not authorize autonomous LIVE execution.


### E24 — Capital.com broker adapter hardening and release assurance

**Domains:** II, IV, V, VI, VII  
**Deliverables:** pinned Capital.com wire contract and sanitized fixtures; environment-bound authentication/session coordinator; platform-enforced read-only discovery; versioned instrument/capability registry; REST/WebSocket market-data adapter and backfill; OMS/EMS dispatch and unknown-outcome resolution; broker-reconciled position/protection projections; endpoint-scoped throttler; recovery controller; contract/fault/DEMO test suites; independent LIVE release dossier.  
**Acceptance:** DEMO/LIVE isolation passes negative tests; broker secrets are adapter-only; account identity is operator-selected and reverified; read-only phase emits zero mutation requests; every tradable instrument has verified risk-relevant metadata; streaming gaps are explicit and backfilled; order acknowledgements are not fills; unknown mutations reconcile before retry; positions and protection converge to broker evidence; rate-limit/recovery tests pass; no account lifecycle/preference/key-administration operation is exposed; LIVE remains denied without a signed, expiring, independently approved activation record and explicit human authorization.  
**Depends on:** E3, E4, E5, E6, E7, E12, E13, E18, E20, E21 and E22. E24 does not itself authorize DEMO mutations or LIVE activation.


### E25 — Frontend workstation, design system and operator experience

**Domains:** I, II, III, IV, V, VI, VII  
**Deliverables:** authenticated frontend shell and environment rail; domain route/module architecture; information architecture and J1–J9 journeys; screen-level query/command/permission/state contracts; reusable accessible component library; versioned semantic design tokens, color, typography and iconography; responsive workspace engine; state/cache/stream management; generated API clients; persistent command/evidence timelines; accessibility, visual, security and performance test suites.  
**Acceptance:** DEMO/LIVE and account identity remain visible; all financial facts carry authority/provenance/freshness; no optimistic fill/flat/protection state; all commands are idempotent and backend-authorized; timeout is UNKNOWN until resolved; caches/subscriptions cannot cross environment/account scopes; workspace imports cannot change permissions/risk/account/LIVE state; keyboard/screen-reader and WCAG 2.2 AA target checks pass; responsive layouts preserve critical controls; optional panel failure does not hide risk/order/position status; no broker credentials or direct broker calls exist in client; every screen passes route-state, contract, E2E and security tests.  
**Depends on:** E1, E2, E3, E4, E6, E7, E9, E10, E11, E16, E17, E18, E19, E20, E21, E22, E23 and E24 as applicable to each feature. Read-only operational shell may be delivered earlier; financial mutation UI is blocked until its backend contracts and gates are accepted. E25 does not authorize DEMO mutation or LIVE activation.


## E19 implementation clarification — notification engineering package

E19 is decomposed by the notification companion specifications under docs/operations. Its implementation work items must include canonical event adapters and source-authority validation; durable outbox/inbox processing; priority/severity policy; recipient and environment/account authorization; P0/P1 escalation; grouping that preserves distinct fills and incidents; versioned user/device/workspace preferences; semantic audio catalogue with asset provenance; accessible visual inbox; versioned REST/stream contracts; cursor replay; delivery retries/DLQ; and latency/backpressure/permission observability.

**Additional E19 acceptance gates:** REQ-NOT-013–026 pass schema, property, contract, authorization, replay, idempotency, preference-concurrency, accessibility and fault-injection tests. Acknowledgement never resolves the source incident. Provider acceptance is not human receipt. P0 critical routing survives quiet hours and ordinary filters. Notification code has no dependency path to broker command, risk mutation, account lifecycle or LIVE activation ports. E19 completion does not authorize DEMO mutation or LIVE activation.


### E26 — Security, Quality and Operations Assurance

**Domains:** I, III, VI, VII (cross-cutting)  
**Deliverables:** threat model and security control baseline; identity, MFA, RBAC/ABAC and approval policy; secret and broker-egress isolation; DEMO/LIVE environment separation; API, stream and object-level authorization; immutable audit and evidence retention; secure SDLC, SBOM and vulnerability disposition; service ownership, health/telemetry and incident runbooks; backup, restore, disaster recovery and reconciliation exercises; quality gates and operational readiness evidence.  
**Acceptance:** SEC-001–018 and OPSQA-001–016 map to owners, contracts, tests and retained evidence; privileged mutations are authenticated, authorized, idempotent and audited; approvals are immutable and digest-bound; unknown financial state blocks new exposure; broker credentials and network egress remain adapter-restricted; secrets are absent from logs, prompts and traces; event/audit evidence is append-only; service queues, retries, payloads and concurrency are bounded; restore/replay/reconciliation drills prove integrity; RTO/RPO and service objectives are approved only after business-impact and measured recovery analysis; legal/regulatory readiness is not asserted without jurisdictional review. Emergency suspension restricts Airbase-originated exposure while preserving Capital.com DEMO/LIVE account existence/configuration and existing-position visibility/reconciliation.  
**Depends on:** E0–E7, E12, E18, E20, E21 and E24 as applicable. E26 is a cross-cutting security and operational-readiness gate; it does not authorize DEMO mutations, LIVE activation or broker account lifecycle operations.

## E27 — Interactive Tool Guidance and Contextual Help

**Objective:** Deliver a secure, accessible, versioned Help and Guidance System across all significant workstation controls and operational workflows.

**Scope:** Stable help identities; hover/focus/touch tooltips; contextual descriptions; first-use guidance; resumable onboarding; safe tutorials; configuration/indicator explanations; risk warnings; consequence summaries; digest-bound action review; shortcut reference; contextual documentation links; permission-aware search; content governance; AI-safe retrieval; privacy-minimized telemetry.

**Dependencies:** E1–E7 for identity, domain and service contracts; E9–E11 for trading/risk/execution controls; E18–E20 for audit, notifications and operational readiness; E25 for frontend architecture; E26 for security and operational controls.

**Acceptance:** HELP-001–020 pass; all significant controls are inventoried; H3/H4 actions enforce server-side authorization and digest-bound review; help content is inert and cannot invoke commands; critical warnings survive Help-service outage; tutorials are read-only/sandbox by default; WCAG 2.2 AA evidence and content ownership are approved. E27 does not authorize broker mutation, LIVE activation or account lifecycle operations.


### E28 — Production software engineering standards and technology qualification

**Domains:** I–VII (cross-cutting)  
**Deliverables:** enforceable engineering standard; modularity/type/contract rules; secure SDLC and supply-chain controls; test and benchmark evidence framework; observability/reliability/runbook requirements; PR/release checklist; technology decision dossier; component-level reference-engine research records for NautilusTrader, LEAN, Freqtrade and Hummingbot.  
**Acceptance:** ENG-001–020 are mapped to owners, implementation PRs and tests; critical financial types/state machines and asynchronous boundaries have explicit contracts; exact-commit CI evidence is mandatory; SBOM/license/vulnerability/provenance review is retained; critical workflows pass deterministic, contract, integration, fault-injection and recovery tests; performance claims are reproducible; every production technology has an approved ADR and exit strategy; upstream patterns are adopted only after pinned-source, license, security, test and workload evaluation; account-preservation, risk-authority, environment-isolation and audit invariants remain intact.  
**Depends on:** E0, E1–E4, E12, E18, E20–E27 as applicable. E28 is a cross-cutting implementation and release gate; it does not itself authorize DEMO mutations, LIVE activation or broker account lifecycle operations.

**E28 implementation clarification:** Treat languages, frameworks, databases, caches, brokers, analytics stores and protocol technologies listed in the standards as candidates only. Each adoption must compare a simpler alternative and produce a reproducible workload dossier, security/license review, operating-cost assessment and ADR. No distributed service, Kafka-compatible cluster, Redis tier, ClickHouse deployment, C++ component or additional runtime is introduced solely because it is listed as an option.


### E29 — Performance, Latency, Throughput and Reliability Engineering

**Domains:** II, IV, V, VI, VII (cross-cutting)  
**Deliverables:** stage-level latency contracts; SLI/SLO registry; versioned workload profiles; reproducible benchmark harness and reports; queue/backpressure/resource policies; broker capability timing matrix; controlled-degradation and recovery tests; performance dashboards and regression gates; component-level performance research across NautilusTrader, LEAN, Freqtrade and Hummingbot.  
**Acceptance:** PERF-001–023 trace to owners, tests and retained evidence; internal and broker latency are reported separately; provisional targets are benchmarked on baseline, 3× burst and degraded workloads; critical events are durable and replayable; risk/OMS invariants hold under load; queue and worker resources are bounded; broker objectives are capability-verified; position reconciliation and safe-trading availability are observable; no HFT/ultra-low-latency guarantee is claimed without evidence; Capital.com DEMO/LIVE account existence/configuration is preserved in all test, failover and rollback paths.  
**Depends on:** E0–E8, E12, E18–E28 as applicable, including production engineering standards E28. E29 itself is not a prerequisite. E29 does not authorize DEMO mutations, LIVE activation or broker account lifecycle operations.

**E29 implementation clarification:** NFR-LAT-001/002 remain the initial risk/order internal budgets. PERF-SLO values are provisional stage budgets; percentiles are not additive. Broker round-trip, execution confirmation and market fill are external/capability-dependent and cannot be represented as Airbase internal latency.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Clarifies client-side read-only discovery, account preference immutability and broker capability gating. |
