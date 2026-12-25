# Airbase Command Center and Customizable Trading Workstation Specification

**Document ID:** AIRBASE-UX-002  
**Version:** 1.0.1-proposed  
**Status:** Proposed interaction and implementation specification  
**Owner:** Domain I — Command & Control, with Domain VI — Base Operations and Domain VII — Mission Analysis  
**Authority:** SRS, UI Architecture, Design System, API/Event Contracts, Risk Authority, OMS/EMS, AI Governance and Release Governance.

## 1. Product objective

Define a professional, next-generation trading workstation combining a command-center overview with a responsive, high-density terminal optimized for intensive intraday workflows. The UI is an operator interface and read-model client; it is not a financial authority.

Core requirements:
- responsive, modular, consistent, accessible and keyboard-operable;
- high information density with clear hierarchy and controlled visual noise;
- user-configurable layouts, workspaces, watchlists, charts, alerts and shortcuts;
- accurate broker-vs-internal state, freshness and evidence provenance;
- explicit DEMO/LIVE environment and selected-account identity;
- no optimistic order/position state;
- all mutations routed through authorized command APIs and Risk Authority;
- no UI control can bypass backend policy, permissions or release gates.

## 2. Architecture and data flow

```mermaid
flowchart TB
  UI[Web / Desktop / Mobile Workstation] --> BFF[Authenticated UI API / BFF]
  BFF --> Read[Read Models / Query APIs]
  BFF --> Commands[Command Gateway]
  Commands --> IAM[Identity + Policy]
  IAM --> Risk[Risk Authority]
  Risk --> OMS[OMS / EMS]
  OMS --> Adapter[Broker Adapter]
  Adapter --> Broker[Capital.com]
  Broker --> Adapter
  Adapter --> Events[Canonical Events + Evidence]
  Events --> Projections[UI Read Models]
  Projections --> Read
  UI --> Layout[Workspace / Preference Service]
  UI --> Notify[Notification Service]
```

The browser/mobile client must not connect directly to Capital.com. It must not receive API keys, CST or security tokens. Read models are query-optimized projections; command outcomes remain asynchronous and evidence-backed.

### 2.1 UI state classification

Every displayed datum carries a state classification:
- `BROKER_CONFIRMED`: directly supported by broker response/event/transaction evidence;
- `AIRBASE_COMPUTED`: deterministic internal calculation with formula/version;
- `AI_RECOMMENDATION`: model output, never broker fact or authorization;
- `OPERATOR_INPUT`: user-provided value not yet validated;
- `PENDING`: command accepted internally but not confirmed by broker;
- `STALE`: last-known data exceeds freshness threshold;
- `UNKNOWN`: unavailable or conflicting evidence.

Each panel shows source, as-of time, receive time where relevant, freshness, environment/account scope and evidence drill-down. Missing permission, empty result, stale result and service error are distinct UI states.

## 3. Global application shell

1. **Environment rail:** prominent DEMO/LIVE label, account alias, masked reference, identity verification and mismatch warning.
2. **Command header:** operating mode, Airbase trading permission, market session, broker REST/session/stream status, data freshness, risk state and active incidents.
3. **Primary navigation:** 20 modules in section 4.
4. **Workspace canvas:** resizable panel grid, tab groups, dock/undock, saved layouts and multi-monitor workspace profiles.
5. **Context inspector:** selected instrument, strategy, mission, order or position with actions, evidence and history.
6. **Persistent activity/alert center:** order lifecycle, risk decisions, reconciliation and critical incidents.
7. **Global search/command palette:** instrument, order, position, mission, strategy, event and command discovery with permission-aware results.

The environment rail and critical risk/connection state remain visible when navigating modules. No workspace layout may hide or spoof DEMO/LIVE state, risk denial or critical alerts.

## 4. Primary interface modules

| # | Module | Primary capabilities and views |
|---|---|---|
| 1 | Airbase Command Center | Global readiness, selected account, exposure, equity/margin freshness, risk, incidents, orders, positions and fleet summary |
| 2 | Mission Control | Mission lifecycle, objectives, strategy assignments, permissions, capital budgets, approvals and mission event timeline |
| 3 | Market Intelligence Center | Quotes, sessions, regimes, volatility, liquidity, correlations, events, data quality and opportunities |
| 4 | Strategy Fleet Dashboard | Strategy version/digest, deployment, health, resource use, instrument scope, intents, allocation and lifecycle |
| 5 | Live Trading Terminal | Quote ladder/tiles, chart, trade ticket, risk preview, order book where supported, orders, fills and positions |
| 6 | Intelligent Trade Management Console | Position thesis/health, market evidence, ITME proposals, protection state, risk impact and approval timeline |
| 7 | Portfolio and Account Overview | Broker-confirmed balance/equity/margin, P&L, currency, exposure, allocation and reconciliation age |
| 8 | Risk and Defense Center | Limits, utilization, reservations, drawdown, concentration, breaches, circuit breakers and suspension controls |
| 9 | Order Management Console | Canonical and broker order states, command history, attempts, broker references, fills, cancel/amend workflow |
| 10 | Position Management Console | Broker-confirmed position, internal projection, protection, partial exits, costs and reconciliation diff |
| 11 | Advanced Charting Workstation | Multi-chart, multi-timeframe, indicators, drawings, session context, executions and replay overlays |
| 12 | Black Box Trade Analysis | Chronological event reconstruction, evidence provenance, filters, decision context and export |
| 13 | Performance and Analytics Center | Equity/drawdown, expectancy, attribution, costs, slippage, strategy/portfolio risk and benchmark comparison |
| 14 | Strategy Research and Backtesting | Dataset manifests, experiments, parameter studies, walk-forward, simulation and reproducibility |
| 15 | AI Assistant and Agent Control Center | Agent/model registry, context, scoped tools, evaluation, drift, recommendations and approval boundaries |
| 16 | Notifications and Alert Center | Severity, deduplication, source, acknowledgement, escalation, history and channel preferences |
| 17 | Broker and Account Management | Preserved account references, environment, connection/session state, capabilities, permissions and account discovery |
| 18 | System Health and Infrastructure Monitoring | Service/dependency health, queues, latency, event lag, database, streams, SLOs and incidents |
| 19 | Settings and Personalization | User preferences, themes, layouts, shortcuts, policies (read-only unless authorized), security and configuration history |
| 20 | Help, Tooltips and Interactive User Guidance | Contextual help, glossary, onboarding, workflow walkthroughs and version-matched documentation |

A module is not considered complete because a static screen exists. It must define its read models, command APIs, permission matrix, empty/loading/stale/error states, accessibility behavior, telemetry and E2E tests.

## 5. Customizable workspaces

### 5.1 Layout capabilities

- Resizable panels with minimum/maximum constraints and snap/grid behavior.
- Drag-and-drop panel placement, docking, tabbing, splitting and restoration.
- Multiple named workspaces per user, with optional shared team templates.
- Saved layouts, autosave, version history and restore.
- Configurable dashboards and module visibility.
- Multi-monitor support through multiple windows/display targets where the host platform permits; persist monitor identity and geometry, and gracefully recover when a monitor is disconnected.
- Configurable watchlists, groups, sorting, filtering and pinned instruments.
- Favorite instruments and recent instruments.
- Chart templates, indicators, drawings and synchronized crosshairs.
- Personalized alert rules and delivery preferences.
- Custom keyboard shortcuts with conflict detection and discoverability.
- One-click actions subject to permission, preflight, risk and confirmation policy.
- Workspace import/export through versioned, validated JSON; reject executable content and unknown privileged settings.

### 5.2 Workspace data model

```text
Workspace
  workspace_id
  owner_id
  name
  description
  schema_version
  layout_tree
  panel_instances[]
  watchlists[]
  favorites[]
  chart_templates[]
  alert_preferences
  keyboard_bindings[]
  display_preferences
  monitor_profiles[]
  created_at / updated_at
  revision
```

A panel instance has a stable instance ID, module type, versioned configuration, grid/dock placement, visibility, minimized state and optional data scope. Sensitive values (account selection, permissions, secrets, activation tokens) are never serialized into workspace exports.

### 5.3 Import/export contract

- Export is a portable user preference document, not an account or trading configuration backup.
- Include schema version, application version, generated timestamp and checksum.
- Validate size, schema, panel types, URL fields and data scopes on import.
- Sanitize text and reject scripts, HTML event handlers, arbitrary URLs and executable expressions.
- Unknown noncritical panel settings may be ignored with a report; unknown privileged fields must cause import rejection.
- Import never changes broker account, environment, risk policy, permissions or LIVE activation.
- Workspace changes use optimistic concurrency and preserve recoverable revisions.

## 6. Professional workspace presets

| Preset | Default panel composition | Primary workflow |
|---|---|---|
| Scalping | Multi-chart grid, watchlist, spread/freshness, order ticket, order/fill tape, position protection and execution latency | Fast decision support with visible spread, data quality and execution status |
| Intraday momentum | Multi-timeframe charts, regime/volatility, momentum watchlist, event calendar, ITME and risk panel | Identify and manage intraday directional opportunities |
| Discretionary trading | Primary chart, instrument context, trade ticket, risk preview, news/events, positions and orders | Human-directed trading with mandatory risk authorization |
| Autonomous strategy monitoring | Mission status, fleet health, intents, account exposure, reservations, ITME proposals and incidents | Supervise automated strategies without granting them direct execution authority |
| Portfolio defense | Portfolio exposure, correlation, drawdown, margin, concentration, open positions and protection state | Monitor aggregate portfolio risk and capital preservation |

Presets are starting layouts; users can customize and save personal variants. Presets never alter risk policy or grant trading permissions.

## 7. One-click actions and safety semantics

One-click means a concise operator interaction, not removal of authorization. Examples include pause strategy, acknowledge alert, open instrument, cancel a specific working order, request risk preview or request LIVE activation.

Every financial mutation must show:
- environment and exact selected account;
- instrument and canonical/broker symbol;
- side, order type and quantity;
- estimated price, spread, fees and margin where known;
- stop/target and protection semantics;
- maximum loss/risk estimate and applicable limits;
- current quote/account freshness;
- authorization status and expiry;
- expected consequence and reversibility.

The UI may display command-processing labels `PENDING`, `AUTHORIZED`, `DISPATCHED` and `UNKNOWN` for the command workflow only; these are not OMS order states. The Orders screen MUST separately render the canonical OMS state and permitted actions from [ORDER-LIFECYCLE-STATE-MACHINES.md](../trading/ORDER-LIFECYCLE-STATE-MACHINES.md). Privileged EMS diagnostics MUST appear in a separate attempt timeline; `BROKER_ACKNOWLEDGED` means acknowledgement pending confirmation, not a broker-confirmed working order or fill. `PARTIALLY_FILLED`, `FILLED`, `REJECTED` and `CANCELLED` may be shown as order states only after the corresponding broker-evidence-backed OMS transition. The UI must never optimistically show a fill or confirmed stop.

Critical actions require explicit confirmation and, where policy demands, step-up authentication or dual approval. A stale/unknown state blocks the action and explains the blocker. AI suggestions never become commands without authorized user/system workflow.

### 7.1 LIVE activation UX

Provide a prominent **Request LIVE Activation** entry point when the operator is eligible to begin preflight. It opens the gated activation workflow defined in the release specification. It must show blockers, account identity, permits/compliance evidence status, exact scope, risk caps and approvals. Final activation is a separately audited human action. No single click can bypass missing permits, licensing, broker permission, independent review or risk authorization.

The Capital.com LIVE account remains intact and discoverable if Airbase trading permission is disabled, denied or expired.

## 8. Charting workstation requirements

- Multi-chart grid with synchronized symbol/timeframe controls and crosshair.
- Candlestick, line, area and other supported chart types.
- Multi-timeframe navigation, session overlays, zoom/pan and viewport virtualization.
- Indicators: EMA/SMA, VWAP where meaningful, Bollinger Bands, ATR, RSI, MACD, stochastic and volume-derived measures.
- Drawing tools: trend lines, channels, horizontal levels, zones, Fibonacci tools and annotations.
- Market structure overlays must show algorithm/version and confidence.
- Event overlays: economic events, market sessions, broker status and data gaps.
- Execution overlays: intent, risk decision, order, partial/full fills, average price, costs, stop/target and ITME changes.
- Replay mode uses recorded event-time snapshots and a persistent REPLAY banner; never mix replay and live events silently.
- CFD volume must be labeled broker/tick volume unless consolidated exchange volume is guaranteed.
- Chart indicator values and price coordinates use instrument precision and timestamp semantics.

## 9. Notifications and alert center

Classes include market signal, risk decision, order submitted, broker acknowledged, execution confirmed, position protection changed, reconciliation mismatch, connection degraded, permission failure and critical exception.

- Signal, authorization, broker acknowledgement and confirmed execution have distinct visual/audio treatments.
- Critical alerts persist until acknowledged/resolved under policy.
- Deduplicate repeated incidents while retaining occurrence count and evidence.
- Configure sound, visual, desktop/mobile push and escalation independently.
- Audio is never the only channel.
- Quiet hours may suppress noncritical notifications only; not risk-critical alerts.
- Every alert links to the relevant instrument, order, position, mission or incident evidence.

## 10. Accessibility, responsiveness and performance

Target WCAG 2.2 AA for applicable UI surfaces. Validate:
- keyboard navigation and shortcut discoverability;
- semantic labels, roles, focus order and visible focus;
- screen-reader announcements for asynchronous state changes;
- non-color status encoding, contrast and scalable text;
- reduced motion and accessible charts/tables;
- pointer, touch and keyboard equivalents;
- responsive layouts without hiding account/environment/risk state;
- localization-ready number, currency, date and timezone formatting.

Performance targets are provisional until benchmarked: fast local feedback, virtualized dense tables, bounded chart rendering, worker-based expensive calculations and progressive loading. Never block critical risk/connection indicators behind a slow chart or analytics panel.

## 11. Security and privacy

- UI receives short-lived application tokens, never broker API credentials or session headers.
- Backend enforces RBAC/ABAC on every query and command; client-side hiding is not authorization.
- Account identifiers are masked by default and reveal is permission-audited.
- Workspace exports exclude secrets, account credentials, activation grants and privileged policy settings.
- Prevent XSS, CSRF, clickjacking, unsafe URL navigation and import-based code execution.
- Use CSP, secure cookies/token storage, output encoding and dependency scanning appropriate to deployment.
- Audit all financial commands, permission changes, account selection and LIVE activation attempts.
- AI tools operate through scoped backend APIs; no direct DOM or broker access.

## 12. Frontend architecture and implementation boundaries

Recommended modular frontend:
- application shell and route registry;
- design tokens and shared component library;
- workspace/layout engine;
- typed API client and query cache;
- command client with idempotency/correlation;
- event/stream client with reconnect and deduplication;
- charting adapter;
- notification center;
- accessibility and telemetry layer.

Keep domain decisions server-side. UI state is a projection and may be stale; never duplicate risk authority or broker reconciliation logic in client code. Avoid a microfrontend architecture until independent deployment/team boundaries justify its complexity.

## 13. E2E and usability acceptance

Automated/browser tests must cover:
- environment/account mismatch warning and prevention;
- stale account/market data state;
- risk denial and reservation expiry;
- order unknown outcome and reconciliation;
- no optimistic fill;
- emergency suspension preserving account visibility;
- workspace create/save/restore/duplicate/delete;
- drag/resize/dock/undock and monitor-disconnect recovery;
- import/export validation and malicious payload rejection;
- keyboard-only workflows and screen-reader labels;
- alert deduplication and critical persistence;
- permission denial on direct API call despite hidden UI control;
- LIVE activation blocked by each missing gate;
- responsive layouts and chart replay/live mode distinction.

Usability tests should measure task completion, wrong-environment error rate, time to identify risk/data state, alert comprehension and recovery from accidental panel changes. Record representative workflows for scalping, intraday momentum, discretionary and autonomous monitoring.

## 14. Implementation epics

| Epic | Deliverables | Dependencies | Acceptance |
|---|---|---|---|
| UX-01 Shell and identity | app shell, environment rail, auth and route registry | IAM/API contracts | account/environment always visible |
| UX-02 Design system | tokens, typography, semantic components, accessibility primitives | UX-01 | contrast and component tests |
| UX-03 Workspace engine | layout tree, drag/resize/dock, persistence, revisions | UX-01/02 | restore and import/export tests |
| UX-04 Command Center | readiness, account, risk, exposure, incidents | read models | freshness/provenance and E2E |
| UX-05 Trading workflows | terminal, orders, positions, ITME, risk | OMS/Risk/ITME APIs | no optimistic state or bypass |
| UX-06 Market/charting | intelligence, charts, replay, watchlists | market data contracts | data gap and replay tests |
| UX-07 Fleet/research/AI | mission, strategy, backtest, AI control | fleet/research/AI APIs | permission and isolation tests |
| UX-08 Operations/help | health, broker management, settings, guidance | telemetry/docs | operational truth and accessibility |
| UX-09 Hardening | performance, security, usability, responsive/mobile | all | signed UX acceptance dossier |

## 15. Definition of done

A module is complete only when its screen, API/read model, command authorization, permissions, loading/empty/stale/error states, telemetry, accessibility, automated tests, documentation and operational owner are present. A visual prototype alone is `DESIGNED`, not `IMPLEMENTED` or `OPERATIONAL`.

## 16. Related specifications

- [UI architecture](UI-ARCHITECTURE.md)
- [Design system](DESIGN-SYSTEM.md)
- [Broker testing and deployment](../quality/BROKER-TESTING-DEPLOYMENT-SPEC.md)
- [Broker abstraction](../broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md)
- [Release and real-capital gates](../operations/RELEASE-AND-REAL-CAPITAL-GATES.md)
- [API contracts](../interfaces/API-CONTRACTS.md)
- [Event contracts](../interfaces/EVENT-CONTRACTS.md)


## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.1-proposed | 2026-12-25 | Separates command-processing labels, canonical OMS order states and privileged EMS attempt diagnostics; no trading behavior or authorization changed. |
