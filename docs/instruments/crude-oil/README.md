# ATP-OIL-RE-001 — US Crude Oil Spot Instrument Programme

**Status:** Proposed engineering package; research-only  
**Instrument:** Capital.com US Crude Oil Spot, epic `OIL_CRUDE`  
**Repository:** Airbase Trader Pro  
**Branch:** `docs/atp-oil-re-001`  
**Scope:** Broker-price reverse engineering, historical-data reconstruction, intraday strategy research and implementation contracts.

## 1. Mission

Create a dedicated crude-oil instrument domain that reuses Airbase's existing Capital.com adapter, market-data platform, feature pipeline, strategy runtime, ITME, Risk Authority, OMS/EMS, reconciliation, ledger and backtesting systems. This package specifies the instrument-specific layer; it does not create a parallel trading platform.

## 2. Current evidence and limits

- Capital.com identifies `OIL_CRUDE` in its public WebSocket market-data example.
- The public API documents `GET /api/v1/prices/{epic}`, resolutions `MINUTE`, `MINUTE_5`, `MINUTE_15`, `MINUTE_30`, `HOUR`, `HOUR_4`, `DAY`, `WEEK`, and a maximum of 1,000 observations per response.
- The public WebSocket documentation describes `marketData.subscribe` and `OHLCMarketData.subscribe`; OHLC supports classic and Heikin-Ashi bars. Classic bars are mandatory for research and execution signals.
- Capital.com describes its undated US crude spot price as constructed from the two nearest NYMEX futures contracts, with daily price/cash adjustment mechanics.
- These public facts do not establish the exact broker interpolation schedule, complete historical retention, historical bid/ask availability, exact quote/bar side semantics, current account eligibility or the current instrument dealing parameters.

All broker-specific implementation facts remain **VERIFY_AGAINST_BROKER_SPEC** until pinned official documentation and controlled DEMO fixtures prove them.

## 3. Documents

| Document | Purpose |
| [Protected extraction runbook](EXTRACTION-RUNBOOK.md) | DEMO-only, method-allowlisted historical data extraction workflow and artifact handling |
|---|---|
| [Pricing model and data reconstruction](PRICING-MODEL-AND-DATA-RECONSTRUCTION.md) | Broker price formation hypotheses, REST/stream capture, historical backfill and data quality |
| [Intraday strategy specification](INTRADAY-STRATEGY-SPECIFICATION.md) | Session-aware strategy families, formulas, entry/exit and risk sizing |
| [Engine architecture and contracts](ENGINE-ARCHITECTURE-AND-CONTRACTS.md) | Components, event flow, domain models and interfaces |
| [Validation and rollout](VALIDATION-AND-ROLLOUT.md) | Research methodology, acceptance gates, operational controls and phased delivery |

## 4. Extraction implementation

A dispatch-only GitHub Actions workflow, standard-library Python extraction worker and offline analysis script (`scripts/analyze_oil_crude_history.py`) are provided. The worker permits only session bootstrap and GET account/session/history reads, verifies the operator-selected active DEMO account without switching accounts, and supports `from_utc=auto` retention probing. No actual broker extraction has yet been run; the first run must validate secret names, account response schema, OIL_CRUDE history coverage and artifact integrity. See [Extraction Runbook](EXTRACTION-RUNBOOK.md).

## 5. Non-goals

- No guaranteed return, win rate or profit target.
- No claim that spot CFD prices equal a single NYMEX futures contract.
- No invented historical observations or synthetic gap-filling.
- No order submission, account switching, credential rotation or account lifecycle operation in this programme.
- No production strategy activation or LIVE authorization.

## 6. Status vocabulary

Specified, implemented, tested, integrated, operational and production-approved are distinct states. This package is **specified only** until implementation evidence is attached.

## 6. Safety invariants

1. Strategy and AI workers cannot access broker credentials or call broker endpoints.
2. Risk Authority is the only authority for exposure-increasing actions.
3. OMS/EMS acts only on scoped, current authorization.
4. Unknown broker outcomes are reconciled before retry.
5. Stale, crossed, delayed or incomplete market data blocks new exposure.
6. Emergency suspension blocks new Airbase exposure but never disables, deletes, deactivates or closes Capital.com DEMO or LIVE accounts.
7. Account selection remains explicit and operator-controlled; never auto-select an account.
8. Research, backtest and paper states cannot silently promote into DEMO execution or LIVE.

## 7. External references

- Capital.com Public API: https://open-api.capital.com/
- Capital.com US Crude Oil Spot pricing: https://capital.com/en-int/markets/commodities/us-crude-oil-spot-vip-commodity
- Capital.com explanation of market pricing: https://capital.com/en-int/about-us/how-our-markets-are-priced
- Capital.com daily premium adjustment explanation: https://help.capital.com/hc/en-us/articles/39658300677138-Daily-Premium-Adjustment-DPA-how-we-price-spot-commodities-and-the-VIX
- Capital.com crude-oil market guide: https://capital.com/en-int/learn/market-guides/trade-us-crude-oil

**Version:** 0.1.0-proposed | **Document ID:** ATP-OIL-RE-001
