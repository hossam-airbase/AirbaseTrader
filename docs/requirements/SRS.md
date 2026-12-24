# System Requirements Specification

**Version:** 1.2.0-notification-requirements | **Status:** proposed baseline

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
- **REQ-EXE-008** OMS Order and EMS ExecutionAttempt SHALL be separate aggregates with independently owned state machines; public order state SHALL not expose or conflate EMS transport states.
- **REQ-EXE-009** Each broker dispatch attempt SHALL have a unique immutable identity; ambiguous outcomes SHALL block retry, and any retry after authoritative absence SHALL use a new attempt identity and fresh risk authorization/reservation.
- **REQ-EXE-010** Broker-confirmed executions SHALL be immutable, uniquely deduplicated facts; cumulative fill quantity SHALL derive from accepted facts, and late fills/corrections SHALL be appended and reconciled.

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


## Addendum — trading mode orchestration

### Mode requirements
- **REQ-MOD-001** Support Manual, Assisted and Autonomous modes as explicit server-authoritative policy assignments scoped to operator, environment, account, strategy/agent, instrument universe and action class.
- **REQ-MOD-002** Require audited, authorized state-machine transitions with optimistic concurrency, idempotency, expiry and rejection reasons.
- **REQ-MOD-003** Route all exposure-increasing intents in every mode through the same deterministic Risk Authority, atomic reservation and OMS/EMS path.
- **REQ-MOD-004** Assisted approval shall bind to an immutable proposal hash, exact account/environment and bounded order/protection/risk fields; approval expires and any material change invalidates it.
- **REQ-MOD-005** Provide a single deliberate Approve and Execute action for a fully previewed Assisted proposal, without bypassing server-side identity, freshness, policy, risk, reservation or instrument checks.
- **REQ-MOD-006** Autonomous execution requires a scoped, expiring, revocable grant bound to strategy/agent artifact digest, environment/account, instruments, actions and risk limits.
- **REQ-MOD-007** AI/strategy agents shall not access broker credentials, raw broker endpoints or self-grant authority; their intents remain untrusted proposals subject to central policy and risk.
- **REQ-MOD-008** Operator suspension shall immediately block new autonomous exposure at the authorization boundary while preserving existing-position supervision, reconciliation and bounded risk reduction.
- **REQ-MOD-009** Mode changes and emergency intervention shall never disable, delete, deactivate, close or alter the existence/configuration of broker DEMO or LIVE accounts.
- **REQ-MOD-010** Resume requires fresh readiness, reconciliation, grant validity and audited operator approval; it cannot reuse stale approvals or restore revoked/expired grants.

Detailed contracts, state machines, race semantics, failure behavior and acceptance tests are in [Trading Mode Orchestration and Authorization](../trading/TRADING-MODE-ORCHESTRATION-SPEC.md).

## Addendum — advanced charting and analytics

### Charting and analytics requirements
- **REQ-CHT-001** Provide real-time and historical chart series with multiple timeframes, session-aware aggregation and explicit source/time provenance.
- **REQ-CHT-002** Support candlestick/OHLC, line, area, bar and clearly labeled derived chart types, including volume only where source data supports it.
- **REQ-CHT-003** Support multi-chart layouts, synchronized navigation, technical/custom indicators, drawing tools, support/resistance, trendlines, Fibonacci, market structure, volatility and momentum analysis.
- **REQ-CHT-004** Overlay strategy signals, proposed/approved intents, orders, broker acknowledgements, fills, positions, protection levels and historical trades as distinct lifecycle states.
- **REQ-CHT-005** Support deterministic historical replay and simulation using the canonical event log, injected clock and stable event ordering; replay shall be isolated from live broker execution.
- **REQ-CHT-006** Support chart templates, workspace integration, watchlists, favorites, annotations and saved user preferences without granting execution permissions.
- **REQ-CHT-007** Provide versioned market regime, trade performance, risk/reward, equity, drawdown, strategy comparison, execution quality, correlation, exposure and realized/unrealized P&L analytics.
- **REQ-CHT-008** Every metric shall expose formula/version, account/environment, currency convention, time range, data watermark, costs treatment, completeness and source lineage.
- **REQ-CHT-009** Indicator and feature computations shall be deterministic/versioned, expose warm-up and missing-data behavior, and prevent look-ahead bias.
- **REQ-CHT-010** Custom indicators shall run in resource-limited isolation without broker credentials, unrestricted network/filesystem access or trading mutation authority.
- **REQ-CHT-011** Detect stale data, sequence gaps, backpressure and analytics lag; show explicit stale/divergent/unknown states and block chart-originated exposure approvals when critical freshness is unknown.
- **REQ-CHT-012** Validate chart/analytics correctness with golden vectors, property tests, replay parity, reconciliation, security, load and accessibility tests.

Detailed architecture, data contracts, formulas, service boundaries and acceptance evidence are in [Advanced Charting, Market Analysis and Performance Analytics](../markets/ADVANCED-CHARTING-ANALYTICS-SPEC.md).


## Addendum — Black Box trade recording

- **REQ-BBX-001** Record a complete correlated lifecycle from opportunity detection through final broker reconciliation, including market context, feature snapshots, strategy/model identity and configuration, original thesis, signals, decisions, risk authorization, orders, acknowledgements, fills, position/protection changes, interventions, exits, costs, P&L references, latency, warnings and errors.
- **REQ-BBX-002** Distinguish observed facts, derived features, strategy decisions, AI recommendations, human approvals, risk decisions, OMS commands, broker acknowledgements, broker-confirmed fills and accounting postings.
- **REQ-BBX-003** Use stable trade-case and mission identifiers to correlate multiple orders, partial fills, reductions, replacements and close events without assuming one order equals one position.
- **REQ-BBX-004** Preserve append-only, versioned, attributable evidence; corrections are linked compensating events and never destructive edits.
- **REQ-BBX-005** Capture source identity, event/ingest timestamps, sequence, correlation/causation IDs, schema version, quality and integrity metadata; represent missing, late, contradictory and unknown states explicitly.
- **REQ-BBX-006** Durably capture mandatory authorization/order/fill evidence using outbox/event-log semantics; fail closed for new exposure if mandatory audit durability is unavailable.
- **REQ-BBX-007** Provide tamper-evident hashes/manifests, independent integrity anchoring, key management, privilege separation, encryption, audit of privileged access and verified backup/restore.
- **REQ-BBX-008** Reconstruct a chronological trade/mission timeline and explain entry, hold, modify, reduce and exit decisions using contemporaneous inputs and immutable rationale.
- **REQ-BBX-009** Compare intended, acknowledged, filled and reconciled execution quantities/prices/costs; distinguish requested protection from broker-confirmed protection.
- **REQ-BBX-010** Support deterministic isolated replay with pinned event sets, algorithms, configuration and clock; replay must not access live broker execution.
- **REQ-BBX-011** Generate reports with provenance, integrity verification, completeness watermark, data coverage and export audit.
- **REQ-BBX-012** Keep accounting ledger and broker reconciliation authoritative for P&L and positions; Black Box references evidence and must not create competing financial truth.
- **REQ-BBX-013** Apply privacy, secret redaction, market-data licensing, retention, legal hold, residency and export controls.
- **REQ-BBX-014** Validate capture/reconstruction with schema, idempotency, ordering, fault injection, tamper, security, replay, reconciliation and recovery tests.

Detailed design: [Black Box Trade Recorder and Mission Reconstruction](../audit/BLACK-BOX-TRADE-RECORDER-SPEC.md).

## Addendum — Intelligent notifications and audio

- **REQ-NOT-001** Deliver event-driven in-platform and desktop notifications from canonical domain events using durable inbox/history and idempotent consumers.
- **REQ-NOT-002** Maintain distinct semantic stages and visual/audio patterns for signal, intent/approval, order command, broker acknowledgement, fill execution and reconciled position state.
- **REQ-NOT-003** Provide configurable event-specific sound profiles, master/channel volume, mute, preview and accessible non-audio alternatives.
- **REQ-NOT-004** Support P0–P3 priority, severity, filtering, per-strategy/instrument/account rules, quiet hours and focus modes with critical exceptions.
- **REQ-NOT-005** Critical events cannot be silently suppressed by ordinary preferences; route through explicit critical policy and expose delivery state.
- **REQ-NOT-006** Support grouping, deduplication, expiry, acknowledgement, snooze and controlled escalation without hiding distinct fills or incidents.
- **REQ-NOT-007** Persist notification history and delivery attempts; distinguish event time from delivery time and expose failed channels.
- **REQ-NOT-008** Provide concise floating notifications and persistent critical alerts with instrument, strategy, severity, timestamp, context and authorized deep links.
- **REQ-NOT-009** Deep links must resolve authorization server-side for positions, charts, missions, trade reconstruction and system health.
- **REQ-NOT-010** Quiet hours, replay, browser permissions, OS mute and connectivity must have explicit safe behavior; replay does not emit live alerts by default.
- **REQ-NOT-011** Notification failure or acknowledgement must never change execution, risk authorization or underlying incident state.
- **REQ-NOT-012** Validate semantics, deduplication, critical routing, delivery fallback, access control, resilience, accessibility and rate-limited escalation.

Detailed design: [Intelligent Event-Driven Notification and Audio Alerts](../operations/INTELLIGENT-NOTIFICATION-AUDIO-SPEC.md).


## Addendum — Architecture non-functional requirements

These requirements are provisional measurable targets. They must be benchmarked against a declared workload and retained as acceptance evidence; they are not production SLO claims until accepted.

- **NFR-ARCH-001 — Risk authorization integrity:** 100% of exposure-increasing dispatches must carry valid, unexpired authorization bound to the exact canonical request digest, account, environment, instrument, strategy/mission, policy version and atomic reservation. Missing, mismatched, expired or reused authorization is rejected.
- **NFR-ARCH-002 — Broker-account preservation:** Airbase exposes no code path or automated operation that disables, deletes, deactivates or closes Capital.com DEMO or LIVE accounts. Emergency controls restrict Airbase permissions only.
- **NFR-ARCH-003 — Environment isolation:** zero successful cross-environment secret access or broker-route access. DEMO and LIVE use separate identities, secrets, network policy, storage scope and release gates.
- **NFR-ARCH-004 — Audit durability:** no acknowledged critical risk, authorization, order, fill or position event may be lost after process crash. Prove with transactional-outbox fault injection and restore tests.
- **NFR-ARCH-005 — Execution correctness:** ambiguous broker submission is never blindly retried; acknowledgement is never treated as fill; close request is never treated as confirmed flatness.
- **NFR-ARCH-006 — Deterministic replay:** identical versioned input events, configuration, policy and clock produce identical deterministic domain outputs and event digests.
- **NFR-ARCH-007 — Control-plane availability:** provisional monthly target 99.9% for Airbase-operated authenticated control-plane endpoints; external broker and public-network outages are reported separately.
- **NFR-ARCH-008 — Recovery:** RPO/RTO are defined only after hosting and data-tier selection; new exposure remains blocked for an affected scope until broker reconciliation and integrity checks pass.
- **NFR-ARCH-009 — Latency:** local UI feedback p95 <=200 ms and internal risk-decision p99 <=50 ms under a documented baseline workload. These budgets exclude broker round-trip and execution confirmation.
- **NFR-ARCH-010 — Throughput:** sustain 3x measured expected peak event rate without loss of critical events; queue saturation triggers backpressure and safe admission control.
- **NFR-ARCH-011 — Security:** MFA/step-up for account selection, policy mutation and LIVE release; least-privilege service identities and authorization at every service boundary.
- **NFR-ARCH-012 — Observability:** 100% of material order/risk transitions correlate across intent, reservation, OMS, broker report and reconciled position; secrets and full account identifiers are redacted.
- **NFR-ARCH-013 — Contract compatibility:** APIs and events are versioned; compatibility tests gate producer/consumer changes; breaking changes require migration and deprecation plan.
- **NFR-ARCH-014 — Reproducible builds:** clean-checkout builds use pinned toolchains and dependencies; release artifacts carry source commit, SBOM and provenance.
- **NFR-ARCH-015 — Worker isolation:** strategy and AI workers have CPU, memory, process, file and event-rate limits; runaway workers are quarantined without stopping central position management.
- **NFR-ARCH-016 — Accessibility:** core operator workflows target WCAG 2.2 AA, verified by automated and manual review.
- **NFR-ARCH-017 — Data quality:** missing, stale, out-of-order and contradictory market/account data are explicitly represented; invalid critical snapshots cannot authorize new exposure.
- **NFR-ARCH-018 — Operational maintainability:** every critical component has a named owner, health/readiness contract, dashboard, alert policy, runbook and tested recovery procedure.

Detailed architecture constraints and measurement rules: [Architecture Implementation Baseline](../architecture/ARCHITECTURE-IMPLEMENTATION-BASELINE.md).


## Addendum — Backend and infrastructure requirements

- **REQ-BE-001 — Service ownership:** each backend service/module SHALL declare a bounded context, authoritative data, owner, permitted interfaces, forbidden responsibilities, readiness semantics, SLO, runbook and recovery test.
- **REQ-BE-002 — Modular boundaries:** cross-context writes and direct access to another module's persistence SHALL be prohibited; contracts and published read models are the integration boundary.
- **REQ-BE-003 — Financial persistence:** monetary, price and quantity values SHALL use decimal/fixed precision with explicit currency and instrument precision; binary floating point SHALL NOT be used for financial authority.
- **REQ-BE-004 — Environment binding:** broker-facing aggregates SHALL bind immutably to DEMO or LIVE and an internally referenced, operator-verified broker account. No fallback or runtime environment switch is permitted.
- **REQ-BE-005 — Referential integrity:** broker account references SHALL not cascade-delete financial evidence. Airbase SHALL expose no operation to disable, delete, deactivate or close Capital.com DEMO or LIVE accounts.
- **REQ-BE-006 — Transactional outbox:** state changes requiring event publication SHALL commit with their outbox event atomically; consumers SHALL deduplicate using durable inbox receipts.
- **REQ-BE-007 — Idempotency:** every mutating API/command SHALL bind an idempotency key to a canonical request digest and stored outcome; key reuse with a different digest SHALL fail.
- **REQ-BE-008 — API contracts:** REST APIs SHALL be versioned, described in OpenAPI 3.1, use object-level authorization, safe problem responses, optimistic concurrency and decimal strings for financial values.
- **REQ-BE-009 — Internal protocols:** gRPC calls SHALL use workload identity/mTLS, deadlines and explicit retry policies; external broker submission SHALL not be blindly retried.
- **REQ-BE-010 — Streaming:** WebSocket subscriptions SHALL enforce per-topic account/environment authorization, sequence/gap detection, replay and bounded backpressure; disconnect SHALL have no trading side effect.
- **REQ-BE-011 — Broker adapter isolation:** only the broker adapter SHALL hold broker credentials and broker network egress. All mutations require an integrity-protected authorization bound to exact request digest, environment and account.
- **REQ-BE-012 — Broker outcome semantics:** acknowledgement SHALL not imply execution; ambiguous submit SHALL enter SUBMISSION_UNKNOWN and require reconciliation before retry.
- **REQ-BE-013 — Capability evidence:** broker operations SHALL be gated by versioned account/instrument capability evidence; UNKNOWN capability SHALL block dependent mutations. Broker facts remain VERIFY_AGAINST_BROKER_SPEC until verified.
- **REQ-BE-014 — IAM:** human access SHALL use OIDC and MFA; service access SHALL use least-privilege workload identities; RBAC/ABAC decisions SHALL bind operation and resource scope.
- **REQ-BE-015 — Secret hygiene:** application databases, logs, events, traces, prompts and exports SHALL contain secret references only, never plaintext broker credentials/tokens.
- **REQ-BE-016 — Configuration integrity:** security-sensitive configuration SHALL be schema-validated, immutable when published, digest-addressed, approved and rollback-capable. Feature flags alone SHALL never authorize LIVE execution.
- **REQ-BE-017 — Observability:** material order/risk transitions SHALL correlate across service boundaries; logs SHALL be structured and redacted; metrics SHALL avoid unbounded cardinality.
- **REQ-BE-018 — Backup/recovery:** critical stores SHALL have encrypted backups, tested restore procedures, integrity checks and broker reconciliation before new exposure resumes. RPO/RTO remain OPEN until topology and business-impact analysis are approved.
- **REQ-BE-019 — Recovery safety:** replay/restore SHALL not replay broker side effects; recovered broker state SHALL be treated as stale until reconciled. Emergency recovery SHALL preserve broker account existence/configuration.

Implementation contracts: [Backend service specifications](../backend/SERVICE-AND-MODULE-SPECIFICATIONS.md), [data specification](../backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md), [API/protocol specification](../backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md), [streaming specification](../backend/WEBSOCKET-AND-STREAMING-SPECIFICATION.md), [broker contracts](../backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md), [IAM/configuration](../backend/IAM-AUTHORIZATION-AND-CONFIGURATION-SPECIFICATION.md), [operations/recovery](../backend/OBSERVABILITY-LOGGING-AND-RECOVERY-SPECIFICATION.md).


## Addendum — trading and quantitative engineering requirements

### Strategy runtime and signal integrity
- **REQ-QUANT-001 Strategy SDK:** Strategies SHALL consume typed, versioned context and emit canonical TradeIntent proposals; they SHALL have no broker credentials, direct broker network egress or order mutation capability.
- **REQ-QUANT-002 Determinism:** Decisions and feature calculations SHALL be reproducible from ordered inputs, immutable configuration, artifact/SDK versions and injected clock/seed.
- **REQ-QUANT-003 Lifecycle:** Deployment, warm-up, activation, pause, resume, quarantine and retirement SHALL be explicit audited transitions bound to immutable artifact digests.
- **REQ-QUANT-004 Signal lineage:** Signals/features SHALL retain source, event/receive time, quality, sequence, feature version and dataset lineage; stale, missing, out-of-order or lookahead-contaminated inputs SHALL be non-actionable.
- **REQ-QUANT-005 Canonical intent:** Intents SHALL be immutable, schema-versioned proposals with explicit account/environment/instrument scope, expiry, quantity/notional bounds, thesis, invalidation, protection proposal, evidence references and idempotency identity.

### Order, execution and positions
- **REQ-QUANT-006 OMS authority:** OMS SHALL own canonical order identity, intent linkage, state transitions, amendment/cancel history and idempotency; local acceptance, broker acknowledgement and execution SHALL remain distinct.
- **REQ-QUANT-007 EMS boundary:** Only EMS/broker adapter SHALL dispatch broker mutations, after revalidating authorization digest, scope, expiry, capability evidence, reservation and emergency restriction state.
- **REQ-QUANT-008 Unknown outcomes:** Ambiguous broker submission SHALL enter an explicit unknown state and be reconciled before retry; blind resubmission is prohibited.
- **REQ-QUANT-009 Position truth:** Position projections SHALL derive from broker-confirmed executions and reconciliation; close requested is not flat, and flatness requires broker-confirmed evidence.
- **REQ-QUANT-010 Protection truth:** Internal stop logic, requested broker amendments and broker-confirmed protection SHALL be separately represented.

### Risk, allocation and intelligent management
- **REQ-QUANT-011 Risk authority:** Every exposure-increasing intent SHALL receive deterministic central authorization and atomic capacity reservation; unavailable/stale critical inputs SHALL fail closed.
- **REQ-QUANT-012 Risk calculation:** Sizing SHALL account for stop distance, contract multiplier, currency conversion, spread, slippage, fees, financing, margin, instrument constraints and stress/gap buffers using explicit decimal precision and conservative rounding.
- **REQ-QUANT-013 Allocation hierarchy:** Mission/strategy/instrument allocations SHALL respect parent budgets under concurrent reservations; allocation alone SHALL NOT authorize execution.
- **REQ-QUANT-014 Intelligent trade management:** ITM SHALL emit evidence-backed, version-bound proposals; it SHALL NOT call brokers or bypass Risk Authority/OMS. Reallocation SHALL create a fresh intent and risk decision.

### Research, simulation and measurement
- **REQ-QUANT-015 Backtest reproducibility:** Backtests SHALL be content-addressed by strategy, code, configuration, engine, dataset, seed and execution/cost model; they SHALL be isolated from LIVE credentials/endpoints.
- **REQ-QUANT-016 Simulation fidelity:** Paper, historical replay, stochastic simulation and broker DEMO integration SHALL declare distinct fidelity profiles and shall never be presented as equivalent evidence.
- **REQ-QUANT-017 Strategy validation:** Promotion SHALL require correctness/security, out-of-sample and walk-forward evaluation, robustness/cost stress, operational tests and explicit review; metrics alone SHALL NOT authorize LIVE execution.
- **REQ-QUANT-018 Performance attribution:** Reports SHALL derive financial facts from Portfolio Accounting and distinguish realized/unrealized results, cash flows, fees, spread, slippage, financing and FX without double counting.
- **REQ-QUANT-019 Execution analytics:** Execution metrics SHALL preserve source timestamps, clock quality, quote freshness, benchmark definitions and completeness; estimates SHALL NOT replace broker facts or ledger postings.

See [docs/quant](../quant/README.md). Each requirement maps to owner, API/event/schema, tests and evidence.

## Addendum — AI engineering requirements

- **REQ-AI-010 Architecture boundary:** AI services SHALL operate as an advisory/proposal plane; deterministic domain services retain identity, risk, reservation, OMS/EMS, reconciliation, accounting and audit authority.
- **REQ-AI-011 Agent manifest:** Every agent SHALL have an immutable versioned manifest, owner, artifact digest, purpose, schemas, model/prompt references, capabilities, environment scope, resource limits and lifecycle state.
- **REQ-AI-012 Runtime isolation:** Agent workers SHALL use short-lived workload identity, bounded resources, ephemeral workspace and deny-by-default egress; they SHALL have no broker credentials, secret reads or trading database write access.
- **REQ-AI-013 Delegation:** Child agents SHALL receive explicit narrower grants, bounded deadlines and schemas; parent permissions SHALL NOT be inherited implicitly; cancellation and fan-out limits SHALL be enforced.
- **REQ-AI-014 Message integrity:** Agent messages SHALL be authenticated, schema-versioned, correlated, scoped, expiring and idempotently consumed; replay SHALL NOT cause side effects.
- **REQ-AI-015 Model registry:** Every production model integration SHALL record provider/revision, adapter, modality, classification ceiling, region, retention/training terms, evaluation and approval state.
- **REQ-AI-016 Inference contract:** Inference APIs SHALL enforce object-level authorization, purpose, environment, classification, deadlines, budgets, idempotency and safe errors; no broker execution or LIVE activation endpoint SHALL exist.
- **REQ-AI-017 Tool authorization:** All tool calls SHALL pass the deny-by-default Tool Gateway, which rechecks principal, agent version, user delegation, exact action/resource/schema, expiry, rate budget and revocation at dispatch.
- **REQ-AI-018 Forbidden capabilities:** AI SHALL NOT read secrets, mutate risk policy or grants, call broker APIs, execute orders, activate LIVE, alter broker account lifecycle or rewrite audit evidence.
- **REQ-AI-019 Context provenance:** Context snapshots SHALL be permission-filtered, minimized, classified, versioned, time-bounded and source-attributed; retrieved content SHALL be treated as untrusted data.
- **REQ-AI-020 Memory controls:** AI memory SHALL be purpose-bound, scoped, expiring, auditable and non-authoritative; it SHALL NOT store credentials, hidden chain-of-thought or substitute for current broker/risk state.
- **REQ-AI-021 Safety:** Provider/agent failure, stale context or policy/audit unavailability SHALL fail closed for consequential tool side effects while preserving risk, reconciliation, position visibility and operator controls.
- **REQ-AI-022 Evaluation:** Model/agent promotion SHALL require versioned holdout evaluation, red-team testing, security/privacy review, shadow/canary evidence, monitoring, rollback and independent approval.
- **REQ-AI-023 Decision audit:** Consequential AI tasks, context digests, model/prompt revisions, tool decisions/results, human review and downstream domain decisions SHALL be append-only and reconstructable.
- **REQ-AI-024 Reproducibility:** AI evidence SHALL declare exact/configuration/evidence reconstruction or nondeterministic replay class; hosted stochastic outputs SHALL NOT be represented as exactly reproducible without evidence.
- **REQ-AI-025 Provider privacy:** Provider routing SHALL enforce data minimization, residency, retention/training policy and approved classification; secrets and unnecessary personal/account data SHALL never be transmitted.

See [AI engineering specifications](../ai/README.md). Each requirement must map to an owner, policy/API/schema, negative tests, evaluation artifact and operational evidence.


## Addendum — Capital.com broker integration requirements

- **REQ-BRK-001 Environment isolation:** Capital.com DEMO and LIVE adapters SHALL use explicit immutable environment binding, separate credential references, session stores, endpoint allowlists and authorization scopes; no fallback or automatic account switch is permitted.
- **REQ-BRK-002 Credential isolation:** Only the broker adapter workload SHALL resolve broker API keys/passwords/session tokens; secrets SHALL never appear in source, UI, logs, traces, events or ordinary database fields.
- **REQ-BRK-003 Session lifecycle:** Authentication SHALL use the documented broker flow, bounded single-flight refresh, expiry/revocation handling and account-identity revalidation; cryptographic details require pinned official schema and test vectors.
- **REQ-BRK-004 Read-only discovery:** Initial broker discovery SHALL enforce a platform-side deny-all-mutations policy, regardless of broker API-key privilege class, with negative tests proving no mutation request is transmitted.
- **REQ-BRK-005 Endpoint contracts:** Broker wire schemas and endpoint mappings SHALL be versioned, source-linked, sanitized, digest-pinned and tested independently from canonical Airbase contracts.
- **REQ-BRK-006 Instrument mapping:** Every broker epic SHALL map to a versioned canonical instrument with verified precision, quantity limits, contract semantics, currency, sessions, margin/protection capability and provenance; missing risk-relevant metadata SHALL prohibit new exposure.
- **REQ-BRK-007 Market data:** Quote/history/stream data SHALL retain broker event time, receive time, quality, delay, source and mapping revision; stale/gapped data SHALL be explicit and fail closed for new exposure.
- **REQ-BRK-008 Stream recovery:** WebSocket reconnect SHALL restore subscriptions, backfill gaps through REST and preserve explicit data-gap state; bounded backpressure SHALL never silently drop execution/position evidence.
- **REQ-BRK-009 Authorized execution:** Only EMS SHALL call broker mutation methods, and only with a current authorization bound to exact command digest, account, environment, instrument, risk decision, reservation, policy and expiry.
- **REQ-BRK-010 Unknown outcomes:** Any ambiguous broker mutation SHALL enter SUBMISSION_UNKNOWN and reconcile through confirmations, orders, positions and transaction evidence before retry; no exactly-once claim is permitted.
- **REQ-BRK-011 Position truth:** Position/order/protection projections SHALL be reconciled to broker evidence; close requested SHALL not imply flat, and broker-confirmed protection SHALL be distinguished from desired/internal protection.
- **REQ-BRK-012 Error and quota handling:** Errors SHALL be normalized and endpoint-scoped throttling SHALL respect current broker limits, reserve capacity for reconciliation and avoid blind mutation retries.
- **REQ-BRK-013 Recovery:** After session/stream/network/database recovery, account identity, in-flight commands, orders, positions, transactions and market-data gaps SHALL be reconciled before new exposure is enabled.
- **REQ-BRK-014 Integration evidence:** Broker integration SHALL pass unit/property, contract, integration, DEMO, security, fault-injection, recovery and soak tests with commit/config/spec/test provenance.
- **REQ-BRK-015 LIVE release gate:** LIVE mutation SHALL require a signed expiring release authorization bound to exact artifacts/configuration/account/instruments/risk policy and independent engineering, risk, legal/regulatory and operator approvals; AI/CI cannot self-authorize.
- **REQ-BRK-016 Account preservation:** Airbase SHALL NOT disable, delete, deactivate, close or modify the existence/configuration of Capital.com DEMO or LIVE accounts. Broker account lifecycle and account-preference endpoints SHALL be absent from the Airbase adapter command surface.

See [Broker Integration Engineering](../broker/README.md). Broker-specific facts remain `VERIFY_AGAINST_BROKER_SPEC` until pinned and verified against current official documentation and the operator-selected account.


## Addendum — Frontend and UX requirements

- **REQ-UX-001 Shell invariants:** The frontend SHALL persistently expose environment, selected account identity, Airbase trading permission, risk state, broker connectivity and critical incidents; workspace customization SHALL NOT hide these controls or states.
- **REQ-UX-002 Authority separation:** The frontend SHALL remain a presentation/command client and SHALL NOT implement authoritative risk, order, fill, position, portfolio, permission or LIVE activation decisions.
- **REQ-UX-003 Data semantics:** Every financial/operational datum SHALL distinguish broker-confirmed, Airbase-computed, AI-recommended, operator-input, pending, stale and unknown states with source and timestamps.
- **REQ-UX-004 Command lifecycle:** Every mutation SHALL use a typed, idempotent backend command; HTTP acceptance, broker acknowledgement, execution/fill and reconciled position SHALL be separate UI states.
- **REQ-UX-005 Confirmation binding:** Exposure-increasing approvals SHALL be bound to exact immutable payload digest, account/environment, policy version and expiry; edits invalidate prior approval.
- **REQ-UX-006 Workspace safety:** Workspace import/export and layout preferences SHALL reject executable/privileged content and SHALL NOT alter broker accounts, account selection, environment, permissions, risk policy or LIVE activation.
- **REQ-UX-007 Frontend security:** The client SHALL NOT connect directly to Capital.com or store broker/API secrets; backend SHALL enforce object-, account- and environment-level authorization for every query, stream and command.
- **REQ-UX-008 State isolation:** Client caches and subscriptions SHALL be partitioned by environment/account and cleared or segregated on logout/context change; DEMO data SHALL never render as LIVE data.
- **REQ-UX-009 Streaming integrity:** Clients SHALL deduplicate events, detect sequence gaps, recover through replay/snapshot and expose stale state; execution/position evidence SHALL not be silently dropped.
- **REQ-UX-010 Accessibility:** Applicable interfaces SHALL target WCAG 2.2 AA, keyboard operation, visible focus, semantic announcements, scalable text, reduced motion and non-color status encoding.
- **REQ-UX-011 Responsive behavior:** Critical environment/account/risk status SHALL remain available across compact, medium, wide and workstation layouts; financial workflows SHALL be redesigned, not merely shrunk, for narrow screens.
- **REQ-UX-012 Design system:** Shared components SHALL consume versioned semantic tokens, document accessibility and state contracts, and undergo visual regression and token validation.
- **REQ-UX-013 Screen completeness:** Every route SHALL define roles, query/stream/command contracts, loading/empty/stale/error/unknown/denied states, provenance, telemetry and E2E tests.
- **REQ-UX-014 Financial precision:** Money, price and quantity SHALL be transported as canonical decimal strings and displayed with explicit currency/unit; client binary floating-point SHALL not be authoritative.
- **REQ-UX-015 Emergency UX:** Airbase suspension SHALL block new Airbase-originated exposure while preserving account visibility, existing-position monitoring and reconciliation; it SHALL NOT disable, delete, deactivate, close or modify the existence/configuration of Capital.com DEMO or LIVE accounts.
- **REQ-UX-016 AI presentation:** AI recommendations SHALL be visibly labelled, sourced/versioned and non-authoritative; UI SHALL not convert model output into a command without the normal permission and risk workflow.
- **REQ-UX-017 Evidence and audit:** Consequential operator actions, command correlation IDs, approval digest and result/evidence references SHALL be auditable without logging credentials or sensitive secrets.
- **REQ-UX-018 Performance and resilience:** UI budgets SHALL be measured on versioned device/browser/network profiles; failure of an optional panel SHALL not blank critical status or order/position monitoring.
- **REQ-UX-019 Order lifecycle projection:** Orders UI SHALL map canonical OMS states to user-facing labels/actions, expose EMS attempt diagnostics only under separate authorization, disable retry for unresolved attempts, and never represent acknowledgement as fill or cancel request as cancellation.

See [Frontend and UX Engineering](../frontend/FRONTEND-UX-ENGINEERING-PACKAGE.md). These requirements specify intended behavior and do not imply frontend implementation or accessibility certification.


## Addendum — notification engineering requirements

- **REQ-NOT-013** Canonical notification events shall preserve source event identity, source authority, semantic class/stage, schema version, source/recorded timestamps, recipient scope, environment/account references, correlation/causation IDs, dedupe key, replay marker and payload provenance.
- **REQ-NOT-014** Signal, intent, order command, broker acknowledgement, partial/full execution, reconciled position, protection, accounting, strategy, mission and system events shall have distinct semantic labels; unknown outcomes shall remain explicitly unknown.
- **REQ-NOT-015** Notification ingestion shall consume transactional outbox events with at-least-once delivery, idempotent processing, deterministic deduplication, bounded queues and recoverable dead-letter handling.
- **REQ-NOT-016** Every read, delivery, stream, acknowledgement, preference update and deep-link resolution shall enforce tenant/user/workspace/environment/account authorization server-side; DEMO and LIVE scopes shall never cross.
- **REQ-NOT-017** Priority and severity shall be separate versioned policy dimensions with explainable classification and recipient/channel routing.
- **REQ-NOT-018** P0 critical notifications shall persist and route despite quiet hours and ordinary user filters; P0/P1 escalation shall be policy-driven, idempotent and observable.
- **REQ-NOT-019** Deduplication/grouping shall preserve every source event and MUST NOT collapse distinct fills, order outcomes, position transitions or risk incidents.
- **REQ-NOT-020** Acknowledgement, snooze, delivery receipt and authoritative incident resolution shall be distinct states; acknowledgement shall never resolve a source incident.
- **REQ-NOT-021** Preferences shall be versioned and scoped, support optimistic concurrency and user customization, and shall not override mandatory critical routing, persistence or visual fallback.
- **REQ-NOT-022** Audio catalogue entries shall map stable sound IDs to semantic class/stage, policy eligibility, accessible text, asset provenance/license and playback constraints; replay is silent by default.
- **REQ-NOT-023** Visual notifications and inbox shall expose semantic stage, authority, freshness, environment/account scope, timestamps and status; applicable surfaces shall meet WCAG 2.2 AA target and reduced-motion requirements.
- **REQ-NOT-024** Notification APIs and streams shall be versioned, authenticated, idempotent where mutating, cursor-resumable and schema-validated; notification actions shall not issue broker commands or mutate risk/account lifecycle/LIVE state.
- **REQ-NOT-025** Channel failure, permission denial, client offline state, backpressure, retry exhaustion and escalation lateness shall be visible and measured; notification failure shall not affect execution or risk.
- **REQ-NOT-026** Replayed events shall be explicitly labelled, isolated from live alert routing and shall not trigger live audio or external escalation by default.

Detailed specifications: [Notification architecture and event taxonomy](../operations/NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md), [Priority, escalation and delivery](../operations/NOTIFICATION-PRIORITY-ESCALATION-AND-DELIVERY.md), [Audio alert catalog and mapping](../operations/AUDIO-ALERT-CATALOG-AND-SOUND-MAPPING.md), [Visual notification and accessibility](../operations/VISUAL-NOTIFICATION-AND-ACCESSIBILITY-SPEC.md), and [Notification API and preference contracts](../operations/NOTIFICATION-API-AND-PREFERENCE-CONTRACTS.md).


## Interactive tool guidance and contextual help requirements

- **HELP-001–020** define help identity coverage, accessible tooltip surfaces, contextual consequence explanations, onboarding/tutorial safety, independent server-side authorization, digest-bound confirmation, version/permission-aware search, shortcut safety, canonical links, content governance, inert content, AI source citation/no command authority, privacy-minimized telemetry, failure isolation, critical-warning availability, lifecycle controls and WCAG 2.2 AA.

Detailed specification: [Interactive Tool Guidance and Contextual Help](../frontend/INTERACTIVE-TOOL-GUIDANCE-AND-CONTEXTUAL-HELP-SPEC.md).


## Addendum — production software engineering requirements

The following requirements are governed by [Production Software Engineering Standards](../engineering/PRODUCTION-SOFTWARE-ENGINEERING-STANDARDS.md) and [Production Engineering Reference Research](../research/PRODUCTION-ENGINEERING-REFERENCE-RESEARCH.md).

- **ENG-001** All production code SHALL have a named domain/component owner and explicit module/API boundaries.
- **ENG-002** Critical domain logic SHALL be independent of transport, UI and vendor-specific SDKs.
- **ENG-003** Financial values SHALL use exact decimal/fixed-point representations and explicit currency/unit semantics.
- **ENG-004** Critical state machines SHALL model pending, rejected, confirmed and unknown states explicitly and reject illegal transitions.
- **ENG-005** Every external and inter-service contract SHALL be versioned, validated and governed by a compatibility policy.
- **ENG-006** Asynchronous boundaries SHALL define bounded queues, deadlines, cancellation, backpressure, ordering and shutdown behavior.
- **ENG-007** Retries SHALL be bounded and require idempotency or a stable idempotency key/payload digest; ambiguous broker outcomes SHALL reconcile before retry.
- **ENG-008** Every command, query, stream and object access SHALL enforce server-side least-privilege and account/environment scope.
- **ENG-009** Broker credentials and broker network egress SHALL be restricted to the broker adapter; secrets SHALL never enter source, logs or client bundles.
- **ENG-010** Production dependencies SHALL be pinned and covered by SBOM, license, vulnerability and provenance review.
- **ENG-011** CI SHALL run risk-appropriate format, lint, type, build, test, security and contract checks against the exact candidate commit.
- **ENG-012** Critical financial workflows SHALL have unit, property/state-machine, contract, integration, fault-injection and replay evidence as applicable.
- **ENG-013** Performance claims SHALL cite reproducible workload, environment, dataset, configuration and percentile/resource measurements.
- **ENG-014** Services SHALL expose actionable health/readiness, structured redacted logs, metrics, traces and correlation identifiers.
- **ENG-015** Critical components SHALL have documented failure modes, recovery procedures, runbooks and tested backup/restore or replay paths.
- **ENG-016** Every implementation PR SHALL include requirements traceability, architecture/security impact, tests, telemetry, docs and rollback/recovery notes.
- **ENG-017** Technology adoption SHALL require a comparative decision dossier and approved ADR; popularity alone SHALL NOT justify adoption.
- **ENG-018** Reference-engine components SHALL undergo pinned-source, license, security, test-evidence, workload and architecture-fit review before adoption.
- **ENG-019** AI-generated or third-party-derived code SHALL receive the same provenance, legal, security, testing and human review as other code.
- **ENG-020** No implementation, test, migration, rollback or emergency workflow SHALL disable, delete, deactivate, close or alter the existence/configuration of Capital.com DEMO or LIVE accounts.


## Addendum — performance, latency, throughput and reliability requirements

Detailed definitions, provisional budgets, benchmark methods, degradation behavior and verification criteria are governed by [Performance, Latency, Throughput and Reliability Specification](../quality/PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md). All targets remain hypotheses until measured and approved.

- **PERF-001–003** Define precise monotonic-clock latency boundaries for ingress, event dispatch, signal, strategy, risk, OMS/EMS, broker communication, execution confirmation, reconciliation and UI; internal and external durations SHALL remain separate.
- **PERF-004–006** SLOs SHALL define population, denominator, exclusions, windows, percentiles, workloads and alerts; benchmarks SHALL report distributions, max, sample count, errors and resource/queue metrics.
- **PERF-007–008** Versioned workload manifests SHALL define baseline, burst and degraded profiles; demonstrate 3× measured peak throughput without critical-event loss or obtain an approved capacity exception.
- **PERF-009–011** Queues, retries, fan-out and worker resources SHALL be bounded; critical events cannot be silently dropped; optional workloads cannot starve risk, OMS/EMS, reconciliation or position management.
- **PERF-012–014** Risk invariants remain enforced under load; internal order latency ends at adapter dispatch; broker objectives derive from verified capabilities and unverified facts carry VERIFY_AGAINST_BROKER_SPEC.
- **PERF-015–018** Reconciliation exposes age/mismatch/convergence; availability separates service and safe-trading availability; acknowledged critical events are durable/replayable; affected exposure remains blocked until evidence-backed recovery completes.
- **PERF-019–023** UI feedback and remote freshness are separate; degradation is fail-safe; performance changes include reproducible before/after evidence; no HFT/guaranteed ultra-low-latency claims without evidence; Capital.com DEMO/LIVE account existence/configuration is preserved through all optimization, test, failover and rollback paths.
