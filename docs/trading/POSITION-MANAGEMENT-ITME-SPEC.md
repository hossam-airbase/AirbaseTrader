# Active Position Management and ITME Specification

**Document ID:** AIRBASE-TRD-ITME-001  
**Version:** 1.2.0-proposed  
**Status:** Proposed; quantitative validation and architecture review required  
**Owner:** Domain V — Defense & Risk Management  
**Collaborators:** Domains II, III, IV and VII

## 1. Purpose

**Companion specification:** [ITME Pre-Trade Intelligence, Exit Decisions and Opportunity Reallocation](ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md) defines the end-to-end pre-trade assessment, multi-factor exit decision model, opportunity reallocation pipeline, APIs/events and quantitative acceptance evidence. This document remains the authoritative baseline for position aggregate, thesis, protection, management proposal and position-state semantics; the companion extends rather than duplicates those contracts.

The Intelligent Trade Management Engine (ITME) continuously evaluates whether an existing position should be held, protected, reduced, partially closed or fully closed. It is a decision service, not an order router and not a replacement for deterministic risk authority.

The original thesis is persisted at entry and remains the reference against which subsequent evidence is evaluated. ITME must distinguish a deteriorating thesis from temporary adverse price movement, and must account for transaction costs, financing, spread, liquidity, market gaps and portfolio-level exposure.

No algorithm guarantees profit or eliminates losses.

## 2. Service decomposition

| Component | Responsibility | Authority |
|---|---|---|
| Position Context Builder | Join broker-confirmed position, pending orders, thesis, features, portfolio and protection state | Read/projection |
| Thesis Monitor | Evaluate explicit thesis conditions and invalidation evidence | Proposal |
| Market State Evaluator | Regime, volatility, liquidity, structure, momentum and event context | Proposal |
| Position Economics | Net reward/risk, costs, financing, slippage and margin impact | Calculation |
| Protection Planner | Generate stop/trailing/hedge/size-reduction candidates subject to broker capability | Proposal |
| ITME Decision Coordinator | Resolve evidence and emit typed ManagementProposal | Proposal only |
| Risk Authority | Validate scope and risk effect; approve or reject action | Authoritative |
| OMS/EMS | Dispatch approved changes and exits | Execution |
| Reconciler | Confirm broker state and update position projection | Broker-truth reconciliation |
| Trade Journal | Preserve thesis, decisions, evidence, overrides and outcomes | Append-only record |

## 3. Position aggregate

Position identity is stable across partial fills and amendments. Persist:
- position_id, broker_account_ref, environment, instrument_id, side;
- broker_confirmed_quantity, pending_entry_quantity, pending_exit_quantity;
- average_entry_price and price basis;
- realized_pnl, unrealized_pnl_estimate, fees, financing and currency;
- original_thesis_id, thesis_version, invalidation_conditions;
- strategy_id/version, mission_id, opening intent and order references;
- high_watermark/low_watermark with source and timestamp;
- protection orders and their broker-confirmed status;
- last broker snapshot ID, freshness and reconciliation status;
- aggregate version and audit references.

Never represent desired quantity as confirmed quantity. Never infer flatness from a missing stream event or an empty local cache.

## 4. Thesis contract

A thesis is an explicit, versioned hypothesis, not free-form prose alone. Fields include thesis_id, instrument, direction, horizon, entry rationale codes, supporting evidence refs, expected market regime, invalidation conditions, time-based expiry, expected catalysts, initial stop rationale, expected reward/risk, strategy/model versions and author.

Invalidation conditions must be machine-evaluable where used for automation. A human-readable narrative may supplement but cannot silently replace structured conditions. Thesis amendments create new versions and record who/what changed them; retrospective edits are prohibited.

## 5. Evaluation cadence and freshness

Evaluate on:
- confirmed position/order/broker-account events;
- market quote/bar/feature updates relevant to the instrument;
- regime, volatility, liquidity and event changes;
- portfolio risk/drawdown/correlation changes;
- protection-order changes or rejection;
- configured heartbeat for time-sensitive positions.

Each input has source timestamp, receive timestamp, sequence, quality and maximum age. A decision is invalid if critical inputs exceed their freshness budget. A missing input is not neutral evidence. On data uncertainty, ITME may request reassessment or a conservative policy action; it cannot invent prices or claim broker-side protection.

Avoid uncontrolled per-tick decision storms. Coalesce non-critical updates, enforce bounded compute budgets and prioritize broker/risk events.

## 6. Proposal contract

```json
{
  "proposal_id": "uuid",
  "position_id": "uuid",
  "aggregate_version": 42,
  "action": "TIGHTEN_PROTECTION",
  "quantity": null,
  "target_protection": {
    "kind": "STOP",
    "trigger_price": "decimal",
    "time_in_force": "broker-verified"
  },
  "reason_codes": ["THESIS_WEAKENING", "VOLATILITY_EXPANSION"],
  "evidence_refs": ["feature-snapshot-id", "broker-snapshot-id"],
  "strategy_version": "sha256:...",
  "policy_version": "risk-policy-rev",
  "uncertainty": {"kind": "qualitative", "value": "medium"},
  "created_at": "RFC3339",
  "expires_at": "RFC3339",
  "required_authorization_class": "RISK_REDUCTION",
  "idempotency_key": "uuid"
}
```

This is illustrative schema, not a deployed API contract. Use decimal strings for financial values. Probability fields require documented calibration evidence; a heuristic confidence score must not be presented as probability.

Allowed actions: `HOLD`, `TIGHTEN_PROTECTION`, `REDUCE`, `PARTIAL_CLOSE`, `FULL_CLOSE`, `SUSPEND_ENTRIES`, `REQUEST_REASSESSMENT`. A reallocation is a new mission/allocation and trade-intent flow, never a direct ITME action.

## 7. Decision hierarchy

1. **Hard safety gates:** environment/account mismatch, stale critical data, margin emergency, broker uncertainty, policy breach, invalid instrument capability, missing mandatory protection.
2. **Thesis integrity:** explicit invalidation, structural break, catalyst expiry, regime incompatibility.
3. **Market context:** regime, volatility, liquidity, trend/structure, momentum and event risk.
4. **Position economics:** remaining reward/risk net of spread, commission, financing, slippage and expected exit impact.
5. **Portfolio context:** gross/net exposure, correlation, concentration, drawdown, margin and competing mission risk.
6. **Action selection:** hold, tighten, reduce, partial/full close, suspend or reassess.

Hard gates cannot be overridden by a weighted score, model confidence or operator convenience. Soft scores may rank candidate actions only after hard-gate evaluation. Thresholds require out-of-sample validation and stability analysis.

## 8. Risk and execution semantics

ITME does not execute. A ManagementProposal passes through policy/risk validation and then OMS/EMS. The authorization binds exact position, side, quantity, protection parameters, account, environment, policy version and expiry. If the position aggregate changes before dispatch, the command must be revalidated against the new version.

Risk-reducing does not mean risk-free. Closing can increase realized loss, incur slippage, cross spread, trigger financing/currency effects or fail due to market closure/liquidity. Broker constraints and current account state remain mandatory.

Partial close:
1. read fresh broker-confirmed quantity;
2. subtract already pending exits;
3. validate remaining open quantity and broker step/minimum;
4. calculate residual portfolio risk and margin;
5. obtain scoped authorization;
6. submit through OMS/EMS;
7. reconcile fill and residual position;
8. retain original position identity with execution lineage.

If a close/stop command has ambiguous outcome, reconcile before any repeated dispatch. Do not report a closed position until broker-confirmed evidence supports it.

## 9. Protection logic

Candidate long trailing stop:
`candidate = max(previous_stop, high_watermark - k * ATR)`.
Candidate short logic is mirrored using the low watermark. This formula is illustrative and not a universal strategy. ATR period, multiplier, high/low watermark update, bar/quote sampling, gap treatment and threshold require strategy-specific validation.

Before amendment verify:
- broker supports the order/protection type for the account/instrument;
- tick size, stop distance, freeze level and precision;
- stop direction and non-widening policy;
- current spread, liquidity, market state and trading session;
- amendment rate/quota and existing pending amendment;
- residual position quantity and broker-side order linkage.

A broker-hosted stop and an internal software stop are not equivalent. Internal logic is exposed to process, network, data and broker availability failures. The UI must clearly label protection as broker-confirmed, pending, internal-only, rejected or unknown.

## 10. Position states

```mermaid
stateDiagram-v2
  [*] --> OPEN_UNPROTECTED
  OPEN_UNPROTECTED --> OPEN_PROTECTED: broker confirms protection
  OPEN_UNPROTECTED --> PROTECTION_PENDING
  PROTECTION_PENDING --> OPEN_PROTECTED: broker confirms
  PROTECTION_PENDING --> PROTECTION_REJECTED: broker rejects
  OPEN_PROTECTED --> MANAGEMENT_PENDING: proposal authorized
  PROTECTION_REJECTED --> MANAGEMENT_PENDING: risk policy response
  MANAGEMENT_PENDING --> OPEN_PROTECTED: amendment confirmed
  MANAGEMENT_PENDING --> PARTIALLY_REDUCED: partial fill confirmed
  MANAGEMENT_PENDING --> EXIT_PENDING: full exit submitted
  PARTIALLY_REDUCED --> OPEN_PROTECTED
  EXIT_PENDING --> CLOSED: broker confirms flat
  EXIT_PENDING --> PARTIALLY_REDUCED: partial fill
  EXIT_PENDING --> RECONCILIATION_REQUIRED: ambiguous result
  RECONCILIATION_REQUIRED --> CLOSED: broker proves flat
  RECONCILIATION_REQUIRED --> OPEN_PROTECTED: broker confirms residual
```

The state model is separate from order state. A position may be open while multiple protection and exit orders have independent lifecycles.

## 11. Required test evidence

- Property tests: stop monotonicity, quantity precision, non-negative residual and decimal rounding.
- State-machine tests: partial fills, cancel/replace races, stale events, duplicate broker reports and ambiguous exits.
- Risk tests: correlated exposure, drawdown thresholds, margin stress and simultaneous reductions.
- Data tests: gaps, stale quotes, clock skew, spread expansion and event feed outage.
- Broker contract tests: supported order types, stop constraints, precision and rejection mapping against DEMO.
- Replay tests: identical input stream/config/code digest produces identical deterministic decision outputs where all dependencies are deterministic.
- Walk-forward tests: no look-ahead, realistic costs, out-of-sample thresholds and regime-specific reporting.
- Soak tests: event bursts, reconnect, repeated amendments and long-lived position state.
- Human review: false-positive/false-negative exits, missed invalidations and override analysis.

Acceptance requires test artifacts, dataset manifests, code/config digests, environment, broker capability evidence and reviewer sign-off. Backtest profitability alone is not acceptance.

## 12. Safety and acceptance checklist

- [ ] ITME has no broker credentials or raw broker network access.
- [ ] ITME emits proposals only; Risk Authority authorizes and OMS/EMS executes.
- [ ] All proposals have expiry, evidence refs, input freshness and policy version.
- [ ] Hard gates cannot be overridden by scores or AI.
- [ ] Partial close recalculates residual exposure and margin.
- [ ] Broker-hosted vs internal protection is explicitly distinguished.
- [ ] Ambiguous close/modify outcomes reconcile before retry.
- [ ] Position is declared closed only after broker confirmation.
- [ ] Position management remains active when strategy worker is quarantined.
- [ ] All decisions and overrides are immutable and attributable.


## Canonical position lifecycle and account modes

Position aggregate identity, netting/hedging semantics, partial/full close, protection lifecycle and reconciliation transitions are owned by [AIR-TRD-POSITION-STATE-001](AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md). This ITME document owns management evaluation/proposal behavior and must not redefine broker position identity or position state transitions. Broker-specific position mode and close-by-ID semantics remain VERIFY_AGAINST_BROKER_SPEC until verified independently for Capital.com DEMO and LIVE.


## Canonical position state authority

All position states, netting/hedging modes, protection states and broker-confirmed close rules are defined in AIR-TRD-POSITION-STATE-001. ITME emits proposals against a specific position ID, aggregate version and source watermark; Risk Authority authorizes, OMS/EMS dispatch, and broker reconciliation updates the position projection. Broker-specific partial-close support is capability-gated.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Delegates position state authority to AIR-TRD-POSITION-STATE-001 and clarifies ITME proposal-only responsibility. |
| 1.2.0-proposed | 2026-12-24 | Explicitly labels ITME EXIT_PENDING/OPEN_PROTECTED states as proposal workflow states, not broker position aggregate states. |
