# Airbase Frontend Component Library Specification

**Document ID:** AIRBASE-UX-COMP-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed reusable component contract; implementation and visual/accessibility tests pending  
**Owner:** Frontend Platform / Design Systems  
**Last reviewed:** 2026-12-24

## 1. Component tiers

- **Tier 0 primitives:** Button, IconButton, TextField, NumberField, Select, Checkbox, Radio, Switch, Tooltip, Dialog, Drawer, Popover, Tabs, Menu, Table, Badge, Skeleton, Toast, Divider, VisuallyHidden.
- **Tier 1 layout:** AppShell, EnvironmentRail, CommandHeader, NavigationTree, WorkspaceGrid, DockPanel, SplitPane, ContextInspector, AlertTray, ResponsiveStack.
- **Tier 2 domain components:** AccountIdentity, TradingPermission, ConnectivityMatrix, FreshnessIndicator, RiskBudget, ExposureBreakdown, QuoteTile, PriceLadder, OrderTicket, RiskPreview, OrderTimeline, FillTable, PositionSummary, ProtectionStatus, ReconciliationDiff, StrategyHealth, MissionTimeline, AgentStatus, EvidenceTimeline, PnLMetric.
- **Tier 3 composites:** CommandCenterDashboard, LiveTerminal, RiskDefenseConsole, PortfolioOverview, ITMEWorkbench, BrokerConnectionPanel, BlackBoxReconstruction, ResearchExperimentView.

## 2. Component contract

Each component declares:
- stable public API and typed props;
- controlled/uncontrolled behavior;
- semantic HTML and ARIA contract;
- keyboard interactions;
- loading/empty/error/stale/disabled states;
- design token dependencies;
- data provenance and source timestamp if domain data;
- telemetry events;
- unit/visual/accessibility test coverage;
- owner and deprecation policy.

Do not expose mutable domain aggregates as component props. Pass immutable view models and action callbacks that dispatch typed commands.

## 3. Domain component semantics

### EnvironmentRail
Always visible; displays environment, account alias/masked reference, identity verification and mismatch. No account switching action is embedded in a generic dropdown. Selection of an existing account reference is a deliberate, audited context change and must re-query/revalidate all dependent state.

### FreshnessIndicator
Inputs: source, observedAt, receivedAt, threshold, status, environment and account scope. Outputs human-readable age and machine-readable freshness. Color is supplementary. Unknown timestamp means UNKNOWN, not fresh.

### RiskPreview
Shows backend risk evaluation ID, policy version, decision, limits, reservation status and expiry. Client estimates are separately labelled. No client-side override prop.

### OrderTimeline
Renders proposal → risk decision → reservation → dispatch → broker acknowledgement → execution/fills → reconciled position. Missing stages are not fabricated; unknown states are explicit.

### ProtectionStatus
Displays desired, submitted, acknowledged and broker-confirmed protection independently, with verification time. It never infers protection from a chart line.

### PnLMetric
Requires decimal-string value, currency, realized/unrealized/provisional classification, source and as-of timestamp. Do not aggregate currencies without a versioned FX conversion source.

### EvidenceTimeline
Preserves event order, source authority, event/ingest times, correction links and evidence IDs. Corrections append; original events remain inspectable.

## 4. Composition and styling rules

- Components consume semantic tokens only; no hard-coded hex values in feature modules.
- Avoid nested interactive controls and clickable non-semantic containers.
- Use tabular numerals for price, quantity, time and P&L.
- Tables support sorting, filtering, pagination/virtualization and accessible row/column headers.
- Charts provide accessible tabular summaries and keyboard navigation for key points.
- Critical alerts are not dismissed by ordinary toast timeout.
- Component variants are finite and documented; avoid boolean-prop explosion.

## 5. Governance

Publish versioned package artifacts, changelog, visual regression snapshots, accessibility report and migration notes. Breaking public API changes require major version; deprecations include removal target and codemod where practical. A component is not reusable merely because it appears in multiple screens; domain semantics must remain explicit.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds canonical position identity/mode/state/freshness requirements to reusable PositionSummary component. |
