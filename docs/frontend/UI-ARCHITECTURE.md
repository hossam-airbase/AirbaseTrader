# Frontend Information Architecture and Screen Inventory

**Document ID:** AIRBASE-UX-ARCH-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed frontend architecture; implementation and E2E evidence pending  
**Owner:** Frontend Architecture / Product Experience  
**Last reviewed:** 2026-12-24

## Design principles
Prioritize operational state, precision and recoverability. Critical status must use text/icon as well as color. Every financial action displays account, environment, instrument, side, size, risk and confirmation status.

## Screen inventory
1. Command Center — readiness, connectivity, exposure, incidents.
2. Mission Control — scope, authorization, budget and lifecycle.
3. Market Intelligence — quotes, regime, features and data quality.
4. Strategy Fleet — version, health, allocation and permissions.
5. Live Trading Terminal — chart, ticket, orders and positions.
6. ITME Console — thesis, evidence, management proposal and status.
7. Portfolio & Accounts — equity, margin, P&L and reconciliation timestamp.
8. Risk & Defense — limits, reservations, drawdown and circuit state.
9. Orders — canonical/broker state, fills and references.
10. Positions — broker position, internal projection and protection.
11. Advanced Charts — multi-timeframe, indicators, overlays and provenance.
12. Black Box — chronological trade reconstruction and evidence.
13. Analytics — equity, drawdown, expectancy and attribution.
14. Research & Backtesting — datasets, experiments and walk-forward.
15. AI & Agents — models, scope, tools, evaluation and drift.
16. Notifications — priority, event, source and history.
17. Broker Connections — environment, session, accounts and capabilities.
18. System Health — services, queues, latency and incidents.
19. Settings — preferences, policies and versioned configuration.
20. Help & Guidance — contextual documentation and tutorials.

## Workspace presets
- Scalping: multi-chart, spread/data quality, order/position controls, execution telemetry.
- Intraday momentum: multi-timeframe structure, regime, watchlist and ITME.
- Discretionary: chart, trade ticket, risk preview and event context.
- Autonomous fleet: mission/fleet health, exposure, risk reservations and incidents.
- Portfolio defense: correlation, drawdown, margin, concentration and protection.

## Interaction contracts
Resizable panels and saved layouts are user-versioned. Drag/drop cannot obscure critical confirmations. One-click actions still require authoritative risk result. Audio distinguishes signal, authorization, acknowledgement and confirmed fill. Critical alerts persist. Responsive layouts preserve environment/account/risk context. Accessibility includes keyboard operation, focus, semantic labels, contrast and non-color state cues.

## Design tokens
Use semantic tokens: surface, elevated surface, primary/muted text, border, positive, negative, warning, critical, info, execution pending/confirmed and risk reserved. Light/dark themes share token names. Avoid hardcoded colors in business logic.

## Data states
Every panel shows source and last update. Distinguish empty data from missing permission. Preserve last known value with stale marker where safe. Error state explains cause and retry semantics without secrets. Broker/internal divergence is explicit.


## Detailed command-center and workspace specification

The complete module behavior, data-state taxonomy, API architecture, customizable workspace model, import/export safety, one-click action semantics, LIVE activation workflow, charting, notifications, accessibility, E2E validation and implementation epics are specified in [Command Center and Customizable Trading Workstation Specification](COMMAND-CENTER-AND-WORKSPACE-SPEC.md). This document remains the concise screen inventory.


## Canonical position state authority

Position screens, panels, charts and command previews consume AIR-TRD-POSITION-STATE-001 projections and AIR-EVT-POS-001..008 facts. UI state is read-only and cannot declare broker position closure, active protection or broker account mode from local intent/acknowledgement.
