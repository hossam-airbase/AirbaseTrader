# Engineering Documentation Index

**Baseline:** 1.0.0-foundation | **Status:** proposed for maintainer review.

| Area | Document | Authority |
|---|---|---|
| Requirements | [SRS](requirements/SRS.md) | Scope, functional and quality requirements |
| Architecture | [SAD](architecture/SAD.md) | System boundaries and architecture |
| Architecture | [C4](architecture/C4.md) | Context, containers, sequences and deployment |
| Domain model | [Domain model](architecture/DOMAIN-MODEL.md) | Bounded contexts and ownership |
| Decisions | [ADRs](architecture/ADRs.md) | Decision rationale and consequences |
| Technology | [Technology evaluation](architecture/TECHNOLOGY.md) | Candidate stack and benchmark plan |
| Data | [Data architecture](data/DATA-ARCHITECTURE.md) | Persistence and audit |
| Messaging | [Event contracts](interfaces/EVENT-CONTRACTS.md) | Envelope, delivery and evolution |
| Broker | [Capital.com adapter](broker/CAPITAL-COM.md) | Adapter contract and broker verification |
| Execution | [OMS/EMS](trading/EXECUTION.md) | Order lifecycle and reconciliation |
| Risk | [Risk and ITME](trading/RISK-ITME.md) | Risk authority and position management |
| Frontend | [UI architecture](frontend/UI-ARCHITECTURE.md) | Screen inventory and interaction |
| Governance | [Traceability](governance/TRACEABILITY.md) | Requirement-to-test mapping |
| Delivery | [Roadmap](roadmap/ROADMAP.md) | Dependency gates |

SRS defines what is required; SAD and ADRs define structure and rationale; interface contracts define cross-component behavior; code/tests implement and verify; runbooks describe only deployed behavior. Conflicts require an issue and impact analysis, never a silent choice.

Status vocabulary: Proposed, Accepted, Implemented, Verified, Operational, Production-approved. Semantic-version published baselines. Keep superseded rationale in Git history. Interface changes require compatibility, migration, consumer impact and rollback notes.
