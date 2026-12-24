# Capital.com Instrument Mapping and Market Data Specification

**Document ID:** AIRBASE-BRK-MKT-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed instrument/market-data mapping; official schema and DEMO fixtures require verification  
**Owner:** Broker Integration / Market Data Engineering  
**Last reviewed:** 2026-12-24

## 1. Instrument identity

A display symbol is not a unique key. Canonical identity is Airbase instrument ID plus a versioned broker mapping:
- broker ID and environment;
- broker epic (exact broker key);
- canonical instrument ID;
- account scope where product eligibility differs;
- asset class/product type;
- quote/base/settlement currencies;
- contract multiplier/size and quantity unit;
- price precision, tick size and quote side convention;
- minimum, maximum and step size;
- market status, session calendar, expiry/roll rules;
- margin factor and financing/cost metadata where supplied;
- supported order types and protection capabilities;
- source, official spec revision, evidence digest, observed_at and verified_at.

Do not infer missing metadata from symbol names, another account, another environment or another instrument. If a risk-relevant field is missing or stale, instrument status is `DISCOVERY_ONLY`, not tradable.

## 2. Mapping lifecycle

`DISCOVERED → NORMALIZED → VERIFIED → ACTIVE`; any material broker metadata change moves the mapping to `REVALIDATION_REQUIRED`; contradiction or failed validation moves it to `QUARANTINED`.

Mapping changes are immutable versions. Existing orders retain the mapping revision used at authorization. New intents require current revision. Never rewrite history after an epic or contract specification changes.

## 3. Quote contract

Canonical quote:
```json
{
  "instrument_id": "uuid",
  "broker_epic": "VERIFIED_EPIC",
  "bid": "123.40",
  "offer": "123.42",
  "currency": "USD",
  "broker_event_time": "2026-12-24T12:00:00.000Z",
  "received_at": "2026-12-24T12:00:00.018Z",
  "delay_status": "REALTIME",
  "quality": "VALID",
  "source": "CAPITAL_COM_WEBSOCKET",
  "mapping_revision": "sha256:..."
}
```

Bid and offer are distinct; spread is computed as offer minus bid only after validating quote semantics. Store broker event time and receive time separately. Never convert absent/invalid prices to zero.

## 4. Historical bars

Normalize timeframe, start/end semantics, timezone, bar timestamp convention (open vs close), OHLC price side, volume availability and completeness. Historical bars must retain source and retrieval time, pagination/cursor and data-quality flags. Detect duplicate bars, gaps, out-of-order timestamps and revisions. Do not backfill a missing interval with fabricated values.

The public API documentation currently lists historical resolutions and a 1,000-bar response maximum; verify the exact supported resolutions, request parameters, pagination behavior and maximum at implementation.

## 5. Streaming data

WebSocket is the low-latency path; REST snapshots/history are used for recovery/backfill. Documented subscriptions include `marketData.subscribe` and `OHLCMarketData.subscribe`, each currently described with a maximum of 40 instruments per connection. Shard subscriptions when required and retain per-connection subscription manifests.

For each stream:
- authenticate with current session credentials exactly as documented;
- correlate subscribe requests and acknowledgements;
- validate destination, payload schema, instrument scope and token binding;
- send heartbeat/ping at a conservative interval below documented idle closure;
- track last message, last quote per instrument, queue depth and freshness;
- handle close/reason codes including documented slow-consumer close code `4500`;
- reconnect with exponential backoff + jitter and restore subscriptions;
- REST-backfill gaps before declaring stream healthy;
- mark gaps and uncertain periods explicitly;
- coalesce only high-rate replaceable quote updates; never silently drop execution/order/position events.

## 6. Freshness policy

Freshness thresholds are strategy/timeframe/risk-policy parameters, not hard-coded broker assumptions. Market data must retain broker source time, receive time, sequence and quality flags; missing or delayed values remain explicit gaps and MUST NOT be synthetically backfilled as broker-confirmed observations. Risk Authority receives a typed freshness assessment. If quote age exceeds threshold, timestamps are inconsistent, data is delayed or the stream is recovering, new exposure is denied. Existing position monitoring continues with stale-state warnings and conservative management rules.

## 7. Test vectors

Test epic collision, mapping revision change, price precision, quantity step, bid/offer inversion, crossed market, delayed quote, duplicate/out-of-order tick, missing timestamp, daylight-saving transition, market closure, historical gap, WebSocket reconnect, 40-instrument limit, slow consumer, subscription restore and REST/stream divergence. Keep source fixture digests and test-run IDs.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds review metadata and strengthens source-time/freshness and no-synthetic-market-fact requirements. |
