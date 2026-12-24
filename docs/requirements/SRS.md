# System Requirements Specification

**Version:** 1.1.0-foundation-correction | **Status:** proposed baseline

## Purpose and scope
Airbase Trader Pro coordinates market data, strategy agents, centralized risk, broker execution, active position management and auditable operations. This is a requirements baseline, not proof of implementation.

In scope: manual/assisted/autonomous modes; Capital.com adapter; instrument and market data discovery; strategy registry/runtime; trade intents; risk authorization; OMS/EMS; reconciliation; ITME; Black Box; analytics; charting; notifications; governed AI; backtesting, simulation and demo validation.

Out of scope: guaranteed returns; direct exchange membership; guaranteed HFT; unverified broker capabilities; live autonomy before acceptance gates; wholesale copying of third-party engines.

## Actors
Operator; administrator; strategy developer; risk authority; strategy agent; AI assistant; broker adapter; auditor; platform operator.

## System invariants
- **REQ-GOV-001 Account preservation:** Airbase shall never disable, delete, close or deactivate the operator's demo or live broker account. Airbase may independently suspend its own trading permission.
- **REQ-GOV-002 Risk supremacy:** Every exposure-increasing action passes deterministic central risk authorization.
- **REQ-GOV-003 Environment isolation:** Demo/live credentials, endpoints, state and permissions are isolated and visibly labeled.
- **REQ-GOV-004 Execution truth:** Local acceptance, broker acknowledgement, partial fill, fill, rejection, cancellation and unknown outcome are distinct states.
- **REQ-GOV-005 Reconciliation:** Ambiguous outcomes and reconnects trigger broker/internal reconciliation; no blind resubmission.
- **REQ-GOV-006 Auditability:** Material decisions and financial transitions carry correlation IDs and durable evidence.
- **REQ-GOV-007 Secret hygiene:** No credentials, tokens or sensitive account data in source, logs, issues or telemetry.
- **REQ-GOV-008 Human authority:** Operator can suspend new platform-originated exposure but cannot bypass hard risk limits.

## Functional requirements

### Command and identity
- **REQ-CMD-001** Present environment, selected account, connectivity, positions, orders, risk, fleet and incidents.
- **REQ-CMD-002** Model human, service and agent identities with least-privilege scopes.
- **REQ-CMD-003** Version and audit configuration changes affecting execution or risk.
- **REQ-CMD-004** Gate mode transitions on policy, account/environment confirmation and attributable operator action.

### Intelligence and data
- **REQ-MKT-001** Market events retain source, instrument, event time, receive time, sequence where available and quality state.
- **REQ-MKT-002** Detect stale, missing, out-of-order and anomalous data.
- **REQ-MKT-003** Instrument metadata includes broker symbol/epic, asset class, currency, precision, size constraints, sessions and provenance where supplied.
- **REQ-MKT-004** Version feature, regime, volatility, liquidity, correlation and event snapshots.

### Strategy fleet
- **REQ-FLT-001** Each strategy has immutable version, artifact digest, instrument/timeframe scope, resource limits, permissions and risk profile.
- **REQ-FLT-002** Isolate strategy workers from broker credentials and direct execution endpoints.
- **REQ-FLT-003** Strategies emit canonical trade intents; they do not submit broker orders.
- **REQ-FLT-004** Start, pause, resume, quarantine and retire are explicit audited transitions.

### Risk
- **REQ-RSK-001** Risk authority evaluates every exposure-increasing intent.
- **REQ-RSK-002** Portfolio risk capacity is reserved atomically.
- **REQ-RSK-003** Sizing considers stop distance, contract value, currency conversion, costs, spread/slippage, margin and broker constraints.
- **REQ-RSK-004** Enforce order, strategy, instrument, correlated-group, portfolio, leverage, margin, drawdown and frequency limits.
- **REQ-RSK-005** Stale account/market state or unavailable risk authority fails closed for new exposure.
- **REQ-RSK-006** Risk policy is versioned, approved and replayable.

### Broker and execution
- **REQ-EXE-001** Broker-specific semantics remain inside adapters.
- **REQ-EXE-002** OMS owns canonical order intent and lifecycle.
- **REQ-EXE-003** EMS dispatches only risk-authorized commands.
- **REQ-EXE-004** Distinguish local acceptance, broker acknowledgement and confirmed fill.
- **REQ-EXE-005** Unknown submit outcome triggers lookup/reconciliation before retry.
- **REQ-EXE-006** Duplicate and out-of-order broker events are idempotent.
- **REQ-EXE-007** Reconciliation compares broker positions/orders/transactions to internal projections.

### ITME and Black Box
- **REQ-ITM-001** Continuously assess positions against thesis, regime, momentum, volatility, liquidity, P&L, risk and portfolio context.
- **REQ-ITM-002** Propose hold, protect/tighten, reduce, partial/full close or suspend-entry with reasons/evidence.
- **REQ-ITM-003** Exposure-increasing adjustments require central risk; reductions follow explicit policy.
- **REQ-ITM-004** Stop amendments respect tick, minimum distance, freeze rules, market state and broker limits.
- **REQ-ITM-005** Reallocation is a fresh intent after capacity recalculation and authorization.
- **REQ-ITM-006** Report broker-confirmed protection separately from internal stop logic.
- **REQ-AUD-001** Record market/features, strategy/model versions, thesis, signals, risk, order lifecycle, fills, amendments, AI/human actions, costs and exit rationale.
- **REQ-AUD-002** Audit records are append-only at application level and tamper-evident.
- **REQ-AUD-003** Distinguish observations, algorithm outputs, AI recommendations, human approvals and broker facts.
- **REQ-AUD-004** Identify evidence gaps; never present estimates as broker-confirmed facts.

### AI and notifications
- **REQ-AI-001** AI accesses only scoped tools and policy-filtered context.
- **REQ-AI-002** AI has no broker credentials or raw execution capability.
- **REQ-AI-003** AI outputs include model/version, timestamp, input references, uncertainty and recommendation status.
- **REQ-NOT-001** Signal, authorization, submission, acknowledgement and confirmed execution have distinct visual/audio alerts.
- **REQ-NOT-002** Critical alerts persist and support escalation.

## Operating modes
| Mode | Behavior | Execution authority |
|---|---|---|
| Manual | Operator decides | Operator + risk |
| Assisted | Platform recommends | Operator approval + risk |
| Autonomous demo | Authorized strategies route to selected demo account | Policy + risk + demo verification |
| Autonomous live | Only after production gate | Explicit live enablement + policy + risk |

Mode changes never deactivate broker-account existence.

## Non-functional requirements and provisional targets

All numeric targets below are **hypotheses**, not measured guarantees or accepted SLOs. Validate them with a documented workload, hardware, sample size, warm/cold conditions and p50/p95/p99/max before adoption.

- **NFR-LAT-001 — Risk decision latency:** p99 ≤20 ms from validated risk request receipt through committed deterministic decision and reservation, measured within the Airbase service boundary; exclude broker/network latency.
- **NFR-LAT-002 — Internal order processing latency:** p99 ≤50 ms from durable authorized OMS command availability to EMS adapter dispatch, excluding external broker round-trip and fill time.
- **NFR-LAT-003 — Market feature latency:** p99 ≤100 ms from validated event receipt at the ingestion boundary to feature snapshot availability, for a specified baseline workload.
- **NFR-UX-001 — UI feedback latency:** p95 ≤200 ms from local user input to visible local interaction feedback; asynchronous market/broker data refresh is measured separately.
- **NFR-AVAIL-001 — Control-plane availability:** target 99.9% monthly for Airbase-operated control-plane endpoints, with external broker and public network outages reported separately.
- **NFR-DUR-001 — Audit durability:** no acknowledged critical audit event may be lost; crash/recovery tests must prove durable commit and restore behavior.
- **NFR-REC-001 — Reconciliation recovery:** after reconnect or stream gap, broker-known orders and positions must converge to an evidence-backed internal projection within a recovery objective established from verified broker API limits and DEMO fault testing. New exposure remains blocked until the affected account/instrument scope is reconciled.

These targets do not establish low-latency trading, HFT capability, broker execution speed or production availability. Measurement boundaries must be fixed before an SLO is accepted.

## Acceptance
Each requirement maps to implementation owner, contract/schema, automated test, operational evidence and reviewer. Live autonomy additionally requires demo soak, fault injection, security review, risk sign-off, broker capability verification, legal/regulatory assessment, tested rollback and explicit operator activation.


## Addendum — workstation and broker deployment requirements

### Workstation and customization
- **REQ-UX-001** Provide the 20 primary workstation modules defined in the Command Center specification, with consistent navigation and permission-aware read models.
- **REQ-UX-002** Show environment, selected broker account, trading permission, connection health, risk state and critical incidents persistently across relevant screens.
- **REQ-UX-003** Distinguish broker-confirmed facts, Airbase calculations, AI recommendations, pending commands, stale values and unknown states.
- **REQ-UX-004** Support resizable, draggable, dockable panels; multiple named workspaces; saved/versioned layouts; configurable dashboards/watchlists/favorites/charts/alerts/shortcuts; and multi-monitor arrangements where host platform permits.
- **REQ-UX-005** Support validated, versioned workspace import/export that excludes credentials, account permissions, risk policy and LIVE activation grants.
- **REQ-UX-006** Provide scalping, intraday momentum, discretionary and autonomous monitoring presets without changing execution permissions or risk policy.
- **REQ-UX-007** Financial actions display exact account/environment, instrument, side, quantity, protection, risk estimate, data freshness and execution state; no optimistic fill or unconfirmed protection.
- **REQ-UX-008** Meet WCAG 2.2 AA target for applicable UI surfaces, including keyboard, focus, semantic labels, screen reader announcements, non-color state cues and reduced motion.
- **REQ-UX-009** Enforce all permissions server-side; hidden UI controls are not authorization.

### Broker testing and deployment
- **REQ-DEP-001** Maintain broker wire, canonical adapter and OMS/EMS contracts with versioned schemas and compatibility tests.
- **REQ-DEP-002** Version instrument mappings and verify precision, size increments, contract semantics, sessions, margin and protection constraints before trading eligibility.
- **REQ-DEP-003** Provide deterministic REST session, WebSocket, order lifecycle and reconciliation state-machine tests.
- **REQ-DEP-004** Provide paper-trading models for spread, slippage, fees, financing, partial fills, rejects, latency, market sessions and stop gaps; paper results are not broker guarantees.
- **REQ-DEP-005** Simulate execution failures and prove ambiguous submission reconciliation before retry.
- **REQ-DEP-006** Use safe config defaults: one immutable `CAP_ENV` per adapter deployment and `CAP_ALLOW_TRADING=false` unless separately enabled through all required policy gates.
- **REQ-DEP-007** Treat `CAP_ALLOW_TRADING=true` as a necessary feature gate only; it cannot replace account identity, release approval, operator entitlement, risk authorization, reservation or OMS/EMS controls.
- **REQ-DEP-008** Record current broker/account/jurisdiction capability evidence and independent approvals before LIVE activation.
- **REQ-DEP-009** Provide a one-action entry point to request LIVE activation, but require preflight, required approvals, exact scope and final attributable operator confirmation.
- **REQ-DEP-010** Never disable, delete, deactivate, close or change the existence/configuration of the broker DEMO or LIVE account during deploy, rollback, emergency suspension or permission revocation.

Detailed acceptance is in [Broker Testing and Deployment](../quality/BROKER-TESTING-DEPLOYMENT-SPEC.md) and [Command Center and Workspace](../frontend/COMMAND-CENTER-AND-WORKSPACE-SPEC.md).
