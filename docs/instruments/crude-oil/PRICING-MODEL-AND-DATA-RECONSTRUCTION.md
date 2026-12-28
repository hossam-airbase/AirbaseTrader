# Pricing Model and Historical Data Reconstruction

**Document ID:** ATP-OIL-DATA-001 | **Version:** 0.1.0-proposed  
**Status:** Research specification; broker contract and DEMO fixture verification pending

## 1. Reverse-engineering objective

Reconstruct the observable Capital.com `OIL_CRUDE` price series and characterize its relationship to underlying WTI futures. Distinguish (A) broker-published CFD prices, (B) underlying futures reference prices, and (C) account-level cash adjustments. These are separate data products and must never be silently substituted for one another.

## 2. Pricing mechanism: evidence versus hypothesis

Capital.com publicly states that its undated commodity spot prices are built from the two nearest futures contracts. For crude oil the underlying exchange reference is NYMEX. It also describes a gradual transition from front contract A to back contract B and a daily cash adjustment intended to offset the price movement associated with the adjustment.

A useful *candidate model* is:

`P_ref(t) = (1-w(t))F_A(t) + w(t)F_B(t)`

where `F_A` and `F_B` are synchronized front- and second-month futures observations and `w(t)` is an unknown roll/interpolation weight. This is a hypothesis for model fitting, not a verified reproduction of Capital.com's proprietary methodology. Do not assume a linear weight, exact reset time, or constant schedule.

Broker executable quotes are separately observed:

`Spread(t) = Ask(t) - Bid(t)`

The relation between a reference series and executable bid/ask may include broker spread and other adjustments. Estimate it empirically; do not hardcode symmetric half-spread or treat midpoint as executable.

## 3. Data products

### 3.1 Broker-native observations

Dataset `CAPITAL_OIL_CRUDE` stores:
- epic, environment, account scope fingerprint (non-secret), instrument mapping revision;
- broker event timestamp, local receive timestamp, request/correlation ID;
- raw response digest and redacted fixture reference;
- bid, offer, available bid/offer quantities where returned;
- OHLC values with explicit price side and bar resolution;
- market status, delay/quality flags, source endpoint and retrieval time;
- completeness, duplicate, out-of-order, gap and revision indicators.

### 3.2 Underlying reference

Dataset `WTI_REFERENCE` stores separately sourced NYMEX futures contract identifiers, expiry/last-trade metadata, front/back designation, bid/ask or trade OHLC, timestamp, timezone, vendor/source and licensing provenance. Continuous futures adjusted series are not a substitute for individual dated contracts when estimating the broker's roll model.

### 3.3 Account adjustments

Dataset `BROKER_CASH_ADJUSTMENTS` stores broker-confirmed transaction entries, amount, currency, booking time, description/type and linked position/instrument where available. Daily premium adjustment must not be inferred solely from a chart gap.

## 4. API acquisition

Candidate documented REST route:

`GET /api/v1/prices/OIL_CRUDE`

Documented query parameters include `resolution`, `max` (up to 1,000), `from` and `to`. Documented resolutions: `MINUTE`, `MINUTE_5`, `MINUTE_15`, `MINUTE_30`, `HOUR`, `HOUR_4`, `DAY`, `WEEK`.

Backfill procedure:
1. Authenticate through the existing environment-scoped Capital.com adapter. Never place credentials or CST/X-SECURITY-TOKEN in notebooks, logs, fixtures or this repository.
2. Discover and verify the exact epic and instrument metadata through market search/details. Do not rely on display name alone.
3. Query bounded UTC windows with `max <= 1000`; advance using the last confirmed broker timestamp and overlap by one bar to detect boundary duplicates.
4. Persist raw redacted response evidence and a SHA-256 digest before normalization.
5. Normalize into typed decimal prices and UTC timestamps; preserve original broker timestamp and bar timestamp convention.
6. Deduplicate by (broker, epic, resolution, price-side, timestamp, source revision); compare overlapping requests for revisions.
7. Record gaps and coverage; never fabricate a bar or interpolate a missing broker observation.
8. Resume from durable checkpoints; apply per-endpoint throttling and bounded retry with jitter. Respect 429 and Retry-After when supplied.
9. Run REST/stream overlap checks and mark discrepancies for investigation rather than overwriting evidence.

**VERIFY_AGAINST_BROKER_SPEC:** exact historical response schema, timestamp field, OHLC side semantics, volume meaning/availability, inclusive/exclusive time boundaries, retention limits, maximum and pagination behavior.

## 5. Streaming capture

Subscribe to `marketData.subscribe` for quote observations and `OHLCMarketData.subscribe` for classic OHLC updates. Capture subscription acknowledgement, event destination, epic, resolution, price type, broker event time and receive time. Heikin-Ashi is visualization-only and MUST NOT feed price execution or P&L logic.

The public documentation describes up to 40 instruments per connection and a slow-consumer close code 4500. The crude-only adapter should still implement bounded queues, heartbeat, reconnect with exponential backoff/jitter, subscription restoration and REST gap recovery.

## 6. Data quality and canonical bars

Required checks:
- OHLC invariant: high >= max(open, close, low); low <= min(open, close, high).
- Ask >= bid; crossed/negative/zero-invalid quotes quarantined.
- timestamps monotonic within source stream; late/out-of-order observations retained as evidence but not silently reordered into an apparently clean feed.
- duplicate and overlapping bars identified.
- expected-session gaps distinguished from outages and exchange breaks.
- DST transitions and broker timezone conversion tested.
- incomplete current candle excluded from closed-bar strategies.
- bid/ask price side explicit; never blend bid and ask OHLC without a documented transformation.

A candle is identified by instrument mapping revision, resolution, timestamp convention, price side, interval start and source. Preserve raw observations alongside normalized bars.

## 7. Pricing model estimation

Where dated futures data and broker observations overlap:
1. Synchronize timestamps with a documented tolerance and align contract expiry calendars.
2. Compute candidate weighted futures prices over a constrained range of `w(t)`.
3. Estimate residual `e(t)=P_broker_mid(t)-P_candidate(t)`.
4. Analyze residuals by time of day, spread regime, rollover date, market closure and volatility.
5. Fit candidate weighting schedules only on a training interval; assess on a later untouched interval.
6. Compare constant, piecewise-linear and calendar-aware roll-weight hypotheses.
7. Report RMSE, MAE, residual bias, tail errors, parameter stability and out-of-sample performance.
8. Test whether cash adjustments offset daily roll-price changes in account transaction data; do not assume they are present in historical price candles.

A good fit is not proof of proprietary formula identity. Publish confidence intervals and alternative explanations.

## 8. Coverage and reconstruction report

Every backfill produces a manifest:
- start/end requested and observed;
- resolution, number of bars, unique timestamps;
- missing intervals and expected closures;
- first/last timestamps and maximum gap;
- overlap conflict count;
- bid/ask availability and price-side metadata;
- source API/document revision, adapter build and evidence hashes;
- retention boundary and unresolved questions.

Acceptance requires reproducible data lineage, no fabricated observations, deterministic normalization and explicit limitations.
