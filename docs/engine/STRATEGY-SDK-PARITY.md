# Strategy SDK and Research-to-Live Parity

**Document ID:** AIR-ENG-SDK-001  
**Version:** 1.1.0-detailed-design  
**Status:** Proposed SDK contract.  
**Owner:** Strategy Runtime / Quantitative Engineering  
**Last reviewed:** 2026-12-24

## Strategy contract
A strategy is a versioned artifact with deterministic lifecycle handlers:
- on_start(context)
- on_instrument(instrument)
- on_quote(quote)
- on_trade(trade)
- on_bar(bar)
- on_timer(timer_event)
- on_order_event(order_event)
- on_execution(execution_event)
- on_position(position_snapshot) — broker-reconciled position projection with position ID, aggregate version, source watermark, account mode and freshness; read-only
- on_stop(reason)

Exact handlers depend on subscription capabilities. Handler input is immutable, typed and timestamped. Context exposes clock, approved market-data views, strategy-local state, configuration and intent submission port. No direct network, filesystem, database, secrets or broker client access by default.

## Same interface across modes
The same strategy artifact and handler semantics are used in historical replay, backtest, simulation and live. Environment-specific adapters supply market data and execution sinks. The strategy must not branch on hidden environment details; explicit capabilities and policy are injected. A parity test runs identical fixture sequences against replay and simulation and compares intents and state digests.

Live parity is semantic, not an assertion that live fills equal simulated fills. Real venues introduce latency, liquidity, rejection, gaps and partial execution that must be modeled and measured.

## Intent-only API
Strategy may emit TradeIntentProposal with instrument, side, desired quantity or sizing hint, order preference, stop/target proposal, thesis reference, expiry and rationale. Intent Gateway validates it. Risk Authority calculates/approves final quantity and reserves capacity. Strategy cannot call OMS dispatch or broker adapter.

## Strategy manifest
Required: strategy_id, semantic version, artifact digest, SDK compatibility range, entrypoint, supported instruments/asset classes, required data types/timeframes, parameters schema, resource budget, permissions, risk profile reference, deterministic/randomness declaration, owner, license and test evidence.

## Sandboxing
Default deny outbound network, broker secrets, arbitrary subprocess and unrestricted filesystem. Enforce CPU, memory, wall-clock, event-rate and restart limits. Separate worker process/container for untrusted/community strategies. Strategy crash quarantines the strategy and records last event/sequence; it must not take down risk/OMS.

## Rust and Python options
Rust strategy implements typed native trait and is compiled/pinned with engine ABI. Python strategy uses versioned SDK and Rust-backed model types. FFI boundary validates all values. Use process isolation for Python workloads where failure isolation or untrusted code demands it; in-process embedding is allowed only after threat/performance review.

## Configuration and parameter search
Configurations are immutable, schema-validated and content-addressed. Parameter sweep stores every trial and dataset/model digest. Prevent leakage by chronological splits, purging/embargo where labels overlap, and untouched final test. Never promote based solely on in-sample best score.

## Lifecycle
DRAFT -> VALIDATING -> APPROVED -> DEPLOYED -> RUNNING -> PAUSED/QUARANTINED -> RETIRED. Every transition records actor, reason, artifact/config digest and approval. Deployment is scoped to environment/account/instrument/mission and risk budget.

## Acceptance
API compatibility tests across modes; deterministic fixture replay; malicious strategy sandbox tests; CPU/memory exhaustion; event flood; worker crash/restart; no credential access; intent-only permission tests; version rollback and artifact provenance.