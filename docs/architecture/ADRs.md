# Architecture Decision Records

All decisions below are **Proposed** until reviewed and accepted by maintainers.

## ADR-001 — Modular domain architecture
**Decision:** DDD bounded contexts, ports/adapters and event-driven integration. Start with a modular core plus isolated strategy/market workers. Extract services only when evidence justifies it.  
**Trade-off:** Simpler operations and fewer network failures now; less independent scaling initially.

## ADR-002 — Deterministic central risk authority
**Decision:** Every exposure-increasing command requires risk decision and atomic reservation in a transactional store. AI and strategies cannot override.  
**Trade-off:** Adds synchronous latency; prevents ambiguous authority and concurrent over-allocation.

## ADR-003 — Broker adapter isolation
**Decision:** Capital.com behind canonical broker port; broker-specific semantics remain in adapter.  
**Trade-off:** Adapter mapping and lowest-common-denominator design; future brokers do not require strategy rewrites.

## ADR-004 — No blind retry on unknown order outcome
**Decision:** Mark ambiguous submit as unknown and reconcile using broker confirmation, orders, transactions and positions before retry.  
**Trade-off:** Slower recovery; avoids duplicate exposure.

## ADR-005 — Preserve broker accounts
**Decision:** Airbase must never disable, delete, close or deactivate operator demo/live broker accounts. Emergency controls suspend Airbase trading permission only.  
**Trade-off:** Cannot prevent broker or account owner independently changing account status. Detect and alert on external changes; exclude account lifecycle operations from automation.

## ADR-006 — Research/live separation
**Decision:** Backtest and simulation use separate credentials, state, clocks and data provenance; they cannot invoke live execution.  
**Trade-off:** More fixtures and interfaces; protects live state from research code.

## ADR-007 — Append-only audit
**Decision:** Store decisions/execution facts as append-only events with hash-chained batches or signed checkpoints and independent backups.  
**Trade-off:** Retention/storage overhead; corrections use compensating records.

## ADR-008 — Benchmark before stack lock
**Decision:** Select language, database, event transport and hosting only after representative workload tests and operational review.  
**Trade-off:** Delays final stack selection; avoids premature complexity.

## ADR-009 — Open contribution, bounded financial authority
**Decision:** Public repo and open contributor workflow during foundation; no branch restrictions imposed now. Tests, secret protection, risk controls and live release approval remain mandatory.  
**Trade-off:** Faster contributions require stronger review and supply-chain controls.

## ADR-010 — Rust-native deterministic engine with Python control interface
**Status:** Proposed; implementation spike required.  
**Decision:** Prefer Rust for typed engine state, event sequencing, clock, cache, order lifecycle, simulation and performance-sensitive data paths. Expose stable Python APIs for quantitative research, strategy authoring and orchestration; allow pure Rust strategies.  
**Rationale:** Rust offers strong memory safety and predictable systems-level control; Python has a mature quant ecosystem.  
**Trade-offs:** FFI complexity, dual toolchains, packaging and debugging overhead. Do not assume Rust alone guarantees low latency or correctness. Benchmark before committing all control-plane services to Rust.

## ADR-011 — Shared event semantics across backtest, simulation and live
**Status:** Proposed.  
**Decision:** Use shared domain events, injected clocks and strategy lifecycle contracts. Environment-specific adapters provide data and execution sinks.  
**Rationale:** Reduce research-to-production semantic drift.  
**Trade-offs:** Simulation must model venue uncertainty; identical code does not imply identical live fills.

## ADR-012 — Deterministic replay and explicit time domains
**Status:** Proposed.  
**Decision:** Separate event, receive, process, persist and monotonic time; assign stable sequence numbers; record all state-affecting inputs; provide cache restore, strategy replay and full simulation as separate modes.  
**Rationale:** Reproducible research and incident reconstruction.  
**Trade-offs:** Storage, lineage and ordering-policy complexity; live network behavior remains nondeterministic.

## ADR-013 — Typed multi-asset contracts with capability gating
**Status:** Proposed.  
**Decision:** Shared instrument identity plus typed asset-specific economics and per-account/venue capability records. Unknown payoff or order capability is unsupported.  
**Rationale:** Extensibility without flattening distinct financial semantics.  
**Trade-offs:** More complex model and adapter work; initial live scope remains verified Capital.com products only.

## ADR-014 — Evidence-based supply-chain assurance
**Status:** Proposed.  
**Decision:** Pin toolchains/dependencies, generate SBOMs, attest provenance, sign immutable releases and verify post-publish artifacts. Certification attaches to exact release evidence.  
**Rationale:** Protect contributor and production supply chain.  
**Trade-offs:** Signing-key operations, CI complexity and maintenance burden; no assurance level is claimed before evidence exists.

## ADR-015 — Reference-engine patterns, independently implemented
**Status:** Proposed; implementation spikes required.  
**Decision:** Use NautilusTrader, LEAN, Freqtrade and Hummingbot as component-level research references only. Airbase owns its domain model, EngineKernel, risk authority, broker-neutral contracts and implementation. Adopt architectural patterns only after pinned-source analysis, license/security review, benchmark and acceptance tests.  
**Rationale:** Capture mature operational patterns without inheriting incompatible assumptions, unreviewed dependencies or license obligations.  
**Trade-offs:** Independent implementation costs more initially and may delay feature breadth; it preserves control over account safety, CFD semantics and financial authority. GPL/LGPL code reuse requires explicit legal review.


## ADR-016 — Separate OMS Order and EMS ExecutionAttempt state machines

**Status:** Proposed; OMS, EMS, Risk, Data and Frontend owner approval pending.  
**Date:** 2026-12-24  
**Context:** API, execution, quantitative OMS and Capital.com broker specifications used overlapping state names for the logical Airbase order and an individual external broker submission. This obscured ownership, acknowledgement semantics, retry safety and reconciliation behavior.  
**Decision:** Define two distinct aggregates and state machines. OMS owns the broker-neutral logical Order lifecycle and aggregate fill/cancel status. EMS owns immutable per-dispatch ExecutionAttempt state, transport uncertainty, broker references and reconciliation. The broker is authoritative for external acceptance, execution, cancellation and position facts. Public order APIs expose OMS state; EMS state is privileged operational diagnostic data.  
**Consequences:** A logical order may have sequential attempts. Ambiguous attempt outcome blocks retry. Proven absence transitions the order to REQUIRES_REAUTHORIZATION; a new attempt requires a new identity and fresh risk authorization/reservation. Acknowledgement is not fill; cancellation request is not cancellation. Separate persistence, event, UI and test mappings are required.  
**Alternatives rejected:** (1) One combined state machine — rejected because transport-attempt lifecycle and logical order lifecycle have different owners/cardinality. (2) Treat broker acknowledgement as working/final — rejected because asynchronous confirmation may be required. (3) Retry on timeout — rejected because broker side effect may already have occurred.  
**Impact:** API, OMS, EMS, broker adapter, event catalogue, database schema, C4 sequence views, UI state labels, traceability, reconciliation and failure-injection suites.  
**Safety:** No account lifecycle operation is introduced. Airbase trading authorization and exposure controls remain independent of broker account existence/configuration.  


## ADR-017 — Canonical versioned transport event taxonomy

**Status:** Proposed; Event Platform and all domain producer/consumer owners approval pending.  
**Date:** 2026-12-24  
**Context:** Component responsibility matrices used PascalCase labels, event catalogue used lowercase dotted names, broker messaging used mixed lifecycle state lists, and WebSocket topics/UI labels were sometimes presented adjacent to event semantics. The envelope also mixed integer and string schema-version examples.  
**Decision:** `docs/interfaces/EVENT-CONTRACTS.md` is the canonical registry for lowercase dot-separated transport event types, stable event contract IDs and per-event semantic schema versions. `schema_version` is a string SemVer for the complete event schema. OMS and EMS publish distinct state-change facts; broker-originated facts remain source-attributed and separate. Component names and UI labels map to canonical event types and are not alternate wire types.  
**Consequences:** All producers/consumers, streaming, notification, audit, broker adapter and traceability documents must use the canonical event registry. Machine-readable schemas and compatibility checks are required before contracts are frozen for implementation. Legacy labels require bounded translation/deprecation, not indefinite dual publishing.  
**Alternatives rejected:** Global integer schema version (does not support independent event evolution); PascalCase as transport names (inconsistent with naming standard); generic UI labels as event types (presentation semantics are not source facts).  
**Safety:** Event delivery failure cannot authorize or mutate trading. Broker acknowledgement, execution, cancellation and position facts remain distinct. No broker account lifecycle capability is introduced.


## ADR-018 — Single canonical database schema and migration authority

**Status:** Proposed; Data Platform, OMS, EMS, Risk, Portfolio and Security approval pending.  
**Date:** 2026-12-24  
**Context:** `docs/data/SCHEMA-SPECIFICATION.md` and `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` both described persistence entities and DDL. Their naming and completeness differed; the backend reference DDL omitted canonical OMS order, execution attempt and broker execution fact tables. No migration directory or executable schema was found in the repository baseline.  
**Decision:** `docs/data/SCHEMA-SPECIFICATION.md` is the single canonical logical schema and ownership authority. `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` becomes a derivative storage/implementation guide with explicitly illustrative, non-deployable DDL. The sole proposed PostgreSQL migration root is `database/migrations/postgresql/`, to be created when implementation starts.  
**Consequences:** Entity/table names, ownership, key/constraint semantics and schema versioning are maintained once. Domain docs reference canonical entities. Migrations are immutable, ordered, checksummed, expand-contract compatible, tested from clean install and supported prior versions, and include restore/forward-recovery evidence. The absence of migration code remains explicit.  
**Alternatives rejected:** Multiple DDL copies in domain/backend docs (drift); treating a partial example as production schema (unsafe); creating migrations before canonical contract review (premature implementation).  
**Safety:** Financial evidence and account references are non-cascading; broker account existence/configuration remains outside Airbase lifecycle authority.


## ADR-019 — Explicit public, internal, worker and adapter interface boundaries

**Status:** Proposed; API Platform, Security, Broker Integration, Fleet and domain owners approval pending.  
**Date:** 2026-12-24  
**Context:** Public API contracts and backend protocol specifications contained overlapping route inventories and ambiguous boundaries between public HTTP operations, internal service commands, broker-private methods and event/stream surfaces. A POST route listed in an internal design could be mistaken for a public endpoint.  
**Decision:** `docs/interfaces/API-CONTRACTS.md` owns the public client REST surface. `docs/backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md` owns protocol selection and internal application operations, not a second public route inventory. `docs/backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md` owns adapter-private BrokerPort. Event and WebSocket contracts own their respective surfaces. `docs/governance/INTERFACE-BOUNDARY-REGISTRY.md` classifies all caller/provider/trust boundaries and maps internal commands.  
**Consequences:** Public routes require explicit permissions; risk reservation, OMS order creation, EMS dispatch and BrokerPort mutation remain internal. Strategy workers submit TradeIntent only; AI uses scoped non-execution tools; only EMS invokes broker mutation methods. Negative network/IAM tests must prove forbidden callers and routes cannot bypass boundaries.  
**Alternatives rejected:** Treating all backend paths as public endpoints; allowing clients/workers to call BrokerPort; using WebSocket as a command channel; exposing internal reservation/dispatch operations directly.  
**Safety:** No broker account lifecycle operations or direct LIVE activation endpoint are introduced. Capital.com DEMO/LIVE account existence/configuration remains outside Airbase lifecycle authority.


## ADR-020 — Mandatory NautilusTrader semantic compatibility baseline

**Status:** Proposed; owner and legal review pending.  
**Date:** 2026-12-25  
**Reference revision:** NautilusTrader v1.231.0, resolved commit `27a8e54e7ac3c57d6cbf8891f0283dfbaee97317`.  
**Context:** Airbase requires a mandatory compatibility target for mature trading-engine semantics. A moving branch or high-level architecture summary is insufficient evidence; source claims, interfaces and behavioral expectations must be tied to an immutable revision. NautilusTrader's architecture is not identical to Airbase's financial authority model, particularly around durable risk reservations, the separate OMS Order / EMS ExecutionAttempt aggregates, broker fact provenance and the application ledger.  
**Decision:** Adopt NautilusTrader as a mandatory source-level engineering and differential-conformance reference. Pin source claims to an exact tag and resolved commit. Maintain AIR-NT-RE-002 as the source evidence report and AIR-NT-COMPAT-001 as the canonical compatibility matrix and verification contract. Every component mapping must be classified ADOPT, ADAPT, REJECT or INVESTIGATE, with source paths, relevant tests, semantic deviations, license review and measurable Airbase conformance tests. Compatibility is not established by naming similarity.  
**Boundaries:** NautilusTrader is not automatically adopted as a runtime dependency. Airbase retains its product mission, broker-neutral domain contracts, Capital.com integration, independent DEMO/LIVE environments, deterministic Risk Authority, OMS/EMS separation, broker-authoritative execution facts, durable ledger and operator-controlled LIVE activation. No compatibility change may disable, delete, deactivate or close a broker account.  
**Alternatives rejected:** (1) Treating the existing high-level NautilusTrader review as source verification; (2) adopting the whole engine without boundary analysis; (3) replacing Airbase OMS/EMS state machines with a superficially similar order lifecycle; (4) marking compatibility complete without differential tests.  
**Consequences:** Source-level review, compatibility mappings and differential fixtures become controlled engineering artifacts. NautilusTrader release upgrades require a new pinned-source review and compatibility delta. LGPL-3.0 obligations require separate legal review before copying or introducing code as a dependency. The pinned v1.231.0 tag is reported unsigned/unverified by GitHub; provenance must not be overstated.  
**Acceptance:** Engine, Risk, OMS, EMS, Data, Portfolio, Security and Legal owners approve their relevant mappings; required differential tests pass on a named Airbase commit; every deviation is documented. Until then, subsystem statuses remain NOT VERIFIED.  
