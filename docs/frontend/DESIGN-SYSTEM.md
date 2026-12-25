# Airbase Trader Pro Design System

**Document ID:** AIR-UX-DS-001  
**Version:** 1.1.0-detailed-design  
**Status:** Proposed design specification; validate tokens in implementation.  
**Owner:** Product Design / Frontend Architecture  
**Last reviewed:** 2026-12-24

## 1. Principles
Command clarity before decoration. The operator immediately sees environment, account, risk state, connectivity and permission to increase exposure. Use high information density with hierarchy, evidence provenance, explicit uncertainty, keyboard-first workflows and accessible pointer/touch equivalents. Never communicate state by color alone.

## 2. Global shell
1. Environment rail: DEMO/LIVE, selected account alias, verification and mismatch warnings.
2. Command header: operating mode, Airbase trading permission, connectivity, market session and incidents.
3. Primary navigation: Command Center, Mission Control, Intelligence, Fleet, Live Terminal, ITME, Portfolio, Risk, Orders, Positions, Charts, Black Box, Analytics, Research, AI, Notifications, Broker, Infrastructure, Settings, Help.
4. Workspace canvas: resizable panels, saved layouts and multi-monitor support.
5. Context inspector: selected instrument/order/position/strategy with evidence and history.
6. Persistent activity/alert center.

## 3. Semantic design tokens
Surface: canvas, panel, elevated, overlay. Text: primary, secondary, muted, inverse. State: success, warning, danger, info, neutral. Market data: bid, ask, up, down, volume. Borders: subtle, strong, focus ring. Spacing scale 4/8/12/16/24/32; radius 4/8/12; tabular numerals for prices and P&L. Palette values must be contrast-tested in light/dark themes. Critical text meets WCAG 2.2 AA; keyboard focus remains visible.

## 4. Component inventory
EnvironmentBadge, AccountSelector, TradingPermissionIndicator, ConnectivityMatrix, DataFreshnessBadge, MarketSessionBadge, RiskBudgetMeter, ExposureBreakdown, DrawdownGauge, QuoteTile, CandleChart, OrderTicket, OrderStateTimeline, FillTable, PositionCard, StrategyStatus, AgentHealth, MissionTimeline, RiskDecisionPanel, ManagementProposalCard, AuditTimeline, EvidenceInspector, ReconciliationDiff, AlertCenter, NotificationPreference, AudioTestControl, EmptyState, LoadingState, StaleState, ErrorBoundary and PermissionDenied.

## 5. Critical interaction semantics
**Trade authorization:** ticket previews instrument, side, quantity, order type, protection, estimated risk, spread, margin and account/environment. Submission creates a proposal. Risk decision and reservation are separate states. Never show optimistic fill.

**Position management:** distinguish broker-confirmed quantity/stop/limit from internal desired protection and ITME recommendation. Proposal shows thesis change, market evidence, risk effect, expiry and authorization requirement. Update confirmed state only after broker response.

**Emergency suspension:** blocks new Airbase-originated exposure. Existing positions remain visible and monitored. Emergency close/reduce follows explicit policy and broker confirmation. Never disable the underlying broker account.

**Stale data:** show age and source. Any workflow depending on stale market/account state blocks exposure increase and explains why. Never display a stale price as live without warning.

## 6. Screen inventory

| Screen | Minimum content |
|---|---|
| Command Center | environment/account, equity age, margin, exposure, drawdown, permission, incidents, orders, positions, fleet |
| Mission Control | missions, strategy assignments, health, limits and operator actions |
| Intelligence | regime, volatility, liquidity, events, correlations and data quality |
| Fleet | strategy versions, scope, health, resources, intents and lifecycle |
| Live Terminal | quote, chart, ticket, risk preview, orders and fills |
| ITME Console | position thesis, health, proposals, protection and decision timeline |
| Portfolio | allocation, exposure, equity, drawdown, attribution and currency |
| Risk & Defense | limits, reservations, utilization, breaches and circuit breakers |
| OMS / Orders | state machine, attempts, broker refs and fills |
| Position Console | confirmed facts, internal projection and reconciliation freshness |
| Charts | multi-timeframe, indicators, drawings, events and execution overlays |
| Black Box | chronological replay, evidence, filters and export |
| Analytics | strategy/portfolio attribution, costs, expectancy and risk-adjusted metrics |
| Research | backtest config, data/cost versions, walk-forward and experiment comparison |
| AI & Agents | models, versions, tool grants, recommendations, drift and evaluation |
| Notifications | severity, dedupe, history, audio/visual preferences and escalation |
| Broker Connections | preserved account refs, environment, capability evidence and health |
| Infrastructure | service health, SLO, queue lag, database, streams and incidents |
| Settings | policy/config versions, access, layouts and preferences |
| Help | manuals describing only deployed behavior |

## 7. Charting specification
Candles/line/area; synchronized crosshair; multi-timeframe; viewport virtualization. Overlays: EMA/SMA, VWAP where meaningful, Bollinger Bands, ATR channels, session levels and support/resistance. Oscillators: RSI, MACD, stochastic, ATR and volume-derived measures. Market structure objects include swing points, trend legs, breaks and ranges; each stores algorithm/version/confidence. Execution overlays include intent, authorization, submitted order, fills, average price, fees, stops, targets, partial exits and ITME changes. Replay uses event time and recorded snapshots; never mix replay/live state without a persistent mode banner. CFD volume must be labeled broker volume or tick volume unless consolidated exchange volume is guaranteed.

## 8. Audio and visual notifications
Classes: SIGNAL, RISK_DECISION, ORDER_SUBMITTED, BROKER_ACKNOWLEDGED, EXECUTION_CONFIRMED, POSITION_PROTECTION_CHANGED, CRITICAL_EXCEPTION. Signal and execution sounds must differ. Audio is configurable, deduplicated, rate-limited and never the sole channel. Permission failures are visible. Critical alerts persist until acknowledged/resolved under policy.

## 9. Accessibility validation
Keyboard navigation, screen-reader names, focus order, non-color severity, reduced motion, scalable text, responsive fallback and WCAG 2.2 AA. Task-test wrong environment detection, stale quote recognition, risk denial, unknown order resolution, exposure suspension and trade reconstruction.


## Command Center implementation contract

The [Command Center and Customizable Trading Workstation Specification](COMMAND-CENTER-AND-WORKSPACE-SPEC.md) is the detailed source for workspace behavior, data provenance, module requirements, one-click action safety, responsive layouts, keyboard accessibility, security and acceptance. Shared components must use the semantic tokens and state distinctions defined here.
