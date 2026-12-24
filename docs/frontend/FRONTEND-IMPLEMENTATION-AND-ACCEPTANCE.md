# Frontend Implementation Plan and Acceptance Criteria

**Document ID:** AIRBASE-UX-PLAN-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed frontend implementation/acceptance plan; no runtime implementation claimed  
**Owner:** Frontend Engineering / Quality Engineering  
**Last reviewed:** 2026-12-24

## 1. Delivery sequence

1. **Foundation:** toolchain, strict types, routing, shell, design tokens, component docs, error boundaries and telemetry.
2. **Read-only operational shell:** environment/account rail, identity, connectivity, system health and persistent alerts.
3. **Read models:** portfolio, risk, orders, positions, broker connections and reconciliation.
4. **Market workstation:** watchlists, charts, data freshness, session and instrument provenance.
5. **Command workflows:** trade proposal, risk preview, assisted approval, cancel/amend/close requests and command-status tracking.
6. **Mission/fleet/ITME:** authorized lifecycle requests and proposal review.
7. **Research/analytics/Black Box:** experiment provenance, replay, attribution and export.
8. **AI console:** recommendations, tool grants and audit; no direct execution authority.
9. **Hardening:** responsive, accessibility, security, performance, browser compatibility and operational drills.

Do not build financial mutation controls before the backend contracts, IAM, risk, OMS/EMS and reconciliation gates exist.

## 2. Test strategy

- Unit: formatting, decimal display, reducers, selectors, state machines, validation.
- Component: semantics, keyboard, screen-reader labels, state variants.
- Contract: generated schemas, API errors, event compatibility, idempotency.
- Integration: auth, scoped queries, stream replay, workspace persistence.
- E2E: all journeys J1–J9, environment mismatch, stale data, unknown order, partial fill, netting/hedging position transitions, correction, protection rejection, unsupported Capital.com partial-close rejection without full-close fallback, suspension and recovery.
- Visual: theme, density, responsive breakpoints, chart overlays and regression.
- Accessibility: automated axe checks plus manual assistive technology testing.
- Security: XSS, CSRF, CSP, cross-account access, cache isolation, import fuzzing, token leakage.
- Performance: startup, route transitions, large order/position tables, quote bursts, chart rendering and stream recovery.

## 3. Initial measurable budgets (proposed; benchmark and approve)

| Metric | Initial target |
|---|---|
| Shell usable (warm cache) | p75 ≤ 2.0 s |
| Route transition (warm) | p75 ≤ 500 ms excluding server latency |
| Input feedback | p95 ≤ 100 ms |
| Critical status update after event receipt | p95 ≤ 1 s |
| UI error boundary isolation | failing panel does not blank shell |
| Quote rendering | coalesced rendering without blocking input |
| Accessibility | WCAG 2.2 AA target; zero critical automated findings |
| Security | zero critical/high frontend findings at release |

Targets are engineering hypotheses until measured on named device/browser/network profiles. They are not broker latency guarantees.

## 4. Release gates

- Exact frontend build maps to source commit and lockfile/SBOM.
- API/event schema versions compatible with deployed backend.
- Cross-environment/account cache isolation tests pass.
- Critical journeys pass keyboard and screen-reader checks.
- No optimistic broker facts; all command states trace to backend.
- No client-side secret or direct broker endpoint.
- Workspace import cannot modify permission, risk, account or LIVE settings.
- P0/P1 alerts remain visible and accessible.
- No critical/high security issue; performance budgets measured.
- Screens accurately describe deployed behavior and feature availability.

## 5. Open decisions

Framework, router, query/cache library, component primitives, charting engine, state library, icon set, font license, desktop host and exact browser support matrix require a technology ADR based on repository stack, licensing, security posture, test evidence and maintainability. This package deliberately does not mandate a framework or vendor.

## 6. Status

Specified only. Each implementation epic must link requirement IDs, source commit, tests, screenshots/visual evidence, accessibility report, security scans and operational telemetry.


## Canonical position acceptance

Position UI acceptance is derived from AIR-TRD-POSITION-STATE-001 and AIR-EVT-POS-001..008. UI must never display CLOSED or ACTIVE_CONFIRMED from a local request/acknowledgement; position proposal commands bind position ID/version/watermark and await broker reconciliation.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds position lifecycle, account-mode and Capital.com capability acceptance criteria. |
