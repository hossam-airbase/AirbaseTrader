# Frontend Screen Specifications

**Document ID:** AIRBASE-UX-SCR-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed screen-level contract; implementation/E2E and accessibility evidence pending  
**Owner:** Frontend Architecture / Product Experience  
**Last reviewed:** 2026-12-24

## 1. Shared screen contract

Every route declares: route ID; domain owner; allowed roles/scopes; required queries; optional stream topics; command actions; freshness policy; evidence links; responsive variants; accessibility labels; telemetry; and error behavior.

All screens implement states: loading, populated, empty, stale, partial, permission denied, service unavailable, schema incompatible and unknown/conflicting. Never conflate empty with unauthorized or unavailable.

## 2. Screen requirements

| Screen | Required regions and data | Allowed actions | Critical states |
|---|---|---|---|
| Command Center | environment/account, readiness, equity/margin age, exposure, drawdown, permission, incidents, orders/positions | navigate, inspect, authorized suspension request | mismatch, stale account, reconciliation degraded |
| Mission Control | mission state, objective, strategy assignments, artifact digests, grants, budgets, approvals, timeline | create/update mission through authorized API, suspend/revoke request | expired grant, allocation conflict |
| Market Intelligence | quotes, sessions, volatility/regime, events, correlations, data quality | watchlist, chart, research request | delayed/stale/gapped feed |
| Strategy Fleet | version, health, resources, scope, intents, risk decisions, allocation | lifecycle commands per policy | worker quarantined, grant revoked |
| Live Terminal | quote, chart, ticket, risk preview, orders, fills, positions | submit proposal, cancel/amend requests | stale quote, risk denial, submission unknown |
| ITME Console | thesis, position health, evidence, proposal, risk effect, protection truth | approve/reject eligible proposal | recommendation is not authorization |
| Portfolio | broker-confirmed balance/equity/margin, currency, exposure, P&L, reconciliation time | drill down/export authorized report | broker/internal discrepancy |
| Risk & Defense | limits, utilization, reservations, drawdown, concentration, circuit state | request suspension, inspect decision | hard limit, stale risk inputs |
| Orders | canonical order state, linked attempt diagnostics, broker IDs, confirmed fills, reconciliation evidence and freshness | cancel/amend request only when OMS policy permits; retry never exposed for unresolved attempts | submission unknown; acknowledgement pending confirmation; cancel requested vs cancelled; partial-fill race; reconciliation/manual review |
| Positions | broker dealId/position identity, NETTING/HEDGING/UNKNOWN mode, confirmed quantity, protection state, aggregate version, source watermark, freshness and discrepancy | submit Risk-gated reduce/close/protect proposal | close requested vs CLOSED only after broker-confirmed zero and reconciliation |
| Charts | bars/quotes, indicators, drawings, sessions, execution overlays | configure chart, create alert | replay/live mode, gaps, indicator warmup |
| Black Box | event timeline, source authority, correlation, evidence and replay | inspect/export | missing/late/contradictory evidence |
| Analytics | equity curve, drawdown, attribution, costs, slippage, risk metrics | filter/export | provisional vs finalized metrics |
| Research | datasets, config digest, runs, validation, simulation fidelity | launch isolated experiment | lookahead warning, incomplete data |
| AI & Agents | model/agent versions, context source, tool grants, evaluations, recommendations | approve/revoke permitted grants via workflow | model unavailable, unsafe recommendation |
| Notifications | priority, source, occurrence, acknowledgement, delivery, escalation | acknowledge/snooze/preferences | P0/P1 persistent delivery failure |
| Broker Connections | environment, selected account ref, session/stream status, capabilities and evidence | inspect/re-auth request under policy | mismatch; no account lifecycle controls |
| System Health | service health, latency, queues, DB, stream lag, SLO and incidents | authorized operational actions | degraded dependency |
| Settings | profile, theme, layout, shortcuts, preferences and config history | update user preferences | policy/config values read-only unless privileged |
| Help | version-matched docs, glossary, tutorials | search/open docs | warn when docs do not match deployed version |

## 3. Financial command confirmation sheet

Before an exposure-increasing or risk-changing command, render a server-sourced summary with:
- environment and selected account alias/reference;
- instrument canonical ID and broker epic;
- side, order type, quantity and unit;
- price/trigger constraints and validity;
- stop/target values and broker capability semantics;
- quote source, bid/offer, age and delay status;
- estimated notional, margin, costs and max loss with explicit assumptions;
- risk decision, policy version, reservation and authorization expiry;
- exact proposal digest and consequence.

The client must not calculate an authoritative risk result. Preview values are estimates until backend returns a versioned risk evaluation. Confirmation is bound to exact payload digest.

## 4. Screen-level quality gates

- Every route has loading/empty/stale/error/permission/unknown tests.
- Every financial datum includes currency/unit and as-of time.
- Every broker fact has source/evidence reference.
- Every AI recommendation is visually labelled and cannot be mistaken for fact.
- Every mutation action has pending/result states and duplicate-submit protection.
- Critical environment/account/risk indicators persist at all breakpoints.
- Route access is tested with allowed, denied and cross-account identities.


## 5. Canonical order-state presentation

The Orders screen and all order widgets MUST use the OMS/EMS state mapping in [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md). The OMS order is the user-facing lifecycle. EMS attempt state is a separately authorized diagnostic timeline. Do not use broker acknowledgement as a working/fill assertion or a local cancel request as cancellation. An unresolved attempt has no retry action.


## Canonical position state

The Positions screen MUST render states and safe actions from [AIR-TRD-POSITION-STATE-001](../trading/AIR-TRD-POSITION-STATE-001-POSITION-LIFECYCLE-AND-NETTING-HEDGING.md). It MUST NOT use local optimistic state to display CLOSED, flat or ACTIVE_CONFIRMED protection. Broker capability gates apply to partial close; Capital.com partial close is not documented and is not assumed.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Aligns Positions screen fields, state labels and safe actions with canonical position lifecycle. |
