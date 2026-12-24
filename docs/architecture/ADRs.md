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
