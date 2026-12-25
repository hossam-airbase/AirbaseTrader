# Repository-Wide Engineering Completeness Review

**Document ID:** AIRBASE-GOV-COMPLETE-001  
**Version:** 1.1.0-proposed  
**Status:** Assessment in progress; not an implementation or production-readiness certificate  
**Owner:** Engineering Governance / System Architecture  
**Last reviewed:** 2026-12-24

**Baseline:** 4e4a14ea9b727a4e851e19b53986141bac243ac6  
**Date:** 2026-12-24  
**Disposition:** Broad, coherent specification baseline; not an implemented or production-approved trading system.

## Executive assessment

The repository establishes the seven-domain operating model, trade lifecycle, deterministic central risk, broker-neutral execution, ITME, AI contributor controls, workstation UX, research methodology and release gates. The merged agent.md now provides repository-wide contributor instructions.

The review found that the documentation was strong in domain architecture and trading safety but had material gaps in deployable topology, threat analysis, AI runtime enforcement, portfolio accounting, operational runbooks and real-capital release governance. This change adds those missing cross-cutting specifications and makes them discoverable from the root README and documentation index.

## Repository inventory

Reviewed repository-level governance and automation (README, CONTRIBUTING, SECURITY, agent instructions, Copilot instructions, issue/PR templates, documentation workflow and integrity script), plus the documentation families for product, requirements, architecture, engine, research, markets, data, APIs/events, broker, execution/risk, frontend, quality, security, provenance, traceability and roadmap.

The repository's initial audit baseline contains 136 Markdown files; the current documentation branch contains 142 Markdown files after six new engineering specifications. AIR-DOC-AUDIT-001 records the inventory and per-document review state. The P0/P1/P2 first-pass reviews have been dispositioned; full line-by-line semantic review, approvals and implementation evidence remain open. The repository currently contains specifications and governance artifacts. It does not contain a deployable trading application, executable engine, broker integration, production database migrations, working workstation, strategy fleet or live execution implementation. The docs workflow checks required files and local Markdown links; it is not an application test suite.

## Lifecycle coverage matrix

| Lifecycle domain | Existing baseline | Assessment | Evidence still required |
|---|---|---|---|
| Mission, scope and requirements | Product charter, master mandate, SRS | Strong | Owner-approved requirements baseline |
| Domain and system architecture | SAD, C4, ADRs, component/domain model | Strong design | Implemented module boundaries and conformance tests |
| Engine and replay | Engine, clock/replay, SDK parity specs | Good | Executable Rust workspace, state machines, deterministic tests |
| Market data and instruments | Instrument model, catalog, broker capability matrix | Good | Ingestion implementation, real account inventory and quality evidence |
| Quant research | Reference-engine research, validation and simulation | Good methodology | Reproducible experiment runner, datasets and cost models |
| Portfolio accounting | Previously spread across schema and risk docs | Gap addressed here | Golden accounting and broker reconciliation fixtures |
| Risk and capital reservation | SRS, risk/ITME, schema | Strong safety intent | Atomic implementation, concurrency proof and bypass tests |
| OMS/EMS and broker adapter | Execution, API/event contracts, broker docs | Strong design | Contract tests, fault injection and DEMO evidence |
| AI agents | agent.md and component architecture | Runtime controls incomplete | Gateway, grants, model registry, evaluations and audit |
| Workstation UX | UI architecture and design system | Good interaction baseline | Implemented flows, device/accessibility/visual tests |
| Deployment and environments | C4 and technology notes | Gap addressed here | Actual topology, network tests and recovery exercises |
| Security | Security policy and supply-chain controls | Threat analysis gap addressed here | Threat tests and independent review |
| Operations and recovery | Telemetry requirements | Runbooks gap addressed here | Drills, owners, SLI baselines and recovery evidence |
| Release and LIVE authorization | Roadmap and validation gates | Detailed authorization gap addressed here | Independent sign-offs and exact release evidence |
| Repository governance | PR templates and docs CI | Material risk remains | Admin-configured branch protection and required checks |

## Cross-document consistency findings

1. The system status remains foundation/specification until source code, tests, integration and operational evidence exist.
2. Main is currently unprotected. CI workflows run but are not enforced as merge prerequisites.
3. The documentation workflow is intentionally narrow: required-document presence and local links only.
4. Numeric NFR targets are hypotheses, not measured SLOs.
5. Capital.com official documentation now verifies selected route/session/quota facts, including hedgingMode observation, dealId position GET/full DELETE, protection-only PUT and dealReference/affectedDeals confirmation. Selected account values, instrument eligibility, protection behavior, hedge isolation and DEMO execution/reconciliation remain VERIFY_AGAINST_BROKER_SPEC; partial close is not documented and must not be assumed.
6. Reference-engine analysis does not imply code reuse, dependency adoption or legal clearance.
7. The UI documents describe intended behavior, not an implemented terminal.
8. The public repository has no selected license; public visibility does not grant unrestricted reuse.
9. No document merge authorizes real-money trading or broker-account lifecycle changes.

## Ordered engineering work packages

| ID | Work package | Exit evidence | Dependency |
|---|---|---|---|
| GOV-01 | Protect main and enforce review/CI | Active ruleset, required check, independent review and enforcement test | Repository admin permissions |
| ENG-01 | Buildable workspace | Pinned Rust/Python/TypeScript toolchains and reproducible builds | Accepted contracts |
| ENG-02 | Domain model, clock, event loop and state machines | Unit/property tests and replay digest parity | ENG-01 |
| DATA-01 | Instrument catalog and market ingestion | Provenance, freshness, gap, precision and contract tests | ENG-01/02 |
| PERS-01 | Persistence, outbox/inbox and audit | Crash, idempotency, restore and tamper-evidence tests | ENG-02 |
| RISK-01 | Central risk and atomic reservation | Concurrency invariant, stale-input fail-closed and bypass tests | PERS-01 |
| BROKER-01 | Protected read-only DEMO discovery | Current spec evidence and operator-selected account verification | DATA-01, security |
| EXEC-01 | Simulator OMS/EMS and reconciliation | Ambiguous-submit, partial-fill, cancel-race and recovery tests | ENG-02, PERS-01 |
| BROKER-02 | Controlled DEMO mutation | Explicit approval, contract tests, reconciliation and soak | RISK-01, EXEC-01 |
| FLEET-01 | Sandboxed strategy lifecycle | Worker isolation, typed intents and SDK parity | RISK-01 |
| ITME-01 | Position lifecycle management | Replayable proposals, cost-aware tests and authorization | EXEC-01, RISK-01 |
| AI-01 | Governed AI gateway | Permission-denial, injection and safe-degradation tests | Security, audit, APIs |
| UI-01 | Responsive workstation | E2E, accessibility, visual and device tests | API contracts |
| OPS-01 | Deployment and operations | Backup/restore, runbooks, telemetry and incident exercises | Deployable services |
| LIVE-01 | Production authorization | Complete evidence package and independent approvals | All preceding work |

## Completion rule

A work package is complete only when implementation, interfaces, tests, security, telemetry, documentation, traceability, rollback and exact-commit evidence exist. Real-capital operation additionally requires verified broker/account eligibility, applicable legal/regulatory review, independent engineering/risk/security/operations approvals, DEMO soak, reconciliation proof, restore evidence and explicit operator activation. No AI or unattended pipeline may self-authorize LIVE.

## Conclusion

The project now has a more complete A-to-Z design baseline and a concrete implementation dependency chain. The next priority is executable engineering and enforcement—not more generic vision documents. Each milestone must close with evidence before downstream execution authority is enabled.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Updates inventory scope to 142 current Markdown files and records official-doc verified Capital.com facts versus DEMO-only evidence. |
