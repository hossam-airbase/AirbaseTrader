# Interface Boundary and API Surface Registry

**Document ID:** AIRBASE-GOV-IFACE-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed canonical interface classification; implementation route inventory and IAM enforcement pending  
**Owner:** API Platform / System Architecture / Security  
**Last reviewed:** 2026-12-24  
**Applicable baseline:** Airbase Trader Pro engineering baseline 1.x  
**Authority:** Classification and trust-boundary registry for public client APIs, internal application interfaces, worker protocols, event transport, WebSocket streams and broker-private adapter ports.

## 1. Governing rule

Every interface operation MUST belong to exactly one primary surface classification. An operation's transport does not grant authority. Public API, internal service commands, worker intents, event facts, stream subscriptions and broker adapter methods have separate owners, identities, permissions and compatibility policies.

No undocumented interface, hidden dependency, direct database access across bounded contexts, or bypass of Risk Authority/OMS/EMS is permitted.

## 2. Surface classification

| Surface | Callers | Provider / authority | Transport | Trust and authorization | Canonical contract |
|---|---|---|---|---|---|
| Public client API | Web/mobile workstation and approved operator tools | API Gateway/BFF and domain application services | HTTPS REST/JSON `/api/v1` | OIDC user identity; server-side RBAC/ABAC; object, account and environment scope; rate limits and audit | `docs/interfaces/API-CONTRACTS.md` |
| Internal synchronous application interface | Domain modules/services | Owning bounded-context application service | Typed in-process interface initially; gRPC only when justified | Workload identity, audience-bound grants, mTLS if remote; deadlines and bounded calls | `docs/backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md` |
| Strategy worker protocol | Isolated strategy workers | Trade Intent Gateway only | Typed TradeIntent over constrained gateway | Worker identity, artifact-bound scoped grant; intent validation; no OMS/EMS/broker credentials or route | Strategy/Fleet and TradeIntent contracts |
| AI tool protocol | AI agent runtime | AI Gateway / approved read-model and recommendation tools | Tool Gateway | Deny-by-default per-tool/action/resource/schema/expiry/revocation; no execution authority | AI tool permission matrix and agent contracts |
| Durable domain-event transport | Registered domain producers/consumers | Event Platform; source domain owns fact | Outbox/inbox event transport | Workload identity, schema/provenance validation, aggregate ordering and idempotent consumption | `docs/interfaces/EVENT-CONTRACTS.md` |
| Operator live-update stream | Authenticated workstation | API/BFF stream gateway | WebSocket over TLS; server-to-client only | OIDC/session ticket, per-topic object/account/environment authorization, replay cursor | `docs/backend/WEBSOCKET-AND-STREAMING-SPECIFICATION.md` |
| Broker-private adapter port | EMS and approved reconciliation/read-data modules | Broker Adapter | Typed BrokerPort; vendor REST/WebSocket stays inside adapter | Adapter workload identity; separate DEMO/LIVE secret scopes; operation-level signed authorization for every mutation | `docs/backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md` |
| Broker-external API | Broker Adapter only | Capital.com | Official broker HTTPS/WebSocket | Broker-issued credentials held only by adapter; verified capabilities and per-environment endpoint binding | Broker endpoint/schema and capability specifications |

## 3. Public client API route ownership

Position queries return only broker-reconciled projections with NETTING/HEDGING/UNKNOWN mode, source watermark and freshness. Position management proposals do not mutate positions; Risk Authority, OMS and EMS are required for execution. Broker position close remains adapter-private and requires verified broker position identity and capability.

The only normative public REST route inventory is in `docs/interfaces/API-CONTRACTS.md`. Backend API protocol documentation MUST NOT create a competing path list. Public route permission names below are proposed IAM scopes and require approval in the IAM policy registry.

| Public route family | Caller permission | Domain owner | Internal operation / downstream |
|---|---|---|---|
| `GET /api/v1/system/health` | `system:health` | Observability | Readiness/query only |
| `GET /api/v1/accounts` | `account:read` | Account Boundary | Read account references; never broker account lifecycle |
| `POST /api/v1/accounts/discovery` | `account:discover` | Account Boundary | Read-only BrokerPort discovery |
| `GET /api/v1/instruments`, `GET /api/v1/market/{instrumentId}/snapshot` | `market:read` | Catalog / Market Data | Read model only |
| `GET /api/v1/strategies` | `strategy:read` | Registry | Read model only |
| `POST /api/v1/strategies/{id}/lifecycle` | `strategy:lifecycle` | Fleet | Fleet lifecycle command; no broker order path |
| `POST /api/v1/intents` | `intent:create` | Intent Gateway | TradeIntent validation and risk workflow |
| `GET /api/v1/intents/{id}` | `intent:read` | Intent Gateway | Read model |
| `GET /api/v1/risk/limits` | `risk:read` | Risk Authority | Read model |
| `POST /api/v1/risk/evaluate` | `risk:evaluate` | Risk Authority | Preview/evaluation only; no dispatch and no client-controlled reservation |
| `GET /api/v1/orders`, `GET /api/v1/orders/{id}` | `order:read` | OMS | Read canonical OMS aggregate; attempt diagnostics separately privileged |
| `POST /api/v1/orders/{id}/cancel` | `order:cancel` | OMS | Request cancellation; EMS/BrokerPort downstream after policy checks |
| `GET /api/v1/positions` | `position:read` | Position | Broker-reconciled projection |
| `POST /api/v1/positions/{id}/management-proposals` | `position:propose-management` | ITME | Proposal only; Risk/OMS required for execution |
| `POST /api/v1/reconciliation/runs` | `reconciliation:run` | Reconciliation | Read-only broker synchronization; no account mutation |
| `GET /api/v1/audit/aggregates/{type}/{id}` | `audit:read` | Black Box | Evidence query |
| `GET /api/v1/analytics/portfolio` | `analytics:read` | Analytics | Read model |

No public route directly reserves risk capacity, creates an EMS attempt, invokes BrokerPort mutation methods, changes broker account settings or activates LIVE. The actual authorized execution workflow is internal and requires Risk Authority decision/reservation, OMS persistence and EMS pre-dispatch authorization.

## 4. Internal command and port classification

| Operation | Classification | Allowed caller | Owner | Prohibited callers |
|---|---|---|---|---|
| `IntentGateway.accept_intent` | Internal application command | API/BFF, approved strategy gateway, operator workflow | Intent Gateway | AI direct broker tool, arbitrary worker |
| `RiskAuthority.evaluate_and_reserve` | Internal risk authority command | Intent Gateway / OMS workflow | Risk Authority | Strategy, AI, frontend direct |
| `OMS.create_authorized_order` | Internal application command | Authorized intent/risk workflow | OMS | Strategy, AI, direct UI bypass |
| `EMS.create_execution_attempt_and_dispatch` | Internal execution command | OMS outbox dispatcher | EMS | API/BFF, strategy, AI, Risk direct |
| `EMS.request_cancel` | Internal execution command | OMS authorized cancellation workflow | EMS | Strategy/AI direct |
| `BrokerPort.submit_order/cancel_order/amend_order/close_position` | Adapter-private broker mutation port | EMS only, under exact scoped authorization | Broker Adapter | UI, API/BFF, Strategy, AI, Risk |
| `BrokerPort.list_orders/list_executions/list_positions/get_account_snapshot` | Adapter-private read port | Reconciliation and approved adapter consumers | Broker Adapter | Browser/mobile and strategy direct |
| `Reconciliation.run` | Internal service command | API/BFF with scope, scheduler, incident workflow | Reconciliation | Strategy/AI direct |
| `order.state.changed`, `execution_attempt.state.changed`, broker facts | Domain events (facts) | Registered producers | Source aggregate owner | Client command path |
| WebSocket subscribe/resume | Stream protocol | Authenticated client | Stream Gateway | Any command or broker mutation |

Internal service APIs use typed interfaces in the modular core by default. Do not expose them on public HTTP routes merely because an application service exists. Any remote extraction requires ADR, versioned contract, workload identity, network policy, deadlines, failure semantics and contract tests.

## 5. Trust-boundary invariants

1. Browser/mobile connects only to API/BFF and authorized WebSocket stream; never to database, event transport, strategy worker, broker adapter or Capital.com.
2. Strategy workers submit TradeIntent only to the constrained Intent Gateway; no OMS/EMS API, broker SDK, credentials or broker network egress.
3. AI tools are deny-by-default and recommendation/read-model oriented; no direct broker mutation or risk authorization.
4. Risk Authority authorizes and reserves; it does not dispatch to broker.
5. OMS owns logical orders; EMS owns dispatch attempts and is the only broker mutation caller.
6. Broker Adapter translates external semantics and preserves raw evidence; it does not decide risk or strategy.
7. Event consumers validate registered event type/schema/provenance and cannot convert a command into a fact.
8. WebSocket is server-to-client only; disconnect, subscribe, resume or replay has zero trading side effect.
9. DEMO/LIVE identity, credentials, sessions and permissions are isolated. No implicit environment fallback.
10. No Airbase interface or operation disables, deletes, deactivates, closes or changes the existence/configuration of a Capital.com DEMO or LIVE account.

## 6. Interface inventory acceptance

Before implementation/release, each operation records stable contract ID/version, classification, caller/provider, owner, permission/grant, resource/environment scope, request/response or event schema, idempotency, timeout/retry, side-effect classification, telemetry, error semantics, test IDs and deprecation policy. Negative tests must prove forbidden callers and routes are denied. Public API OpenAPI, event JSON Schema/AsyncAPI and protobuf descriptors are generated/validated from owner-approved definitions; they are not hand-maintained competing copies.

## 7. Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0-proposed | 2026-12-24 | Initial interface classification and public/internal/worker/adapter trust-boundary registry. |


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds canonical position projection and position management authorization boundaries; retains BrokerPort as EMS-private. |
