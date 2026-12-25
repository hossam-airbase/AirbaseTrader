# Canonical Instrument and Multi-Asset Domain Model

**Document ID:** AIR-MKT-INSTRUMENT-001  
**Version:** 1.2.0-detailed-design  
**Status:** Extensible domain model; initial production scope remains broker-verified CFD instruments.  
**Owner:** Market Data / Quantitative Domain Engineering  
**Last reviewed:** 2026-12-24

## Design principle
A common instrument identity and market-data contract must not erase economically meaningful differences between asset classes or venues. The model uses a shared identity plus typed contract specifications and capability declarations. Unknown economics are unsupported, not guessed.

## Canonical instrument fields
instrument_id; canonical_symbol; display_name; asset_class; product_type; quote_currency; settlement_currency; underlying_ref; venue_id; trading_session_ref; price_precision; quantity_precision; minimum_quantity; quantity_step; tick_size; listing_status; effective_from/to; metadata_version; provenance.

Broker instrument mapping is separate: broker, environment, account scope if required, broker epic/symbol, broker precision, minimum/step, trading status, capability set, verified_at and evidence_ref.

## Typed contract specifications
- Equity: issuer/share class, currency, lot/odd-lot rules, shortability/borrow and settlement cycle.
- Futures: expiry, activation, multiplier, tick value, underlying, margin and delivery/settlement.
- Options: underlying, expiry, strike, call/put, multiplier, exercise/settlement style and Greeks provenance.
- FX: base, quote, settlement currencies, contract size and value convention.
- CFD: underlying reference, contract multiplier, point value, quote/settlement currency, financing, spread model, trading hours, guaranteed stop or stop-distance capability only when broker verified.
- Crypto spot: base/quote, custody/settlement and venue rules.
- Perpetual: funding interval/rate, margin and liquidation model, no expiry.
- Betting/prediction: event, market, runner/outcome, payoff, settlement source and market-specific matching semantics.
- Tokenized RWA: legal asset reference, issuer, custody, settlement and transfer restrictions.

## Scope discipline
The canonical model can represent these asset classes, but Airbase's initial execution scope is only instruments supported by the selected Capital.com account and API, after official documentation and DEMO verification. Exchange-traded equities, futures, options, betting, prediction markets, tokenized assets and crypto venue execution are future adapter programmes, not promised launch features. CFDs referencing an asset do not confer ownership of the underlying.

## Payoff and valuation interface
Instrument adapter exposes validate_order(), pnl(quantity, entry, exit, side), convert_to_account_currency(amount, timestamped_fx), estimate_margin(), estimate_costs(), valid_quantity() and risk_scenarios(). Methods return provenance, assumptions and freshness. Nonlinear instruments may require full pricing/Greeks models; generic stop-distance sizing is not sufficient.

## Trading capability matrix
Per account + instrument + environment, record order types, TIF, long/short, reduce-only, partial close, protection support, minimum distance, freeze distance, market hours, quantity/price increments, margin and financing. Unknown = unsupported until evidence verifies. Capital.com documents full close by dealId but no partial-close quantity field; partial close is not an enabled capability unless a separate official route and DEMO evidence are accepted.

## Acceptance
Property tests for precision and increments; payoff test vectors per product; currency conversion freshness; metadata revision replay; unsupported capability rejection; broker instrument reconciliation and session-boundary tests.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.2.0-detailed-design | 2026-12-24 | Adds owner metadata and records Capital.com partial-close capability limitation. |
