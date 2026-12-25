# Market Data Catalog and Ingestion Specification

**Document ID:** AIR-MKT-CATALOG-001  
**Version:** 1.2.0-detailed-design  
**Status:** Proposed data contract.  
**Owner:** Market Data / Data Platform Engineering  
**Last reviewed:** 2026-12-24

## Catalog responsibilities
Catalog stores immutable, versioned datasets and metadata for quotes, trades, bars, order-book snapshots/deltas where provided, instrument definitions, sessions, corporate actions where relevant, funding/financing and broker-specific observations. It supports replay, research, audit and backtesting.

## Dataset manifest
dataset_id; provider; venue; instrument mapping; data type; timeframe; event-time range; receive-time range; timezone/calendar; schema version; price/volume units; quote convention; volume semantics; sequence availability; correction policy; completeness/gap report; raw object references; normalized object references; ingestion software commit; checksum; license/retention terms.

## Ingestion pipeline
Source adapter -> raw immutable capture -> validation/normalization -> deduplication and sequence/gap checks -> catalog manifest -> feature/aggregation consumers. Preserve raw payload evidence with redaction. Corrections create a new dataset revision; never overwrite prior research inputs.

## Quality checks
Timestamp monotonicity per source where expected; duplicate IDs; crossed/locked quotes; bid/ask inversion; invalid OHLC; impossible price/quantity; missing intervals; outlier spread; session calendar mismatch; unit mismatch; stale feed; sequence gaps. Quarantine suspect partitions and expose quality score/reasons.

## Data semantics
Always label source and whether volume is exchange-reported, broker-reported or tick count. CFD tick volume is not consolidated exchange volume. Store bid and ask separately where supplied; midpoint is derived. Bars specify price basis and whether bid/ask/mid/last. Do not silently mix feeds or price bases in a backtest.

## Retention and licensing
Retention, redistribution and derived-data rights are provider-specific and require legal review. Dataset access controls and export policies reflect license. Never assume public API access grants redistribution rights.

## Acceptance
Golden fixture normalization; daylight-saving/session boundary; out-of-order and correction; gap detection; unit validation; dataset checksum and reproducible reload; source attribution; stale-feed quarantine.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.2.0-detailed-design | 2026-12-24 | Adds owner/review metadata and reinforces immutable dataset provenance and gap/correction evidence. |
