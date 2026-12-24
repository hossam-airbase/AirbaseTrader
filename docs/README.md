# Engineering Documentation Index

**Baseline:** 1.2.0-proposed | **Status:** engineering expansion; design review pending.

| Area | Document | Authority |
|---|---|---|
| Governance | [Master engineering mandate](MASTER-ENGINEERING-MANDATE.md) | Product mission translated into domain ownership, invariants, lifecycle, contracts, risk, UI, verification and delivery gates |
| Product | [Product charter](product/PRODUCT-CHARTER.md) | Vision, principles, claims policy and scope |
| Requirements | [SRS](requirements/SRS.md) | System scope and baseline requirements |
| Requirements | [Engine requirements supplement](requirements/ENGINE-REQUIREMENTS.md) | Rust core, parity, data catalog and assurance requirements |
| Architecture | [SAD](architecture/SAD.md) | System boundaries and architecture |
| Architecture | [C4](architecture/C4.md) | Context, containers, modes, sequences and deployment |
| Architecture | [Repository structure](architecture/REPOSITORY-STRUCTURE.md) | Target monorepo and package dependency rules |
| Architecture | [Component specifications](architecture/COMPONENT-SPECS.md) | Ownership, dependency rules and responsibilities |
| Domain model | [Domain model](architecture/DOMAIN-MODEL.md) | Bounded contexts and ownership |
| Decisions | [ADRs](architecture/ADRs.md) | Decision rationale and consequences |
| Technology | [Technology evaluation](architecture/TECHNOLOGY.md) | Candidate stack and benchmark plan |
| Engine | [Engine architecture](engine/ENGINE-ARCHITECTURE.md) | Rust core, Python interface, lifecycle and failure model |
| Engine | [Clock and replay](engine/CLOCK-EVENT-REPLAY.md) | Time semantics, event sourcing and deterministic replay |
| Engine | [Strategy SDK parity](engine/STRATEGY-SDK-PARITY.md) | Strategy API, sandbox and research/live parity |
| Markets | [Instrument model](markets/INSTRUMENT-MODEL.md) | Multi-asset identity, payoff and capability model |
| Markets | [Data catalog](markets/DATA-CATALOG.md) | Versioned data ingestion, quality and lineage |
| Data | [Data architecture](data/DATA-ARCHITECTURE.md) | Persistence and audit principles |
| Data | [Schema specification](data/SCHEMA-SPECIFICATION.md) | Logical entities, constraints and migrations |
| Messaging | [Event contracts](interfaces/EVENT-CONTRACTS.md) | Envelope, delivery and evolution |
| APIs | [API contracts](interfaces/API-CONTRACTS.md) | Canonical application endpoints and state semantics |
| Broker | [Capital.com adapter](broker/CAPITAL-COM.md) | Adapter contract and broker verification |
| Broker | [Capability matrix](broker/CAPITAL-COM-CAPABILITY-MATRIX.md) | Evidence required per broker capability |
| Execution | [OMS/EMS](trading/EXECUTION.md) | Order lifecycle and reconciliation |
| Risk | [Risk and ITME](trading/RISK-ITME.md) | Risk authority and position management |
| Frontend | [UI architecture](frontend/UI-ARCHITECTURE.md) | Screen inventory and interaction |
| Frontend | [Design system](frontend/DESIGN-SYSTEM.md) | Workstation shell, components, charts and notifications |
| Research | [Reverse-engineering implementation plan](research/REVERSE-ENGINEERING-IMPLEMENTATION-PLAN.md) | Component mapping, license/security gates, work packages and acceptance criteria |\n| Governance | [Claims and provenance policy](governance/CLAIMS-AND-PROVENANCE.md) | Evidence rules for company, team, capability and performance claims |\n| Research | [Reference engine analysis](research/REFERENCE-ENGINE-ANALYSIS.md) | Reverse-engineering register and quantitative evaluation |
| Research | [NautilusTrader architecture review](research/NAUTILUSTRADER-ARCHITECTURE-REVIEW.md) | Evidence-based engine decomposition and Airbase adaptation decisions |
| Quality | [Validation strategy](quality/VALIDATION-STRATEGY.md) | Test layers, financial safety tests and release gates |
| Quality | [Deterministic simulation](quality/DETERMINISTIC-SIMULATION.md) | Seeded concurrency, network fault and replay testing |
| Security | [Supply-chain and release assurance](security/SUPPLY-CHAIN-RELEASE.md) | SBOM, provenance, signing and release evidence |
| Governance | [Traceability](governance/TRACEABILITY.md) | Requirement-to-test mapping |
| Delivery | [Roadmap](roadmap/ROADMAP.md) | Dependency gates |

SRS defines what is required; SAD and ADRs define structure and rationale; component specifications define ownership; interface contracts define cross-component behavior; code/tests implement and verify; runbooks describe only deployed behavior. Conflicts require an issue and impact analysis, never a silent choice.

Status vocabulary: Proposed, Accepted, Implemented, Verified, Operational, Production-approved. Published baselines use semantic versioning. Keep superseded rationale in Git history. Interface changes require compatibility, migration, consumer impact and rollback notes.
