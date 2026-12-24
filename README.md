# Airbase Trader Pro

A modular operating system for governed autonomous CFD trading operations.

Airbase coordinates market intelligence, strategy agents, deterministic risk, broker execution, active position management and auditable operations. Capital.com is the first planned broker adapter; all capabilities remain subject to broker and account verification.

**Maturity: foundation/specification.** No capability is implemented, tested or approved for live trading unless source code, tests, deployment evidence and a release record demonstrate that status.

## Start here
- [Documentation index](docs/README.md)
- [System Requirements Specification](docs/requirements/SRS.md)
- [System Architecture Description](docs/architecture/SAD.md)
- [C4 architecture views](docs/architecture/C4.md)
- [Domain responsibility model](docs/architecture/DOMAIN-MODEL.md)
- [Architecture decisions](docs/architecture/ADRs.md)
- [Technology evaluation](docs/architecture/TECHNOLOGY.md)
- [Data architecture](docs/data/DATA-ARCHITECTURE.md)
- [Event contracts](docs/interfaces/EVENT-CONTRACTS.md)
- [Capital.com adapter](docs/broker/CAPITAL-COM.md)
- [Execution specification](docs/trading/EXECUTION.md)
- [Risk and ITME](docs/trading/RISK-ITME.md)
- [UI architecture](docs/frontend/UI-ARCHITECTURE.md)
- [Traceability](docs/governance/TRACEABILITY.md)
- [Roadmap](docs/roadmap/ROADMAP.md)
- [Contribution guide](CONTRIBUTING.md)

## Mandatory invariants
1. Airbase must never disable, delete, close or deactivate the operator's demo or live broker account. Trading permission is independently controllable.
2. Strategies and AI cannot bypass deterministic central risk authorization.
3. Broker acknowledgement is not proof of execution. Unknown outcomes require reconciliation before retry.
4. Demo and live credentials, endpoints, state and permissions are isolated.
5. Real-money autonomy requires evidence-based release gates and explicit operator activation.
6. Never publish credentials, tokens, account identifiers or sensitive trading records.

Repository is public. Foundation contributions are welcome; no branch protection has been imposed at this stage. Financial safety, secrets protection and live release approval remain mandatory invariants.

No repository license has yet been selected. Do not assume unrestricted reuse until a license is added.
