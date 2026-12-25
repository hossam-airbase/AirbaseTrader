# Airbase Trader Pro — Complete Visual Design & Architecture Package

**Document ID:** AIRBASE-VIS-001  
**Version:** 1.1.0-proposed  
**Status:** Engineering specification; Figma authoring pending access approval  
**Owner:** Product Design / System Architecture  
**Last reviewed:** 2026-12-24

## Purpose and authority

This package turns the approved SRS, SAD/C4, domain model, backend contracts, trading/risk/AI/security/operations specifications and 20-screen frontend baseline into implementation-facing visual source. Diagrams are logical views, not claims that every bounded context must be a separately deployed microservice. API/event schemas, authorization policy and tested implementation remain authoritative. Position state diagrams and NETTING/HEDGING semantics MUST match AIR-TRD-POSITION-STATE-001 and the stable C4/diagram registry; visual diagrams are not a competing state authority.

Visual principles: operational clarity before decoration; evidence over implication; no color-only state encoding; financial precision and tabular numerals; progressive disclosure; digest-bound command confirmation; consistent Light/Dark semantics; operator control.

## Visual inventory

| ID | Diagram |
|---|---|
| VIS-D01 | System context and container architecture |
| VIS-D02 | Domain architecture |
| VIS-D03 | Backend service responsibilities and event backbone |
| VIS-D04 | Infrastructure and deployment topology |
| VIS-D05 | Data and evidence flow |
| VIS-D06 | Event communication sequence |
| VIS-D07 | Capital.com integration |
| VIS-D08 | Trading lifecycle state machine |
| VIS-D09 | Risk authorization sequence |
| VIS-D10 | AI agent architecture and trust boundaries |
| VIS-D11 | Screen architecture |
| VIS-D12 | Trading interaction / confirmation |
| VIS-D13 | Notification and audio mapping |
| VIS-D14 | Black Box capture and replay |
| VIS-D15 | Operator journey |

## VIS-D01 — System context and container architecture

```mermaid
flowchart LR
  operator["Operator / Risk / Operations"] --> ui["Airbase Workstation UI"] --> edge["API Gateway / BFF"]
  edge --> iam["Identity / Session / Policy"]
  edge --> control["Control Plane"]
  control --> strategy["Strategy Runtime / Fleet"]
  strategy --> market["Market Data / Instrument Master"]
  strategy --> research["Research / Simulation"]
  strategy --> ai["AI Agent Runtime"]
  ai --> gateway["Tool Gateway"]
  gateway --> edge
  strategy --> risk["Risk Authority / Reservation"]
  edge --> oms["Order Management"]
  risk --> oms
  oms --> ems["Execution Management"]
  ems --> adapter["Capital.com Adapter"]
  adapter --> broker["Capital.com DEMO / LIVE"]
  broker --> adapter
  adapter --> portfolio["Reconciliation / Portfolio Accounting"]
  strategy --> bus[("Event Backbone")]
  risk --> bus
  oms --> bus
  adapter --> bus
  portfolio --> bus
  bus --> blackbox["Black Box / Immutable Audit"]
  bus --> notify["Notifications / Audio"]
  bus --> store[("Operational & Evidence Stores")]
```

**Trust boundary:** UI, strategies and AI are not execution or risk authorities. EMS alone may dispatch broker mutations through the broker adapter after authorization revalidation.

## VIS-D02 — Domain architecture

```mermaid
flowchart TB
  subgraph governance["Operator & Governance"]
    iam["Identity / IAM"]
    workspace["Workspace / Preferences"]
    mission["Mission & Allocation"]
    approval["Approval & Delegation"]
  end
  subgraph intelligence["Intelligence"]
    market["Market & Instrument"]
    strategy["Strategy & Signal"]
    research["Research / Simulation"]
    ai["AI Advisory"]
    itm["Intelligent Trade Management"]
  end
  subgraph execution["Trading & Execution"]
    intent["Canonical Intent"]
    risk["Risk Authority"]
    reserve["Atomic Reservation"]
    oms["OMS"]
    ems["EMS"]
    broker["Broker Adapter"]
  end
  subgraph financial["Financial Truth"]
    recon["Broker Reconciliation"]
    position["Position Projection"]
    ledger["Portfolio Accounting"]
  end
  subgraph evidence["Evidence & Operations"]
    audit["Black Box / Audit"]
    notify["Notification Policy"]
    ops["Operations / Incident / DR"]
  end
  market --> strategy
  strategy --> intent
  ai --> itm
  itm --> intent
  intent --> risk --> reserve --> oms --> ems --> broker
  broker --> recon --> position
  recon --> ledger
  iam --> approval --> mission
  mission --> strategy
  risk --> audit
  oms --> audit
  broker --> audit
  ledger --> audit
  audit --> notify
  ops --> iam
```

## VIS-D03 — Backend services and event communication

```mermaid
flowchart LR
  api["API / BFF"] --> auth["IAM / Policy"]
  api --> mission["Mission Service"]
  api --> market["Market Data"]
  api --> oms["OMS"]
  api --> accounting["Portfolio Accounting"]
  mission --> fleet["Strategy Fleet"]
  fleet --> research["Research"]
  fleet --> agents["Agent Orchestrator"]
  agents --> tools["Tool Gateway"]
  fleet --> risk["Risk Service"]
  oms --> risk
  risk --> oms
  oms --> ems["EMS"] --> adapter["Broker Adapter"]
  adapter --> recon["Reconciliation"] --> accounting
  mission --> bus[("Transactional Outbox / Event Bus / Inbox")]
  fleet --> bus
  risk --> bus
  oms --> bus
  adapter --> bus
  recon --> bus
  accounting --> bus
  bus --> audit["Black Box"]
  bus --> notify["Notification Service"]
  api --> db[("Domain Stores")]
  audit --> db
```

Transactional outbox/inbox, idempotent consumers, no database transaction across broker I/O, immutable command identity and explicit unknown-outcome reconciliation are mandatory.

## VIS-D04 — Infrastructure and deployment

```mermaid
flowchart TB
  internet["Internet"] --> waf["WAF / TLS Edge"] --> ingress["Private Ingress"] --> api["API Gateway"]
  client["Web / Desktop Client"] --> waf
  api --> private["Private Application Network"]
  private --> workloads["Domain Workloads"]
  workloads --> queue[("Durable Event Broker")]
  workloads --> db[("Primary Database")]
  workloads --> evidence[("Append-only Evidence Store")]
  workloads --> secrets["Secrets Manager / KMS"]
  workloads --> telemetry["Metrics / Logs / Traces"]
  workloads --> egress["Restricted Broker Egress"] --> capital["Capital.com API / Streaming"]
  db --> backup[("Encrypted Backup / DR")]
  evidence --> backup
  ci["CI: Tests / SAST / SCA / SBOM / Sign"] --> registry["Artifact Registry"] --> deploy["Promotion Controller"] --> private
```

DEMO/LIVE secret references, endpoint allowlists, workload identities and release authorization are isolated. Broker egress is allowed only from the adapter. Restore requires event replay and broker reconciliation. RTO/RPO and sizing remain TBD pending BIA and measured tests.

## VIS-D05 — Data and evidence flow

```mermaid
flowchart LR
  feed["Broker Market Feed"] --> ingest["Normalize / Timestamp / Quality"] --> canonical["Canonical Market Events"]
  canonical --> feature["Feature / Strategy Evaluation"] --> intent["Immutable Trade Intent"]
  intent --> decision["Risk Evaluation + Reservation"] --> command["Authorized OMS Command"]
  command --> submit["EMS Submission"] --> broker["Broker Response / Stream"]
  broker --> recon["Reconciliation"] --> ledger["Portfolio Ledger"]
  ingest --> audit["Append-only Event Evidence"]
  feature --> audit
  intent --> audit
  decision --> audit
  submit --> audit
  broker --> audit
  recon --> audit
  ledger --> audit
  audit --> replay["Replay / Reconstruction"]
```

Every datum carries source, event/receive time, sequence, schema version, environment/account scope, correlation/causation IDs, quality/freshness and provenance. Secrets never enter event payloads.

## VIS-D06 — Event communication sequence

```mermaid
sequenceDiagram
  participant UI as Workstation
  participant API as API / IAM
  participant R as Risk Authority
  participant O as OMS
  participant E as EMS
  participant B as Broker Adapter
  participant C as Capital.com
  participant BB as Black Box
  UI->>API: Proposal + idempotency key
  API->>API: Authenticate / authorize object scope
  API->>R: Immutable intent digest
  R->>R: Validate limits / freshness / reserve capacity
  R-->>O: Expiring authorization + reservation
  O->>E: Canonical command
  E->>E: Revalidate digest / scope / expiry / suspension
  E->>B: Submit once
  B->>C: Broker request
  C-->>B: Acknowledgement / error / deal reference
  B-->>O: Pending / rejected / unknown
  O-->>UI: Explicit lifecycle state
  B->>BB: Broker evidence
  C-->>B: Later confirmation / execution stream
  B->>BB: Fill / account evidence
```

## VIS-D07 — Capital.com broker integration

```mermaid
flowchart TB
  ems["EMS — sole mutation caller"] --> adapter["Capital.com Adapter"]
  adapter --> policy["Immutable Environment / Account Binding"]
  adapter --> secrets["Adapter-only Credential Resolver"]
  adapter --> rest["REST Client"]
  adapter --> stream["WebSocket Client"]
  rest --> schema["Wire Schema Validation / Normalization"]
  stream --> schema
  schema --> session["Session / Subscription State"]
  schema --> reconcile["Order / Position / Transaction Reconciliation"]
  rest --> demo["Capital.com DEMO"]
  rest --> live["Capital.com LIVE"]
  stream --> demo
  stream --> live
```

No automatic fallback or account switching. Endpoint capability, quotas, streaming limits and protection semantics are VERIFY_AGAINST_BROKER_SPEC. A deal reference is not proof of fill. Account lifecycle methods are excluded from the adapter command surface.

## VIS-D08 — Trading lifecycle

```mermaid
stateDiagram-v2
  [*] --> PROPOSED
  PROPOSED --> VALIDATING
  VALIDATING --> REJECTED: Schema / permission / policy failure
  VALIDATING --> RISK_PENDING: Valid proposal
  RISK_PENDING --> DENIED: Risk denied
  RISK_PENDING --> AUTHORIZED: Reservation created
  AUTHORIZED --> SUBMITTING: EMS revalidation
  SUBMITTING --> SUBMISSION_UNKNOWN: Ambiguous response
  SUBMITTING --> ACKNOWLEDGED: Broker acknowledgement
  SUBMITTING --> REJECTED: Broker rejection
  ACKNOWLEDGED --> PARTIALLY_FILLED: Partial execution
  ACKNOWLEDGED --> FILLED: Full execution confirmation
  PARTIALLY_FILLED --> FILLED: Remaining quantity executed
  SUBMISSION_UNKNOWN --> RECONCILING: Evidence lookup
  RECONCILING --> ACKNOWLEDGED: Broker order found
  RECONCILING --> PARTIALLY_FILLED: Partial fill found
  RECONCILING --> FILLED: Execution confirmed
  RECONCILING --> REJECTED: Definitive rejection
  RECONCILING --> SUBMISSION_UNKNOWN: Insufficient evidence
  FILLED --> POSITION_RECONCILED
  POSITION_RECONCILED --> [*]
```

Acknowledgement is not a fill. No blind retry from SUBMISSION_UNKNOWN. Close requested is not flat.

## VIS-D09 — Risk authorization sequence

```mermaid
sequenceDiagram
  participant P as Principal / Strategy
  participant IAM as IAM / Policy
  participant I as Intent Service
  participant R as Risk Authority
  participant L as Reservation Ledger
  participant O as OMS
  participant E as EMS
  P->>IAM: Authenticate / request scoped action
  IAM-->>I: Principal / ABAC scope / grant expiry
  I->>R: Immutable intent digest + evidence
  R->>R: Validate freshness / limits / concentration / stress
  R->>L: Atomic capacity reservation
  L-->>R: Reservation ID + expiry
  R-->>O: Signed authorization bound to digest
  O->>E: Dispatch command
  E->>E: Recheck grant / digest / reservation / suspension
  E-->>O: Dispatch permitted or blocked
```

## VIS-D10 — AI agent architecture

```mermaid
flowchart LR
  context["Permission-filtered Context Snapshot"] --> orchestrator["Agent Orchestrator"]
  registry["Agent / Model Registry"] --> orchestrator
  orchestrator --> worker["Sandboxed Agent Worker"]
  worker --> gateway["Tool Gateway"]
  gateway --> human["Human Approval Workflow"]
  human --> domain["Deterministic Domain APIs"]
  domain --> risk["Risk Authority"]
  worker --> audit["AI Decision Audit"]
  domain --> audit
  worker -. "No direct access" .-> ems["EMS / Broker Adapter"]
```

Agents have short-lived scoped grants and bounded schemas. No secrets, trading DB writes, risk-policy mutation, broker egress or order execution. Retrieved content is untrusted; recommendations remain advisory.

## VIS-D11 — Screen architecture

```mermaid
flowchart TB
  shell["Persistent Workstation Shell"] --> status["Environment / Account / Risk / Permission / Connectivity / Incidents"]
  shell --> nav["20-module Navigation"]
  nav --> router["Screen Router + Role Guard"]
  router --> query["Typed Query Layer"]
  router --> stream["Scoped Event Stream"]
  router --> command["Command Client + Digest"]
  query --> state["Screen State Machine"]
  stream --> state
  command --> state
  state --> evidence["Source / As-of / Evidence Drawer"]
```

Shell status cannot be hidden. Every query, stream and command is authorized server-side. Cache scopes are partitioned by environment/account.

## VIS-D12 — Trading interaction

```mermaid
sequenceDiagram
  participant OP as Operator
  participant UI as Trading Ticket
  participant API as Backend API
  participant R as Risk Authority
  participant OMS as OMS / EMS
  participant B as Broker Adapter
  OP->>UI: Select instrument / side / parameters
  UI->>API: Quote + server risk preview
  API->>R: Evaluate exposure proposal
  R-->>API: Versioned estimate / limits / assumptions
  API-->>UI: Preview + quote age + risk policy
  OP->>UI: Confirm exact proposal digest
  UI->>API: Approval bound to digest
  API->>R: Revalidate and reserve capacity
  R-->>OMS: Expiring authorization
  OMS->>B: Dispatch command
  B-->>OMS: Acknowledged / rejected / unknown
  OMS-->>UI: Pending; not a fill
  B-->>OMS: Broker confirmation / fill
  OMS-->>UI: Confirmed fill / reconciled position
```

Any payload edit invalidates approval. Client calculations are indicative only. Unknown outcomes block additional exposure until reconciled.

## VIS-D13 — Notification and audio routing

```mermaid
flowchart LR
  events["Canonical Domain Events"] --> classifier["Priority / Severity / Semantic Stage"]
  classifier --> policy["Recipient / Scope / Quiet-hours Policy"]
  policy --> inbox["Persistent Visual Inbox"]
  policy --> audio["Audio Catalogue / Playback"]
  policy --> escalation["P0/P1 Escalation"]
  inbox --> ack["Acknowledgement (not resolution)"]
  events --> audit["Delivery / Source Audit"]
  audio --> audit
  escalation --> audit
```

P0 risk circuit, account mismatch and unresolved execution outcomes persist and bypass ordinary quiet hours/preferences. Fill confirmation is distinct from acknowledgement. Replay is silent by default. Audio is supplementary with accessible text alternative; delivery failure never affects execution/risk.

## VIS-D14 — Black Box capture and replay

```mermaid
flowchart TB
  sources["Market / Intent / Risk / OMS / Broker / Accounting / Operator / AI"] --> envelope["Canonical Evidence Envelope"]
  envelope --> validate["Schema / Scope / Sequence / Digest Validation"]
  validate --> append["Append-only Evidence Store"]
  append --> index["Correlation / Time / Account Index"]
  index --> explorer["Read-only Evidence Explorer"]
  explorer --> replay["Deterministic Replay / Reconstruction"]
  replay --> watermark["Replay watermark / isolated mode"]
```

Explorer displays source authority, event/receive timestamps, sequence, schema version, digest, correlation/causation, gaps and contradictions. Replay cannot dispatch commands or trigger live alerts.

## VIS-D15 — Operator journey: research to governed order

```mermaid
flowchart TD
  start["Research market / dataset"] --> validate["Validate data quality / strategy artifact"]
  validate --> accepted{"Validation accepted?"}
  accepted -->|"No"| improve["Revise research; no promotion"]
  improve --> validate
  accepted -->|"Yes"| mission["Assign mission / scoped grant"]
  mission --> intent["Propose immutable intent"]
  intent --> risk["Central risk evaluation / atomic reservation"]
  risk --> allowed{"Authorized?"}
  allowed -->|"No"| explain["Show denial and policy evidence"]
  allowed -->|"Yes"| confirm["Confirm exact digest when required"]
  confirm --> ems["EMS revalidates and submits"]
  ems --> state["Pending / acknowledged / unknown"]
  state --> reconcile["Broker evidence / reconciliation"]
  reconcile --> ledger["Position / portfolio ledger update"]
  ledger --> audit["Black Box event chain"]
```

## Screen architecture and wireframes

### Global desktop shell

```text
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ AIRBASE | DEMO • ACCOUNT ALIAS | AIRBASE TRADING: SUSPENDED | RISK: WITHIN LIMIT | BROKER: CONNECTED   │
│ Data freshness: REALTIME | Last reconciliation: 09:42:18 UTC | 2 incidents requiring review            │
├──────────────┬─────────────────────────────────────────────────────────────────────────────────────────┤
│ COMMAND      │ Page title / scope / as-of time                                  [Search] [Layout]      │
│ CENTER       ├─────────────────────────────────────────────────────────────────────────────────────────┤
│ Mission      │ KPI strip: equity | margin | exposure | drawdown | open positions                       │
│ Markets      ├───────────────────────────────────────────┬─────────────────────────────────────────────┤
│ Strategies   │ Primary analytical workspace             │ Context / risk / evidence panel             │
│ Live Terminal│ Chart / table / lifecycle                │ Order book / alerts / AI proposals          │
│ Portfolio    ├───────────────────────────────────────────┴─────────────────────────────────────────────┤
│ Risk & Defense│ Activity / event timeline / Black Box / notifications                                  │
│ Orders       ├─────────────────────────────────────────────────────────────────────────────────────────┤
│ Positions    │ API latency | stream lag | service health | build | schema compatibility                │
│ Black Box    │                                                                                          │
│ AI & Agents  │                                                                                          │
│ Notifications│                                                                                          │
│ Operations   │                                                                                          │
└──────────────┴─────────────────────────────────────────────────────────────────────────────────────────┘
```

### Compact responsive shell

```text
┌──────────────────────────────────────┐
│ AIRBASE  DEMO • ACCOUNT ALIAS        │
│ AIRBASE SUSPENDED | RISK OK          │
├──────────────────────────────────────┤
│ Screen title / as-of / freshness     │
├──────────────────────────────────────┤
│ Critical KPI cards                  │
├──────────────────────────────────────┤
│ Primary content — one column        │
├──────────────────────────────────────┤
│ Evidence / activity                 │
├──────────────────────────────────────┤
│ Status / incidents                  │
└──────────────────────────────────────┘
```

### Live Terminal

```text
┌───────────────────────────────────────────────────────────────────────────────────────────────────┐
│ LIVE TERMINAL | DEMO • ACCOUNT ALIAS | QUOTE: REALTIME | EUR/USD                                   │
├──────────────────────────────────────────────────┬────────────────────────────────────────────────┤
│ PRICE / CHART                                     │ ORDER TICKET                                   │
│ Bid 1.08421   Ask 1.08435   Spread 1.4 pips       │ Side [Buy] [Sell]  Type [Market v]             │
│ Candles / indicators / sessions / drawings       │ Quantity [____________] unit                   │
│ Execution overlays (source-labelled)             │ Entry constraint [__________]                  │
│                                                  │ Stop [__________] Target [__________]          │
│                                                  │ Estimated max loss / margin / costs            │
│                                                  │ Quote age / assumptions / policy version      │
│                                                  │ [Review proposal]                              │
├──────────────────────────────────────────────────┴────────────────────────────────────────────────┤
│ Separate confirmation: account + env + payload digest + expiry + risk result                      │
│ PENDING → ACKNOWLEDGED → PARTIAL/FILLED → RECONCILED; UNKNOWN remains explicit.                     │
└───────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Risk & Defense

```text
┌────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ RISK & DEFENSE | Policy version | Last evaluation | AIRBASE AUTHORIZATION: ACTIVE / SUSPENDED      │
├─────────────────────────────┬────────────────────────────┬────────────────────────────────────────┤
│ Portfolio heat              │ Daily drawdown             │ Margin / concentration                 │
│ Used / limit / reserved     │ Current / threshold        │ Used / available / stressed             │
├─────────────────────────────┴────────────────────────────┴────────────────────────────────────────┤
│ LIMIT MATRIX: account | mission | strategy | instrument | cluster | utilization | state            │
├────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ RESERVATIONS / EXPIRY / INTENT DIGEST / APPROVAL PRINCIPAL / POLICY REVISION                        │
├────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ Circuit state | stale inputs | unknown submissions | broker reconciliation | audit evidence       │
│ [Request Airbase suspension] — preserves broker accounts and existing-position visibility          │
└────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

## Screen contract catalogue

All screens implement loading, populated, empty, stale, partial, permission denied, service unavailable, schema incompatible and unknown/conflicting states. Empty never substitutes for denied/unavailable.

| Screen | Purpose and hierarchy | Data sources | Interactions | Permissions / critical states |
|---|---|---|---|---|
| Command Center | Status, KPIs, readiness, incidents | Account snapshot, risk, OMS, portfolio, health | Navigate, inspect, request suspension | Operator; mismatch/stale/reconciliation degraded |
| Mission Control | Mission, objectives, assignments, budgets, grants | Mission, allocation, approvals, artifact registry | Create/update/suspend/revoke request | Mission operator; expired grant/conflict |
| Market Intelligence | Quotes, sessions, volatility, events | Market data, instrument master, research | Watchlist, chart, research request | Market read; delayed/gapped |
| Strategy Fleet | Version, health, resource, scope, intents | Fleet, runtime, risk, artifact registry | Lifecycle request | Strategy operator; quarantine/grant revoked |
| Live Terminal | Chart, ticket, quote, preview, orders | Market data, risk preview, OMS, broker evidence | Propose, confirm, cancel/amend request | Trading permission; stale quote/unknown |
| ITME Console | Thesis, position health, proposals | Positions, thesis, AI/ITME, risk | Approve/reject eligible proposal | Reviewer; advisory != authorization |
| Portfolio | Broker-confirmed balances, equity, margin, P&L | Reconciliation and accounting | Drill-down/export | Portfolio read; internal/broker mismatch |
| Risk & Defense | Limits, utilization, reservations, circuits | Risk authority/account state | Request suspension, inspect | Risk operator; breach/stale inputs |
| Orders | IDs, attempts, states, fills | OMS, adapter, broker confirmations | Cancel/amend request | Order scope; ack != fill/unknown |
| Positions | Quantity, price, protection, discrepancy | Broker evidence, position projection | Reduce/close/protect request | Account scope; close != flat |
| Charts | Bars, quotes, indicators, drawings | Market data, instrument/session metadata | Configure, draw, alert | Market scope; replay/live/gaps |
| Black Box | Timeline, authority, correlation, replay | Append-only evidence | Inspect/export/replay | Audit read; missing/late/conflicting |
| Analytics | Equity, drawdown, attribution, costs | Accounting, execution analytics | Filter/export | Analytics read; provisional/final |
| Research | Dataset, config digest, runs, validation | Research store, simulation | Isolated experiment | Research grant; lookahead/incomplete |
| AI & Agents | Versions, context, grants, evaluations | Agent registry, AI audit, Tool Gateway | Request/revoke permitted grants | AI governance; advisory only |
| Notifications | Priority, source, delivery, acknowledgement | Notification service | Acknowledge/snooze/preferences | Recipient scope; P0 delivery failure |
| Broker Connections | Environment, account ref, session/stream | Adapter health, selected-account evidence | Inspect/re-auth request | Broker operator; mismatch; no lifecycle controls |
| System Health | Health, latency, queues, DB, stream lag | Telemetry/SLO | Authorized operations actions | SRE; degraded dependency |
| Settings | Profile, theme, layout, shortcuts | User profile/preferences | Update user preferences | User scope; policy config read-only |
| Help | Version-matched docs/glossary | Docs registry/build metadata | Search/open docs | Authenticated; version mismatch warning |

## Component specifications

| Component | Variants / states | Contract |
|---|---|---|
| EnvironmentAccountBar | DEMO/LIVE, selected/mismatch/unknown | Persistent text, account alias/reference; never color only |
| HealthIndicator | healthy/degraded/unavailable/stale | Text, icon, last-success timestamp |
| RiskBadge | within/near/breached/suspended | Text, icon/shape, policy version on detail |
| ExecutionStateChip | proposed/authorized/pending/acknowledged/partial/filled/rejected/unknown/reconciled | No lifecycle stage collapsing |
| DataFreshnessTag | realtime/delayed/stale/gap/unknown | Age and source visible |
| FinancialMetric | confirmed/calculated/estimated/provisional | Currency/unit, as-of, source, precision |
| EvidenceDrawer | source/digest/timestamps/correlation/schema | Read-only, permission checked |
| ApprovalSheet | digest/account/env/expiry/policy/max loss | Payload edit invalidates approval |
| OrderTicket | validation/preview/ready/submitting/pending/rejected/unknown | Server preview, duplicate-submit protection |
| NotificationItem | priority/source/stage/delivery/ack | Acknowledgement != incident resolution |
| AudioProfileControl | semantic sound ID/channel/test | P0 mandatory routing unaffected by preference |
| WorkspaceGrid | saved/dirty/invalid import | Layout only; no executable/privileged content |
| ChartPanel | loading/realtime/delayed/stale/replay/gap | Provenance retained on overlays |
| CircuitControl | normal/requested/active/release-pending | Restricts Airbase exposure only |

## Design tokens, themes and visual grammar

Three token layers: primitive → semantic → component alias. Feature code consumes semantic/component tokens only.

| Role | Light | Dark | Non-color cue |
|---|---|---|---|
| Canvas / panel | Cool neutral / white | Deep slate / elevated slate | Surface elevation |
| Primary text | Near-black | Near-white | Type hierarchy |
| Positive / within limit | Green | Contrast-safe green | Plus/check/label |
| Negative / breached | Red | Contrast-safe red | Minus/alert/label |
| Warning / near limit | Amber | Contrast-safe amber | Triangle/label |
| Information / focus | Blue | Accessible blue | Info glyph/focus ring |
| Reserved / advisory | Violet | Violet | Reserved/advisory label |
| Pending / unknown | Amber / critical neutral | Amber / critical neutral | Explicit lifecycle text |

Spacing: 4, 8, 12, 16, 24, 32, 40, 48 px. Radius: 4, 8, 12, 16 px. Use a readable sans-serif for interface text and tabular numerals/monospaced identifiers for financial data and IDs. Final font/icon choice requires license review and rendering tests. WCAG 2.2 AA: 4.5:1 normal text, 3:1 large text and relevant non-text indicators; keyboard access, visible focus, screen-reader semantics, reduced motion and 200% zoom.

## Notification and audio mapping

| Event | Visual | Audio | Policy |
|---|---|---|---|
| P0 risk circuit/account mismatch | Persistent critical banner + inbox pin | Distinct urgent multi-pulse | P0; bypass quiet hours/ordinary filters |
| P0 unresolved execution | Critical order row + banner | Urgent double pulse | Until reconciled/resolved |
| P1 broker/session degraded | Warning banner + connection panel | Short warning pair | Policy escalation |
| P1 margin/drawdown near limit | Utilization highlight + threshold | Low-frequency warning | Rate-limited; escalations persist |
| Fill confirmed | Broker-evidence order/position event | Short confirmation tick | Distinct from acknowledgement |
| Order rejected | Reason and next action | Single descending alert | Priority by impact |
| Strategy quarantined | Fleet row + evidence | Muted warning | Policy-based |
| AI proposal ready | Advisory card, never execution badge | Soft neutral cue | Informational |
| Delivery failure | Channel health + retry state | Avoid recursive alert storm | Independent escalation |

Each sound has stable ID, semantic mapping, accessible text, asset provenance/license and playback constraints. Replay is silent by default; notification failure cannot affect execution/risk.

## Black Box interface contract

Read-only evidence explorer: chronological event rail grouped by correlation/causation; authority labels (broker-confirmed, Airbase decision, operator input, AI advisory, derived projection); source/event/receive timestamps, sequence, schema version and digest; linked intent, risk decision, reservation, order, broker response, fill, reconciliation and ledger; filters by environment/account/mission/strategy/instrument/correlation/event/time; replay watermark and isolated mode; missing evidence, sequence gaps, conflicting snapshot and late arrival indicators; permission-checked export. Replay cannot dispatch commands or trigger live notifications.

## Reverse-engineering policy

Continue pinned-source review of NautilusTrader, LEAN, Freqtrade and Hummingbot for architectural fit, licensing/transitive obligations, security, operational complexity, accessibility/supply-chain practices and test evidence. Record exact commit, component paths, focused tests and whether tests were actually executed. Reference patterns do not grant permission to copy assets/code. No dependency/source reuse is approved without ADR, legal/security/supply-chain review and tests.

## Acceptance checklist

- Every screen has purpose, hierarchy, authoritative data source, units/currency, as-of/freshness, interactions, role/account/environment scope and all shared states.
- Every command shows validation, pending, success, failure and unknown states; financial actions use digest-bound confirmation and duplicate-submit protection.
- Light/Dark parity, WCAG 2.2 AA, keyboard, focus, reduced-motion, zoom and color-vision checks pass.
- Critical shell status cannot be removed or hidden by workspace import.
- DEMO/LIVE cache and stream isolation is verified.
- Unknown outcomes block new exposure until reconciled.
- Visual regression uses stable synthetic fixtures, not live account data.
- No visual artifact authorizes broker calls, DEMO mutation, LIVE activation or broker account lifecycle changes.

## Open decisions and limitations

Figma high-fidelity design authoring and component-library publication remain pending access approval. Product font, icon family, chart engine, desktop host and breakpoints require ADR/license/device review. Exact colors require contrast and color-vision QA. RTO/RPO and performance budgets require measurement.

**Hard safety invariant:** Airbase must never disable, delete, deactivate, close or alter the existence/configuration of Capital.com DEMO or LIVE accounts. Emergency suspension restricts Airbase-originated exposure only and preserves existing-position visibility and reconciliation.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds canonical position state/diagram authority and review metadata. |
