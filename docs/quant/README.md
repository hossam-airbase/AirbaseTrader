# Trading & Quantitative Engineering

**Document ID:** AIRBASE-QUANT-MASTER-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed engineering baseline; implementation and independent acceptance pending.

## Scope

This package specifies strategy authoring/runtime, signal processing, intent governance, OMS/EMS, position truth, centralized risk, capital allocation, intelligent trade management, research simulation, strategy promotion and performance measurement.

## Authority and safety model

```mermaid
flowchart LR
  MD[Market Data + Features] --> STRAT[Strategy SDK / AI]
  STRAT --> INTENT[Canonical Trade Intent]
  INTENT --> RISK[Deterministic Risk Authority]
  RISK --> RES[Atomic Risk Reservation]
  RES --> OMS[Order Management]
  OMS --> EMS[Execution Management]
  EMS --> BR[Broker Adapter]
  BR --> REC[Reconciliation]
  REC --> POS[Position Projection]
  REC --> LEDGER[Portfolio Accounting]
  POS --> ITM[Intelligent Trade Management]
  ITM --> INTENT
  LEDGER --> ATTR[Performance Attribution]
```

Strategies, indicators and AI agents SHALL NOT submit broker orders. Risk Authority is the sole authority for exposure-increasing authorization and atomic reservation. OMS owns canonical internal order state. EMS dispatches only exact authorized commands. Broker responses and reconciliation establish external execution facts. Portfolio Accounting owns financial postings.

Emergency suspension blocks new Airbase-originated exposure and revokes grants. It does not disable, delete, deactivate, close or alter the existence/configuration of Capital.com DEMO or LIVE accounts. Existing positions remain visible, monitored and reconciled.

## Document catalogue

| Specification | Implementation focus |
|---|---|
| [Strategy SDK](STRATEGY-SDK-SPECIFICATION.md) | Typed authoring API, deterministic hooks, sandbox and parity |
| [Strategy lifecycle](STRATEGY-LIFECYCLE-SPECIFICATION.md) | Artifact governance, deploy, warm-up, pause, quarantine and rollback |
| [Signal processing](SIGNAL-PROCESSING-ARCHITECTURE.md) | Normalization, features, regime, lineage, freshness and no-lookahead |
| [Trade intent contracts](TRADE-INTENT-CONTRACTS.md) | Immutable proposal schema, evidence, expiry and digest |
| [Order management](ORDER-MANAGEMENT-SPECIFICATION.md) | Order aggregate, state machine, amendments, cancellation and idempotency |
| [Execution management](EXECUTION-MANAGEMENT-SPECIFICATION.md) | Broker dispatch, authorization, pacing and unknown outcomes |
| [Position management](POSITION-MANAGEMENT-SPECIFICATION.md) | Position domain behavior and portfolio-facing projection |
| [Risk engine](RISK-ENGINE-SPECIFICATION.md) | Deterministic limits, sizing, atomic reservations and fail-closed |
| [Canonical position lifecycle](../trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md) | NETTING/HEDGING/UNKNOWN, protection and broker-confirmed position state authority |
| [Capital allocation](CAPITAL-ALLOCATION-SPECIFICATION.md) | Hierarchical budget and concurrency invariants |
| [Intelligent trade management](INTELLIGENT-TRADE-MANAGEMENT-SPECIFICATION.md) | Thesis-aware, proposal-only position management |
| [Backtesting architecture](BACKTESTING-ARCHITECTURE.md) | Event-time replay, datasets, cost/fill models and reproducibility |
| [Simulation](SIMULATION-SPECIFICATION.md) | Deterministic, stochastic, paper and DEMO fidelity |
| [Strategy validation](STRATEGY-VALIDATION-PROCEDURES.md) | Out-of-sample, walk-forward, robustness and promotion gates |
| [Performance attribution](PERFORMANCE-ATTRIBUTION-MODELS.md) | Ledger-based returns, costs, cash flows and risk attribution |
| [Execution analytics](EXECUTION-ANALYTICS-SPECIFICATION.md) | Slippage, latency, fill quality and evidence quality |

## Shared requirements

- Shared SDK and versioned contracts across backtest, simulation and runtime.
- Immutable/content-addressed market inputs and experiment outputs with source, time and quality lineage.
- Decimal/fixed-point financial math with explicit currency, precision and rounding.
- Explicit idempotent state transitions; at-least-once delivery is expected.
- Unknown broker outcomes reconcile before retry. Acknowledgement is not fill; close requested is not flat.
- Critical stale/unknown state blocks new exposure; existing positions remain managed.
- Replay cannot access LIVE secrets/endpoints or replay broker side effects.
- Reference engines are research only. Component adoption requires pinned source review, license/SPDX and dependency analysis, security review, test/benchmark evidence, operational-cost analysis and ADR.

## Implementation order

1. Canonical event/time/decimal/instrument primitives and SDK types.
2. Strategy sandbox, lifecycle and deterministic fixtures.
3. Signal/feature pipeline and lineage.
4. TradeIntent schema and validation gateway.
5. Risk engine, reservations and capital hierarchy.
6. OMS state machine, outbox/inbox and reconciliation-first unknown outcomes.
7. EMS isolation and broker capability gates.
8. Position projection, accounting linkage and ITM proposals.
9. Backtest/simulation parity, cost models and dataset manifests.
10. Validation, attribution and execution analytics.
11. Fault injection, DEMO soak, security review and independent release evidence.

This package is Specified, not Implemented or Production-approved. Broker capabilities remain VERIFY_AGAINST_BROKER_SPEC until verified. Performance SLOs and RPO/RTO remain open until measured/approved. See SRS REQ-QUANT-001–019, traceability matrix and Epic E22.
