# Engine, Research and Release Requirements Supplement

**Document ID:** AIR-SRS-ENG-001  
**Version:** 1.3.0-proposed  
**Parent:** docs/requirements/SRS.md  
**Status:** Proposed requirements; owners and tests to be assigned during implementation.

## Rust-native engine
- **REQ-ENG-001:** Engine domain values shall use validated types for price, quantity, money, currency, instrument, order, execution and position.
- **REQ-ENG-002:** Engine components shall use injected clock interfaces; strategy code shall not access host wall-clock directly.
- **REQ-ENG-003:** Engine shall assign stable sequence identity to state-affecting events within a declared ordering partition.
- **REQ-ENG-004:** Engine cache shall be reconstructable from durable state-affecting events without running strategy handlers or connecting to venues.
- **REQ-ENG-005:** Rust/Python boundary shall validate all incoming values and define ownership, error, cancellation and ABI compatibility.
- **REQ-ENG-006:** Strategy workers shall be resource-limited and unable to access broker secrets or execution network paths.
- **REQ-ENG-007:** Engine performance reports shall distinguish timestamp resolution, measured clock precision, internal processing latency and external broker latency.

## Determinism and parity
- **REQ-REP-001:** Given identical pinned inputs, clock, ordering policy, seeds, strategy artifact, configuration, instrument metadata and simulation models, deterministic simulation shall produce identical state/output digests.
- **REQ-REP-002:** Cache restore, strategy replay and full simulation shall be separate explicit modes with separate permissions.
- **REQ-REP-003:** Replay and simulation shall never invoke a live broker adapter or use live credentials.
- **REQ-REP-004:** Same strategy API and lifecycle semantics shall be available in backtest, simulation and live environments.
- **REQ-REP-005:** Every experiment shall preserve dataset, artifact, config, model, toolchain and engine digests.
- **REQ-REP-006:** Data corrections shall create immutable dataset revisions; historical runs shall remain reproducible.

## Multi-asset extensibility
- **REQ-MDL-001:** Instrument identity shall be venue-neutral and linked to versioned venue-specific metadata.
- **REQ-MDL-002:** Asset-specific contract economics shall be represented by typed specifications.
- **REQ-MDL-003:** Unknown payoff, margin, order or protection semantics shall be rejected rather than inferred.
- **REQ-MDL-004:** Trading capabilities shall be verified per account, environment and instrument.
- **REQ-MDL-005:** Initial live scope shall be limited to verified Capital.com account/instrument capabilities.

## Market data catalog
- **REQ-DAT-001:** Every dataset shall have a manifest with source, instrument mapping, schema, units, time ranges, checksum, quality and licensing metadata.
- **REQ-DAT-002:** Raw source evidence and normalized records shall remain traceable.
- **REQ-DAT-003:** Data quality pipeline shall detect stale, duplicate, out-of-order, missing, malformed and unit-inconsistent observations.
- **REQ-DAT-004:** Volume semantics and price basis shall be explicit; CFD tick volume shall not be labeled consolidated exchange volume.
- **REQ-DAT-005:** `docs/data/SCHEMA-SPECIFICATION.md` SHALL be the single canonical logical schema authority; physical PostgreSQL DDL SHALL be maintained in one ordered migration root.
- **REQ-DAT-006:** Persistence SHALL store OMS orders, order transitions, EMS execution attempts, attempt transitions and broker execution facts as distinct owned entities with explicit keys, constraints and append-only evidence semantics.
- **REQ-DAT-007:** Database migrations SHALL be immutable, ordered, checksummed, compatibility-tested and recoverable through tested rollback or forward compensation; applied migrations SHALL never be edited.

## Assurance
- **REQ-ENG-021:** All internal domain events SHALL use registered canonical event types and the canonical event envelope defined in `docs/interfaces/EVENT-CONTRACTS.md`; commands, UI labels and broker raw event names SHALL NOT be published as interchangeable domain events.
- **REQ-ENG-022:** Each event contract SHALL have a stable ID, independent string SemVer schema version, accountable producer/consumer owners and compatibility policy; breaking changes SHALL pass producer/consumer compatibility and replay tests before rollout.
- **REQ-ENG-023:** Every interface operation SHALL be classified as public client API, internal application/service, worker, AI tool, domain event, operator stream, adapter-private or broker-external, with named caller/provider, owner, permission, scope and side-effect semantics; forbidden direct paths SHALL be denied by network and authorization controls.
- **REQ-SEC-010:** Builds shall pin toolchains, dependencies, actions and base image digests.
- **REQ-SEC-011:** Release pipeline shall produce SBOM and provenance evidence and verify artifact signatures where configured.
- **REQ-SEC-012:** Any certification claim shall identify an immutable release and evidence bundle.
- **REQ-QA-010:** Property and seeded simulation failures shall persist reproducible seeds and event traces.
- **REQ-QA-011:** Financial fault scenarios shall include ambiguous submit, partial fill/cancel race, crash recovery and concurrent risk reservation.
- **REQ-QA-012:** Benchmark results shall record workload, hardware, commit, toolchain and distribution percentiles.

## Position lifecycle and netting/hedging
- **REQ-POS-001:** Position identity SHALL be scoped by broker, account, immutable environment, instrument, verified account position mode and broker position reference where available; ambiguous identity SHALL remain UNKNOWN and SHALL NOT be guessed.
- **REQ-POS-002:** NETTING, HEDGING and UNKNOWN account modes SHALL have distinct aggregation and position-management semantics. UNKNOWN SHALL NOT be coerced to NETTING or HEDGING; exposure-increasing actions in an unresolved scope SHALL fail closed.
- **REQ-POS-003:** Broker-confirmed execution facts SHALL be ingested idempotently and SHALL be the only evidence that changes confirmed position quantity; synthetic/inferred reconciliation adjustments SHALL remain separately typed and non-authoritative.
- **REQ-POS-004:** A position SHALL become CLOSED only after authoritative broker evidence and current reconciliation establish zero remaining quantity. Protection SHALL be ACTIVE_CONFIRMED only after broker confirmation; local requests, acknowledgements or timeouts are insufficient.
- **REQ-POS-005:** Financial corrections SHALL append compensating evidence and balanced double-entry postings; original broker facts and posted ledger entries SHALL remain immutable.

## Verification method
Each requirement maps to a component owner, contract, schema, test ID, CI job, operational evidence and reviewer in the traceability matrix. Performance and availability targets remain provisional until measured. No requirement is considered verified solely because documentation or a diagram exists. REQ-POS-001..005 are proposed requirements linked to AIR-TRD-POSITION-STATE-001, EVENT-CONTRACTS and SCHEMA-SPECIFICATION; they require Position, Broker, Risk, OMS/EMS, Data and Accounting owner approval.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.3.0-proposed | 2026-12-24 | Adds atomic REQ-POS-001..005 for position identity, account modes, broker execution authority, close/protection confirmation and immutable financial corrections. |
