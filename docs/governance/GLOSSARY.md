# Airbase Trader Pro — Canonical Glossary

**Document ID:** AIRBASE-GOV-TERM-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed terminology baseline  
**Owner:** Engineering Governance / Domain Architecture  
**Last reviewed:** 2026-12-24  
**Applicable baseline:** Airbase Trader Pro engineering baseline 1.x  
**Authority:** Canonical terminology for engineering, UI, API, event, data and operational documentation.

## 1. Rules

Use the defined term consistently. Do not use synonyms for distinct lifecycle states. New normative terms require an entry here before adoption. Acronyms are expanded at first use in user-facing documentation. Broker-specific terms retain the broker's exact meaning and are distinguished from Airbase canonical concepts.

## 2. Platform and architecture

| Term | Canonical definition |
|---|---|
| Airbase Trader Pro | The complete trading operations platform, including control, intelligence, strategy, execution, risk, evidence, research and workstation capabilities. |
| Bounded context | A domain boundary within which a model and its terminology have one consistent meaning and owner. |
| Service | An independently deployable or operationally isolated runtime unit with explicit ownership and contracts. A module is not automatically a service. |
| Module | A cohesive code unit within a deployable, with explicit interfaces and dependency direction. |
| Port | A domain/application-owned interface to an external capability. |
| Adapter | An implementation translating an external system's protocol and semantics into a canonical Airbase port/contract. |
| Source of truth | The single designated authority for a specific fact or definition. |
| Read model / projection | A derived query representation; not authoritative over its source facts. |
| ADR | Architecture Decision Record documenting context, decision, alternatives, consequences and status. |
| C4 | Context, Container, Component and Code architecture-view model. |
| SLO / SLI | Service Level Objective / Service Level Indicator: target and measured service reliability/performance respectively. |

## 3. Trading and execution

| Term | Canonical definition |
|---|---|
| Broker account reference | Airbase-owned stable reference to an external broker account; it is not the broker account itself and does not confer account lifecycle authority. |
| Environment | Explicit isolated execution scope, initially DEMO or LIVE. |
| TradeIntent | Broker-neutral proposal to open, modify or close exposure; not an order and not authorization. |
| RiskDecision | Deterministic server-side result authorizing, denying, deferring or rejecting stale/unavailable evaluation of an intent. |
| RiskReservation | Atomic reservation of Airbase risk capacity bound to a specific approved request and policy version. |
| Order | Airbase OMS aggregate representing an authorized execution request and its lifecycle. |
| Execution attempt | A single externally dispatched attempt associated with an order and idempotency identity. |
| Broker acknowledgement | Broker response indicating that a request was accepted/recognized; not proof of a fill. |
| Fill / execution | Broker-confirmed executed quantity and price, represented as an immutable fact. |
| Partial fill | A confirmed execution of less than the remaining order quantity. |
| SUBMISSION_UNKNOWN | State indicating that submission outcome cannot yet be established; reconciliation is required before retry. |
| Reconciliation | Comparison of broker facts with Airbase records/projections, classifying matches, missing facts and discrepancies. |
| Position projection | Derived view of broker-confirmed position facts; never a substitute for broker confirmation. |
| Protection | Stop/limit or other broker/platform controls intended to constrain position outcomes; exact semantics are capability-specific. |
| ITME | Intelligent Trade Management Engine; evaluates position context and proposes policy-bounded management actions. |
| Exposure-increasing action | Any command that opens or increases potential financial exposure or risk capacity consumption. |
| Risk-reducing action | A separately authorized action intended to reduce exposure; still requires broker capability and confirmation. |
| Emergency suspension | Restriction of Airbase-originated new exposure; does not disable, close or modify the existence/configuration of broker accounts. |

## 4. Data, contracts and events

| Term | Canonical definition |
|---|---|
| API contract | Versioned request/response interface including semantics, authorization, errors and compatibility policy. |
| Event | Immutable statement that a fact occurred; named in past tense and distinct from a command. |
| Event envelope | Common metadata surrounding a typed event payload, including ID, type, version, producer, timestamps and correlation. |
| Schema version | Version of a specific payload/storage contract, independent of platform release version. |
| Aggregate | Consistency boundary with an identity, authoritative owner and versioned state transitions. |
| Aggregate version | Monotonic version for a specific aggregate's accepted state changes. |
| Idempotency key | Client/producer-supplied identity that makes repeated delivery of the same logical request safe and detectable. |
| Correlation ID | Identifier linking related operations across service boundaries. |
| Causation ID | Identifier of the command/event that directly caused another event. |
| Outbox | Transactionally persisted message record published after the owning state change commits. |
| Inbox | Consumer receipt/deduplication record preventing repeated internal effects. |
| Contract compatibility | Ability of supported consumers/producers and stored records to continue operating correctly across a version change. |
| Migration | Versioned, ordered transformation of persistent schema/data with explicit recovery behavior. |
| Provenance | Evidence describing the origin, transformation and integrity of data or an artifact. |

## 5. Quality, AI and operations

| Term | Canonical definition |
|---|---|
| Deterministic replay | Re-execution from immutable inputs, controlled clock/randomness and stable ordering to reproduce a defined result. |
| Backtest | Historical strategy evaluation using recorded market data and an explicit execution/cost model. |
| Simulation | Controlled execution against a virtual clock and modeled venue/market behavior. |
| Paper trading | Non-real-capital execution validation using a broker demo environment or simulator, explicitly identified. |
| AI recommendation | Non-authoritative model output; cannot approve risk, dispatch orders or override policy. |
| Tool grant | Scoped, expiring authorization for an agent to invoke a named capability. |
| Failure injection | Deliberately induced fault used to verify safe behavior and recovery. |
| Acceptance evidence | Immutable or attributable artifact proving a stated test/review/gate passed for a specific commit, environment and version. |
| DEMO | Broker demo environment, isolated from LIVE credentials, state, permissions and execution paths. |
| LIVE | Real-capital broker environment; activation requires explicit release gates and operator authorization. |

## 6. State vocabulary rules

- **Requested** means a command was submitted to Airbase.
- **Accepted** means the owning Airbase service accepted the command for processing.
- **Authorized** means the relevant policy authority granted permission for the exact request and validity window.
- **Dispatched** means Airbase initiated the external request.
- **Acknowledged** means the broker reported acceptance/recognition.
- **Filled** means a broker-confirmed execution fact exists.
- **Cancelled** means cancellation is confirmed; a cancel request alone is not cancellation.
- **Unknown** means authoritative outcome is unresolved and must not be treated as success or failure.
- **Suspended** means Airbase permission/state is restricted; it does not imply broker account closure or deactivation.

## 7. Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0-proposed | 2026-12-24 | Initial canonical glossary. |


## Position and broker identity vocabulary

| Term | Canonical meaning |
|---|---|
| NETTING | Broker account mode where same-instrument opposing executions reduce, close or reverse a single broker-defined net position scope. |
| HEDGING | Broker account mode where independent position identities may coexist for the same instrument, including opposing sides. |
| UNKNOWN position mode | Account mode not yet read/verified for the selected broker account; never coerce to NETTING or HEDGING. |
| Broker position reference | Stable broker identity for a confirmed position (Capital.com uses `dealId` for a confirmed trade). |
| dealReference | Asynchronous broker command/confirmation reference; not a position ID or proof of final execution. |
| affectedDeals | Broker confirmation list of affected deal IDs; one opening command may create multiple position identities. |
| Position projection | Rebuildable Airbase view of broker-confirmed position facts and internal allocations; not the broker source of truth. |
| Source watermark | Monotonic source sequence/version proving which broker facts have been applied to a projection. |
| CLOSED | Terminal Airbase position state only after broker-confirmed zero remaining quantity and current reconciliation. |
| PARTIALLY_CLOSING | A close is in flight or partially confirmed; confirmed residual exposure remains visible. |
| ACTIVE_CONFIRMED protection | Stop/take-profit protection reported active by broker; a locally requested value is not active protection. |
| Synthetic/inferred reconciliation fill | A reference-engine or reconciliation-generated adjustment; never a broker-confirmed execution fact unless separately confirmed by broker evidence. |

## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds canonical position mode, broker identity, confirmation, source watermark and protection vocabulary. |
