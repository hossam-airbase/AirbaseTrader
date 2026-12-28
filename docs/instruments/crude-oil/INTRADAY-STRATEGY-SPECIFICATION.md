# US Crude Oil Intraday Strategy Specification

**Document ID:** ATP-OIL-STRAT-001 | **Version:** 0.1.0-proposed  
**Status:** Candidate research strategies; no calibrated parameters or execution authorization

## 1. Strategy design principles

Strategies are conditional hypotheses, not promised sources of profit. Use a regime classifier to select among trend, breakout and range tactics; otherwise remain flat. Every candidate must account for broker bid/ask, spread, slippage, latency, market gaps, commissions/financing where applicable, daily premium adjustment, rejected orders and the instrument's verified dealing rules.

No strategy may call the broker. It emits a versioned TradeIntent for ITME and Risk Authority.

## 2. Timeframes and session model

| Layer | Candidate resolution | Purpose |
|---|---|---|
| Structural bias | H4 / H1 | Trend, major swing levels, volatility regime |
| Session context | M30 / M15 | Opening range, VWAP context, prior session levels |
| Setup | M5 | Breakout, pullback, range rejection |
| Trigger | M1 or quote stream | Entry timing and spread/quote validation |
| Position supervision | Quote stream + M1/M5 | Stops, invalidation and exit urgency |

M1 is a trigger, not the default source of directional bias. M5 is the primary execution research timeframe. M15/H1 determine context. A strategy may trade less frequently or not at all when conditions are unsuitable.

Use the broker's verified market status and instrument calendar, not a hardcoded generic NYMEX timetable. Session labels (Asia, Europe, US, overlap) are derived from exchange/broker calendar in UTC and rendered in local time with DST-aware conversion. Capital.com CFD availability may differ from the underlying futures exchange.

## 3. Regime classifier

Compute features from closed bars only:
- normalized trend slope: `slope(EMA_fast - EMA_slow) / ATR`;
- ADX or directional efficiency;
- realized volatility and volatility percentile;
- ATR expansion/contraction;
- range efficiency `ER = abs(C_t-C_{t-n}) / sum(abs(C_i-C_{i-1}))`;
- spread percentile and quote freshness;
- session/time-of-day and scheduled event risk.

Candidate states: `TREND_UP`, `TREND_DOWN`, `RANGE`, `VOLATILITY_EXPANSION`, `EVENT_RISK`, `ILLIQUID`, `UNKNOWN`. Use hysteresis/minimum dwell time to reduce regime flicker. Unknown, stale or event-risk states block new entries.

## 4. Strategy families

### S1 — Session opening-range breakout

Purpose: capture directional expansion after a verified liquid session opens.

- Build opening range from the first configurable 15–30 minutes of the selected broker session; parameter selection is research-only.
- Long setup: closed M5 close exceeds opening-range high by a volatility-scaled buffer, spread is below its session percentile limit, and H1/M15 bias is not strongly opposed.
- Short setup: symmetric close below opening-range low.
- Require either a retest/hold or a second-bar confirmation; avoid buying a transient wick.
- Entry uses the executable ask for a long and bid for a short.
- Initial stop beyond the broken range boundary or volatility-based invalidation, whichever is farther while still within risk budget.
- Exit on stop, target, trailing stop, thesis invalidation, session cutoff or data-quality emergency.
- One initial attempt per direction per session; re-entry requires a new setup identity and fresh risk authorization.

### S2 — Trend pullback continuation

Purpose: join an established directional session after retracement.

- H1 regime and M15 structure agree.
- M5 retracement approaches a precomputed trend reference (e.g. EMA/VWAP zone) without invalidating swing structure.
- Trigger on closed M5 reclaim/rejection plus M1/quote confirmation.
- Stop beyond the pullback swing plus volatility buffer.
- Exit on trailing ATR stop, opposing structure break, momentum deterioration, target or session cutoff.
- Disable in low-efficiency/choppy regimes and when spread is elevated.

### S3 — Range mean reversion

Purpose: trade statistically bounded rotation only when range regime is stable.

- Require low directional efficiency, stable ADX/volatility, repeated range boundary tests and no imminent high-impact event.
- Enter only after rejection confirmation near a range extreme; do not fade a confirmed breakout.
- Target VWAP/range midpoint first; optional second target at opposite range edge only with adequate net reward/risk.
- Stop outside the range boundary plus volatility buffer.
- Hard invalidation on regime transition or sustained close outside the range.
- Disable when spread consumes too much of expected move.

### S4 — Volatility expansion continuation

Purpose: trade a confirmed volatility expansion after compression.

- Detect compression using ATR percentile/Bollinger bandwidth over a rolling, walk-forward calibrated window.
- Require a closed-bar expansion and directional confirmation; no prediction of news direction.
- Use reduced initial risk because gap/slippage tails are elevated.
- No entry immediately before scheduled high-impact inventory/OPEC/macro events; event calendar must be sourced, timestamped and quality-rated.
- Exit using volatility-adjusted trailing stop and time stop.

## 5. Common entry and cost model

For a long, simulated entry is ask plus adverse entry slippage; for a short, bid minus adverse slippage. Exit uses the opposite executable side plus adverse exit slippage. Historical bars without bid/ask cannot prove exact execution; use conservative spread/slippage scenarios and label the simulation accordingly.

Expected net reward/risk:

`R_net = (ExpectedGrossMove - EntryCost - ExitCost - Fees - FinancingAdjustments) / InitialRiskCash`

Reject if expected net reward/risk is below a calibrated floor, if spread/ATR is too high, if quote age exceeds policy, or if the trade would cross a prohibited market closure.

## 6. Position sizing

Let `B` be approved risk budget in account currency, `d` stop distance in quote currency per unit, `V` verified cash value per price unit per contract, and `C(q)` estimated round-trip cost. Choose quantity `q` satisfying:

`q * d * V + C(q) <= B`

Also enforce broker minimum/step/maximum, available margin, portfolio exposure, correlated risk and daily loss limits. If contract multiplier, conversion or quantity unit is unverified, quantity is zero and instrument remains discovery-only.

## 7. Round-trip lifecycle

1. Build thesis with regime, setup ID, entry trigger, invalidation, stop, target, time stop and evidence references.
2. ITME validates thesis completeness and freshness.
3. Risk Authority checks budget, portfolio limits, event/session policy, instrument metadata and quote quality; reserves risk atomically.
4. OMS submits only an authorized command; broker confirmation/fill is reconciled.
5. ITME supervises against the original thesis and updated market context.
6. Partial exits, stop amendments and full closes are proposals requiring current risk authorization and OMS dispatch.
7. A position is flat only after broker reconciliation confirms it.
8. Reconcile cash adjustments, fees, spread/slippage and realized P&L.
9. Release unused reservation only after authoritative state transition.

No blind retry after timeout/unknown submission. No position reversal without confirmed closure and a fresh intent.

## 8. Exit policy

Mandatory exit conditions:
- broker-confirmed protective stop/target execution;
- thesis invalidation;
- maximum holding time;
- strategy/session cutoff;
- market closure or verified trading restriction;
- spread/liquidity deterioration beyond hard limit;
- stale/unknown quote state under risk policy;
- daily loss or portfolio drawdown control;
- emergency operator suspension.

Profit protection may move stops only in the favorable direction unless a separately authorized correction is required. Never widen a protective stop merely to avoid realizing a loss. End-of-day flatness is the default research policy; overnight holding is excluded until financing, premium adjustment and overnight gap behavior are separately modeled and approved.

## 9. Strategy evaluation metrics

Report net expectancy per trade, profit factor, Sharpe/Sortino with caveats, max drawdown, time-under-water, tail loss, win/loss distribution, average adverse/favorable excursion, turnover, exposure time, cost-to-gross ratio, slippage, fill/reject rate, session/regime attribution and parameter stability. Include all no-trade periods and rejected signals.
