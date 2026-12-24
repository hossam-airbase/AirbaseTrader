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
