# Crude Oil Engine Architecture and Domain Contracts

**Document ID:** ATP-OIL-ARCH-001 | **Version:** 0.1.0-proposed  
**Status:** Proposed; implementation must reuse canonical Airbase contracts

## 1. Bounded context

Crude Oil Strategy Domain owns OIL_CRUDE-specific configuration, session templates, feature recipes, setup detection, thesis construction and strategy performance attribution. It does not own broker connectivity, authoritative prices, capital reservations, order state, fills, positions or account lifecycle.

Reuse:
- Capital.com adapter and session coordinator;
- instrument registry and market-data ingestion;
- event bus, historical store and feature pipeline;
- strategy SDK/runtime and Trade Intent Gateway;
- ITME, Risk Authority and atomic reservation service;
- OMS/EMS, broker reconciliation, financial ledger and audit journal;
- backtest/simulation and observability.

## 2. Logical flow

`Capital.com REST/WS + WTI reference → Raw Evidence → Normalized Market Data → Features/Regime → Strategy Candidate → TradeIntent → ITME → Risk Authority → OMS/EMS → Broker Adapter → Reconciliation → Position/Ledger → ITME`

AI may explain or rank evidence within its assigned permission. AI is not the risk authority and cannot submit orders, change risk policy, choose a broker account or bypass the Trade Intent Gateway.

## 3. Components

| Component | Responsibility | Authority |
|---|---|---|
| Oil Instrument Profile | Versioned epic, dealing rules, calendar and cost metadata | Configuration only |
| Price Reconstruction Research | Candidate futures roll/basis model and residual analysis | Research only |
| Oil Data Quality Monitor | Quote/bar freshness, gaps, spread and divergence | May mark feed unhealthy |
| Oil Feature Set | ATR, VWAP, EMA, structure, efficiency, volatility | Derived observations |
| Regime Classifier | Trend/range/expansion/event/unknown | Classification only |
| Session Orchestrator | Calendar-aware session state and cutoff events | Schedule only |
| Strategy Runtime | Evaluate authorized strategy versions | TradeIntent only |
| ITME | Thesis validation and position supervision | Proposal only |
| Risk Authority | Final risk and reservation decision | Authoritative |
| OMS/EMS | Idempotent order dispatch and lifecycle | Execution |
| Reconciler/Ledger | Broker-confirmed fills, position and cash state | Accounting truth |

Start as a modular domain inside the existing runtime. Split services only when measured availability, throughput, isolation or team ownership justifies it.

## 4. Core data contracts

### OilInstrumentProfile
- `instrument_id`, `broker_id`, `epic`, `environment_scope`, `mapping_revision`;
- `quote_currency`, `price_precision`, `tick_size`, `quantity_unit`, `contract_multiplier`;
- `min_quantity`, `quantity_step`, `max_quantity`;
- `market_calendar_ref`, `session_rules_revision`, `roll_adjustment_metadata_ref`;
- `verified_at`, `evidence_digest`, `status`.

### OilMarketSnapshot
- `snapshot_id`, `epic`, `bid`, `ask`, `mid`, `spread`;
- `broker_event_time`, `received_at`, `quote_age_ms`, `quality`, `delay_status`;
- `bar_resolution`, `bar_timestamp`, `price_side`, `closed_bar`;
- `instrument_mapping_revision`, `source_evidence_ref`.

### OilTradeIntent
- `intent_id`, `strategy_id/version`, `setup_id`, `thesis_ref`;
- `instrument_id`, `side`, `entry_type`, `entry_condition`;
- `invalidation_condition`, `stop_model`, `target_model`, `time_stop`;
- `risk_budget_request`, `expected_cost_model_ref`, `market_snapshot_ref`;
- `expiry`, `environment`, `operator_selected_account_ref`, `correlation_id`.

All monetary values, prices and quantities use decimal-safe domain types; JSON boundaries serialize decimals as strings. Timestamps are UTC instants; exchange-local/session labels are derived from versioned timezone-aware calendars.

## 5. Event taxonomy

Candidate events:
- `OilQuoteObserved`, `OilBarClosed`, `OilDataQualityChanged`;
- `OilRegimeChanged`, `OilSessionStateChanged`, `OilEventRiskWindowChanged`;
- `OilSetupDetected`, `OilTradeIntentProposed`, `OilThesisInvalidated`;
- `RiskAuthorizationGranted/Denied`, `RiskReservationCreated/Released`;
- canonical OMS order/fill/position events;
- `BrokerCashAdjustmentObserved`, `OilTradeOutcomeRecorded`.

Events are versioned, immutable and idempotently consumed. Include event ID, aggregate ID, schema version, source/occurred/recorded timestamps, correlation/causation IDs and payload digest. Do not publish secrets or raw account identifiers.

## 6. Deterministic research and replay

Every feature/strategy decision must be reproducible from:
- immutable market-data snapshot and evidence manifest;
- instrument/calendar/strategy/config versions;
- feature warm-up and missing-data policy;
- deterministic event ordering and clock;
- explicit cost/slippage model;
- code commit and dependency lockfile;
- random seed where stochastic methods are used.

Backtests must not use future data, unfinished bars, future calendar revisions or post-close adjustments unavailable at decision time. Model broker latency and order state; do not assume every stop/limit fills at its trigger price.

## 7. Failure handling

- Stale/crossed/unknown quote: block new entries; alert; preserve open-position monitoring with conservative fallback.
- REST/stream divergence: quarantine affected interval and reconcile.
- Missing instrument metadata: discovery-only; quantity zero.
- Unknown order outcome: reconcile before retry.
- Risk service unavailable: deny new exposure.
- OMS/broker disconnected: no optimistic local fills; raise degraded state and follow existing recovery runbook.
- Strategy crash: no direct broker impact; supervisor fences strategy and preserves existing positions.
- Calendar uncertainty or market closed: no new entries.
- Emergency suspend: stop new exposure and apply existing authorized position policy; never disable/close broker accounts.

## 8. Security boundary

Only the broker adapter resolves Capital.com secrets. Strategy and AI runtimes have no broker network egress. All write operations are centrally allowlisted behind Risk Authority and OMS. This research package adds no credential handling, broker mutation endpoint, or live permission.
