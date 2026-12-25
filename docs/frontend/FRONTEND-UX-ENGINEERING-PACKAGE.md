# Frontend and UX Engineering Package

**Document ID:** AIRBASE-UX-PKG-001 | **Version:** 1.1.0-proposed | **Status:** Proposed implementation baseline  
**Owner:** Frontend Architecture / Product Experience  
**Last reviewed:** 2026-12-24

## 1. Scope and authority

This package turns the existing [UI Architecture](UI-ARCHITECTURE.md), [Design System](DESIGN-SYSTEM.md) and [Command Center/Workspace Specification](COMMAND-CENTER-AND-WORKSPACE-SPEC.md) into implementable frontend contracts. It covers UI/UX architecture, information architecture, user journeys, screen specifications, component library, tokens, color, typography, iconography, interaction, responsive behavior, accessibility, state management and UI/backend integration.

The frontend is an authenticated presentation and command client. It is never a financial authority, broker adapter, risk engine or source of truth for fills, positions, balances, permissions or LIVE activation. Canonical position states and source facts are owned by AIR-TRD-POSITION-STATE-001; the frontend renders its projection and submits Risk-gated proposals only.

## 2. Non-negotiable invariants

1. DEMO/LIVE, selected account identity, Airbase trading permission, risk state and broker connection state remain visible and cannot be hidden by workspace customization.
2. Broker-confirmed facts, Airbase calculations, AI recommendations, operator input, pending commands, stale data and unknown state are distinct.
3. No optimistic fill, position open/close, confirmed stop, account balance or permission state.
4. All mutations pass through authenticated backend command APIs, server-side policy, deterministic Risk Authority where relevant, OMS/EMS and broker reconciliation.
5. No browser/mobile client connects directly to Capital.com or receives API keys, CST or X-SECURITY-TOKEN.
6. A UI denial is helpful feedback; backend authorization remains authoritative and is rechecked at dispatch.
7. Emergency suspension blocks new Airbase-originated exposure while preserving account visibility, reconciliation and existing-position monitoring. It never disables, deletes, deactivates, closes or changes the existence/configuration of Capital.com DEMO or LIVE accounts.
8. Workspace import/export, themes, shortcuts and panel configuration cannot grant permissions, alter risk policy, switch broker accounts or activate LIVE.
9. Critical status is never encoded by color or sound alone.
10. Every asynchronous action has an explicit pending, success, rejection, unknown or stale outcome and a traceable command/evidence ID.

## 3. Frontend bounded contexts

| Context | Owns | Must not own |
|---|---|---|
| App Shell | navigation, environment rail, global status, routing | trading decisions |
| Workspace | panel tree, layout persistence, templates | permissions, broker account lifecycle |
| Market View | quote/chart rendering, indicator visualization | market-data authority |
| Trading Console | form state, preview, command submission and status display | order state machine or execution |
| Portfolio/Risk View | risk and portfolio read models | risk calculations or overrides |
| Strategy/Mission View | lifecycle and fleet read models, authorized control requests | strategy runtime or grant authority |
| AI Console | model/agent recommendations and audit views | tool authorization or LIVE approval |
| Notifications | inbox, preferences, delivery state | execution/risk mutation |
| Identity/Settings | profile, preferences, session UX | identity provider authority |
| Shared UI Platform | tokens, primitives, telemetry, error boundaries | domain ownership |

Use feature/domain folders and dependency direction: primitives → design-system components → feature components → route composition. Domain feature modules may depend on generated API types and shared contracts, but must not import one another's private stores or call backend persistence directly.

## 4. Reference runtime topology

```mermaid
flowchart LR
  Browser[Browser / Desktop / Mobile] --> Shell[Frontend Shell]
  Shell --> Router[Route + Permission Guards]
  Router --> Features[Domain Feature Modules]
  Features --> Query[Typed Query Client]
  Features --> Commands[Command Client]
  Features --> WS[Authenticated Stream Client]
  Query --> BFF[Airbase BFF / API Gateway]
  Commands --> BFF
  WS --> Stream[Authorized Event Gateway]
  BFF --> ReadModels[Read Models]
  BFF --> CommandBus[Command Gateway]
  CommandBus --> IAM[Identity + Policy]
  CommandBus --> Risk[Risk Authority]
  Risk --> OMS[OMS / EMS]
  Stream --> Projections[Event Projections]
  Projections --> ReadModels
  Shell --> Workspace[Workspace Preference API]
```

The BFF is a security and contract boundary, not a bypass around domain services. Route guards improve UX only; every backend endpoint enforces authorization.

## 5. Build and runtime requirements

- TypeScript strict mode; generated types from versioned OpenAPI/event schemas; no hand-maintained duplicate wire interfaces.
- Runtime validation at trust boundaries (API, WebSocket, import/export, URL parameters).
- Financial values use decimal strings and a decimal library; never JavaScript binary floating point for authoritative arithmetic.
- UTC ISO-8601 timestamps; retain broker event time and local receive time separately.
- Route-level code splitting; lazy-load heavy chart/replay modules.
- CSP, Trusted Types where supported, secure cookies, CSRF protection for cookie auth, dependency pinning, SRI where appropriate and no secrets in client bundles.
- No arbitrary HTML rendering of broker/model/user text; sanitize or render as text.
- Error boundaries isolate panels; failure in charting cannot blank risk status or order monitoring.
- Telemetry excludes credentials, session tokens, full account IDs and sensitive free text.

## 6. Definition of done

A screen is complete only when it has: route and role policy; read/query contract; command contract if applicable; loading/empty/stale/error/permission/unknown states; data provenance; responsive behavior; keyboard/screen-reader behavior; telemetry; unit/component/contract/E2E tests; threat review; and source-linked implementation evidence.

## 7. Status

This package specifies intended behavior. It does not imply implementation, usability validation, accessibility certification or production approval. See [Frontend implementation backlog](FRONTEND-IMPLEMENTATION-AND-ACCEPTANCE.md).
