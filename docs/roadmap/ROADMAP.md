# Dependency-Driven Implementation Roadmap

Advance by evidence gates, not calendar optimism.

## M0 — Repository and architecture foundation
Scope: governance, SRS, SAD, C4, ADR, domain ownership, traceability, CI skeleton and secret scanning.  
Acceptance: docs links and diagrams validate; requirement IDs unique; no secrets; baseline reviewed.  
Exit: architecture baseline accepted.

## M1 — Engineering substrate
Depends on M0. Typed contracts, config, identity, audit/outbox, PostgreSQL migrations and local environment.  
Acceptance: reproducible build; migration/rollback tests; durable audit; identity and permission tests.

## M2 — Demo broker connectivity and market data
Depends on M1 and official broker spec review. Demo adapter, account discovery, instrument catalog, market stream/history, health/reconnect.  
Acceptance: explicit demo account; capability inventory; stream gap detection; demo soak and reconciliation.

## M3 — OMS/EMS and position truth
Depends on M2. Canonical order states, idempotency, unknown-submit workflow, confirmations, fills and reconciliation.  
Acceptance: timeout, duplicate, partial-fill, cancel-race simulations; broker/internal state converges.

## M4 — Risk authority and capital defense
Depends on M1/M3. Policy engine, sizing, atomic reservation, limits and emergency suspension.  
Acceptance: concurrency proof, fail-closed tests, no direct strategy/AI execution.

## M5 — Strategy fleet and research parity
Depends on M1/M2/M4. SDK, sandbox, registry, lifecycle, intents, backtest/simulation.  
Acceptance: deterministic fixtures, isolation tests, leakage checks and walk-forward pipeline.

## M6 — Intelligence and ITME
Depends on M2/M3/M4/M5. Features/regimes/opportunity, thesis tracking, management proposals and protection workflow.  
Acceptance: replayable decisions, out-of-sample evaluation, proposal expiry and broker capability verification.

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
Current Capital.com specification and account capabilities verified; regional/account eligibility and permissions confirmed; legal/regulatory review completed; separate live credential vault; risk and reconciliation tests pass; demo soak and realistic cost/slippage analysis; security, backup/restore, incident response and rollback pass; operator explicitly selects live account and enables live mode; no unresolved critical/high incident.
