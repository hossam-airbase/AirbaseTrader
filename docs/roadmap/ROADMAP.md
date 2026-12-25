# Dependency-Driven Implementation Roadmap

**Document ID:** AIRBASE-ROADMAP-001  
**Version:** 1.0.0-proposed  
**Status:** In progress; schedule and exit gates depend on verified engineering evidence  
**Owner:** Engineering Program / System Architecture  
**Last reviewed:** 2026-12-24

Advance by evidence gates, not calendar optimism.

## M0 — Repository and architecture foundation
Scope: governance, SRS, SAD, C4, ADR, domain ownership, traceability, CI skeleton and secret scanning.  
Acceptance: docs links and diagrams validate; requirement IDs unique; no secrets; baseline reviewed.  
Exit: architecture baseline accepted.

## M1 — Engineering substrate
Depends on M0. Typed contracts, config, identity, audit/outbox, PostgreSQL migrations and local environment.  
Acceptance: reproducible build; migration/rollback tests; durable audit; identity and permission tests.

## M2 — Protected DEMO discovery and market data
Depends on M1 and official broker spec review. Implement demo adapter authentication, explicit operator-selected account discovery, read-only account/instrument snapshots, market stream/history, health and reconnect.
Acceptance: selected demo account is visibly identified; capability inventory is evidence-backed; stream gaps and stale snapshots are detected; demo account reconciliation is read-only and repeatable. No order-submission route is enabled in this milestone.

## M3 — OMS/EMS contracts and simulator-only lifecycle
Depends on M1/M2. Implement canonical order state machines, idempotency, ambiguous-submit handling, execution event ingestion and reconciliation against simulator fixtures. Broker adapter may expose only read-only DEMO operations.
Acceptance: timeout, duplicate, partial-fill, cancel-race and reconnect scenarios pass against deterministic broker simulators; broker/internal state converges. A deny-all execution authorization gate is mandatory. No broker order submission, exposure increase, or live endpoint access is permitted in M3.

## M4 — Deterministic risk authority and controlled DEMO execution
Depends on M1/M3. Implement policy engine, contract-aware sizing, atomic portfolio-wide reservation, limits, authorization expiry, emergency suspension and bounded risk-reducing workflows.
Acceptance: concurrency invariant and fail-closed tests pass; all strategy/AI bypass tests fail closed; broker min/step/max constraints are enforced from verified capability metadata; only after explicit risk sign-off may an operator-selected DEMO account enable order submission. LIVE trading authorization remains ungranted; the Capital.com LIVE account itself remains present and untouched.

## M5 — Strategy fleet and research parity
Depends on M1/M2/M4. SDK, sandbox, registry, lifecycle, intents, backtest/simulation.
Acceptance: deterministic fixtures, isolation tests, leakage checks and walk-forward pipeline.

## M6 — Intelligence and ITME
Depends on M2/M3/M4/M5. Features/regimes/opportunity, thesis tracking, management proposals and protection workflow.
Acceptance: replayable decisions, proposal expiry and broker capability verification.

## M7 — Workstation, Black Box and notifications
Depends on stable contracts M1–M6. Screen navigation, charting, workspace, timeline, alert and design system.
Acceptance: UI contract tests, stale-data UX, distinct signal/ack/fill alerts and operator review.

## M8 — AI governance
Depends on audit, identity, risk and stable read APIs. Agent/model registry, scoped tools, evaluation and drift.
Acceptance: no credentials; deny-by-default tools; reproducible audit; AI outage degrades safely.

## M9 — Production readiness
Depends on all prior gates. Security review, penetration test, load/fault tests, DR, legal/broker checks, demo soak and incident exercises.
Acceptance: every live gate has evidence, owner and sign-off; rollback and recovery tested.

## Mandatory live gates
Current Capital.com specification and account capabilities verified; regional/account eligibility and permissions confirmed; legal/regulatory review completed; separate live credential vault; risk and reconciliation tests pass; demo soak and realistic cost/slippage analysis; security, backup/restore, incident response and rollback pass; operator explicitly selects live account and enables live mode; no unresolved critical/high incident. DEMO execution authorization does not imply or enable LIVE execution.


## D0 — Documentation baseline, source review and compatibility closure
**Status:** IN PROGRESS — inventory baseline and initial NautilusTrader compatibility package created; full repository audit remains open.  
Scope: complete metadata/content review of every tracked documentation artifact; resolve DOC-001..DOC-007; pin final stable NautilusTrader 2.0.x after the current v2.0.0rc9 study; complete source-level call traces for all required components; approve canonical API/event/schema/state-machine ownership; reconcile Rust/Python architecture, OMS/EMS, Risk and Portfolio; complete broker evidence review; update C4/UML and traceability.  
Acceptance: every baseline file has an audited record; every contradiction is resolved or explicitly assigned; source claims cite pinned source paths/tests; compatibility deviations have executed differential tests; all new documents are indexed; links and documentation CI pass on final PR head.  
Exit: Architecture, Risk, OMS/EMS, Data, Broker, Security and Accounting owners approve the reconciled documentation baseline. Documentation approval does not constitute implementation or LIVE authorization.

## Documentation workstream deliverables
- [AIR-DOC-AUDIT-001](../audit/AIR-DOC-AUDIT-001-COMPLETE-DOCUMENTATION-AUDIT.md): recursive inventory and discrepancy register.
- [AIR-NT-RE-002](../research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md): pinned source-level review.
- [AIR-NT-COMPAT-001](../engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md): compatibility matrix and differential conformance.
- [AIR-DB-001](../data/AIR-DB-001-UNIFIED-TRADING-DATABASE-AND-FINANCIAL-LEDGER.md): integrated entity and financial-ledger semantics.
- [AIR-TEST-002](../quality/AIR-TEST-002-ENGINE-CONFORMANCE-AND-DIFFERENTIAL-TESTING.md): test layers and measurable acceptance criteria.

The M0–M9 execution milestones remain product delivery gates. D0 is a documentation/architecture governance workstream and must not be interpreted as a change to broker account lifecycle or as a restriction on legitimate DEMO/LIVE trading once the applicable independent authorization and release gates are satisfied.
