# Financial Risk Authority and Intelligent Trade Management

## Authority
Risk service is deterministic and independent of strategies, AI and ITME. It owns policies, reservations and approval/denial. AI may explain or recommend; it cannot alter limits, reserve capacity or route orders.

## Position sizing
For a linear instrument, approximate:
- risk per unit = absolute(entry − stop) × contract value per price unit + estimated costs
- raw quantity = risk budget / risk per unit
- valid quantity = round down to broker size step, then verify minimum size, margin, currency conversion, exposure and concentration.

For nonlinear products or broker-specific contract calculations, use verified broker valuation, not this approximation. If stop distance is invalid or cost assumptions exceed policy tolerance, reject. Risk budget may be equity × risk fraction only when equity source, currency, open risk and drawdown scaling are explicit.

## Atomic reservation
In one serializable/equivalently safe transaction: lock/version portfolio risk aggregate; calculate committed and reserved risk; check all limits; insert unique reservation linked to intent; update aggregate version; commit decision and outbox event. Redis lock alone is insufficient. Reservation expiry must reconcile whether broker order/position exists before release.

## Risk dimensions
Order/instrument notional; strategy/mission budget; gross/net portfolio exposure; leverage/margin; correlation/concentration; daily/rolling drawdown; loss streak/frequency; spread/volatility/liquidity; session/event; data freshness; broker health; slippage/rejection; account/instrument-specific restrictions.

## ITME lifecycle
Inputs: broker-confirmed position, current market data, original thesis, feature snapshot, strategy version, portfolio state, protection state and execution quality. Output a ManagementProposal: position, action, quantity, reason codes, evidence refs, uncertainty, expiry, policy version and authorization class.

Actions: HOLD, TIGHTEN_PROTECTION, REDUCE, PARTIAL_CLOSE, FULL_CLOSE, SUSPEND_ENTRIES, REQUEST_REASSESSMENT. Reallocation is not a direct action; it is a new intent after risk capacity is recalculated.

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
Suspend new exposure first. Keep existing positions visible and monitored. Close/reduce only under explicit emergency policy with broker confirmation. Never deactivate broker account. If broker unreachable, display last-known state and uncertainty; never claim closure.

## Validation
Property tests for sizing/rounding; concurrent reservation tests; state-machine tests for partial fills/amendments; replay scenarios for gaps, spread expansion, disconnect, stop rejection, margin and correlated shocks; walk-forward management evaluation; demo soak and incident review.
