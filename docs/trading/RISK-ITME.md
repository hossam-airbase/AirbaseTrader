# Financial Risk Authority and Intelligent Trade Management

**Document ID:** AIRBASE-TRD-RISK-ITME-001  
**Version:** 1.0.0-proposed  
**Status:** Supporting risk/ITME overview; canonical Risk Engine and ITME specifications govern  
**Owner:** Risk Engineering / Quantitative Engineering  
**Last reviewed:** 2026-12-24  **Last reviewed:** 2026-12-24

## Authority
Risk service is deterministic and independent of strategies, AI and ITME. It owns policies, reservations and approval/denial. AI may explain or recommend; it cannot alter limits, reserve capacity or route orders.

## Position sizing
For a verified linear instrument, approximate:
- risk per unit = absolute(entry − stop) × contract value per price unit + stressed estimated costs
- risk budget = eligible equity × approved risk fraction, after explicit drawdown and existing-exposure adjustments
- raw quantity = risk budget / risk per unit
- candidate quantity = floor raw quantity to the broker-verified quantity increment.

Before authorization, validate the candidate against the broker-verified minimum, maximum-per-order, maximum-position and quantity increment, plus instrument/account limits, margin, currency conversion freshness, concentration, correlation and stressed gap exposure. If the broker publishes a maximum and candidate quantity exceeds it, reject or create separately identified child orders only where an explicit policy permits slicing; never silently clamp or split. If a required bound or precision is unknown, fail closed until capability evidence is obtained. Recompute worst-case loss and margin after all rounding/slicing and reserve that final amount atomically.

For nonlinear products or broker-specific contract calculations, use verified broker valuation and stress scenarios, not the linear approximation. If stop distance is invalid or cost assumptions exceed policy tolerance, reject.

## Atomic reservation
In one serializable/equivalently safe transaction: lock/version portfolio risk aggregate; calculate committed and reserved risk; check all limits; insert unique reservation linked to intent; update aggregate version; commit decision and outbox event. Redis lock alone is insufficient. Reservation expiry must reconcile whether broker order/position exists before release.

## Risk dimensions
Order/instrument notional; strategy/mission budget; gross/net portfolio exposure; leverage/margin; correlation/concentration; daily/rolling drawdown; loss streak/frequency; spread/volatility/liquidity; session/event; data freshness; broker health; slippage/rejection; account/instrument-specific restrictions.

## ITME lifecycle
Inputs: broker-confirmed position, current market data, original thesis, feature snapshot, strategy version, portfolio state, protection state and execution quality. Output a ManagementProposal: position, action, quantity, reason codes, evidence refs, uncertainty, expiry, policy version and authorization class.

Actions: HOLD, TIGHTEN_PROTECTION, REDUCE, PARTIAL_CLOSE, FULL_CLOSE, SUSPEND_ENTRIES, REQUEST_REASSESSMENT. These are proposals, not broker capabilities. Risk Authority MUST check the exact broker/instrument/account capability before authorization. Capital.com documents DELETE /positions/{dealId} as full close and PUT /positions/{dealId} as protection amendment; no partial-close quantity field is documented. A Capital.com PARTIAL_CLOSE proposal MUST be rejected unless a separately documented supported route and DEMO evidence are approved; it MUST NOT be converted into full close. Reallocation is not a direct action; it is a new intent after risk capacity is recalculated.

## Decision hierarchy
1. Hard safety overrides: stale data, account mismatch, margin emergency, broker disconnect, risk breach, thesis invalidation or missing required protection.
2. Thesis validity: invalidation level, structural break and conflicting evidence.
3. Market context: regime, volatility, liquidity, momentum and structure.
4. Position economics: unrealized P&L, remaining reward/risk, spread, fees, financing and slippage.
5. Portfolio context: correlated exposure, drawdown and competing missions.
6. Select hold/protect/reduce/partial/full close/suspend.

Weighted scoring may rank non-critical evidence but never override hard rules. Calibrate thresholds out-of-sample; do not label heuristic scores as probabilities.

## Trailing protection
Illustrative long candidate: candidate stop = max(previous stop, high watermark − k × ATR). Mirror for shorts. Candidate only: validate tick, minimum/freeze distance, market state, spread, broker support, amendment quota and risk. Internal stop is not broker-side protection.

## Profit protection
Partial close requires valid quantity step and residual risk recalculation. Compare remaining reward with spread, fees, financing and slippage. No arbitrary profit milestones without empirical validation. Stop widening requires separately authorized policy.

## Emergency behavior
Suspend new exposure first. Keep existing positions visible and monitored. Close/reduce only under explicit emergency policy with broker confirmation. Never deactivate, delete, close or disable the broker account. If broker unreachable, display last-known state and uncertainty; never claim closure.

## Validation
Property tests for sizing/rounding; boundary tests for minimum/step/maximum; concurrent reservation tests; state-machine tests for ambiguous submissions, reconciliation outcomes, partial fills and amendments; replay scenarios for gaps, spread expansion, disconnect, stop rejection, margin and correlated shocks; walk-forward management evaluation; demo soak and incident review.


## Canonical position and broker capability references

Position states are owned by [AIR-TRD-POSITION-STATE-001](AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md). Capital.com route/capability facts are owned by [CAPITAL-COM-CAPABILITY-MATRIX.md](../broker/CAPITAL-COM-CAPABILITY-MATRIX.md). Generic risk actions do not imply every broker adapter supports every action.
