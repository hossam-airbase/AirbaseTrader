# Airbase Trader Pro

A modular operating system for governed autonomous CFD trading operations.

Airbase coordinates market intelligence, strategy agents, deterministic risk, broker execution, active position management and auditable operations. Capital.com is the first planned broker adapter; all capabilities remain subject to broker and account verification.

**Maturity: foundation/specification.** No capability is implemented, tested or approved for live trading unless source code, tests, deployment evidence and a release record demonstrate that status.

## Start here
- [AI and engineering operating contract](agent.md)
- [Engineering documentation index](docs/README.md)
- [Whole-project completeness review](docs/PROJECT-COMPLETENESS-REVIEW.md)
- [Master engineering mandate](docs/MASTER-ENGINEERING-MANDATE.md)
- [System requirements](docs/requirements/SRS.md)
- [System architecture](docs/architecture/SAD.md)
- [C4 views](docs/architecture/C4.md)
- [Deployment and environment isolation](docs/architecture/DEPLOYMENT-AND-ENVIRONMENTS.md)
- [Architecture decisions](docs/architecture/ADRs.md)
- [Data and event contracts](docs/interfaces/EVENT-CONTRACTS.md)
- [Capital.com adapter](docs/broker/CAPITAL-COM.md)
- [Execution and risk/ITME](docs/trading/EXECUTION.md)
- [Portfolio accounting](docs/trading/PORTFOLIO-ACCOUNTING.md)
- [Frontend design system](docs/frontend/DESIGN-SYSTEM.md)
- [AI governance](docs/ai/AI-GOVERNANCE.md)
- [Threat model](docs/security/THREAT-MODEL.md)
- [Operations runbooks](docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md)
- [Release and real-capital gates](docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md)
- [Traceability and roadmap](docs/governance/TRACEABILITY.md) · [Roadmap](docs/roadmap/ROADMAP.md)

## Mandatory invariants
1. Airbase must never disable, delete, close or deactivate the operator's demo or live broker account. Trading permission is independently controllable.
2. Strategies and AI cannot bypass deterministic central risk authorization and atomic reservation.
3. Broker acknowledgement is not proof of execution. Unknown outcomes require reconciliation before retry.
4. Demo and live credentials, endpoints, state and permissions are isolated.
5. Real-money autonomy requires evidence-based release gates and explicit operator activation.
6. Never publish credentials, tokens, account identifiers or sensitive trading records.

The repository is public. The main branch is currently unprotected: branch protection and required checks are not technically enforced. Until repository administration permissions are available, use pull requests, independent review and exact-head CI as manual controls. A successful documentation workflow is not application or trading validation.

No repository license has yet been selected. Do not assume unrestricted reuse until a license is added.
