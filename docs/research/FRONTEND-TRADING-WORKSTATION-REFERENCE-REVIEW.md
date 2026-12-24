# Trading Engine Reference Review — Frontend and Operator Workstation

**Document ID:** AIRBASE-RESEARCH-UX-001 | **Version:** 1.0.0-proposed  
**Status:** Reference map; source pins and focused tests remain OPEN  
**Decision:** Architectural references only. No UI framework, package or upstream code adoption is approved.

## 1. Review boundary

NautilusTrader, LEAN, Freqtrade and Hummingbot are primarily trading-engine/backend references, not complete design-system authorities. Their operator-facing interfaces, monitoring surfaces, event models and client boundaries can inform Airbase workflows, but Airbase's frontend must be designed around its own domain contracts, account-preservation invariant, Risk Authority and reconciliation truth.

## 2. Component-level review matrix

| Reference | Areas to inspect | Potentially reusable design lesson | Risks / evidence required |
|---|---|---|---|
| NautilusTrader | dashboard/monitoring integrations, event and execution reports, backtest/live parity, cache projections | Show normalized event lifecycle and separate strategy/runtime from operator presentation | Inspect exact dashboard scope, data authority, stream reconnect, event lag and deployment coupling; test event-to-view consistency |
| LEAN | Algorithm Framework/transactions, order tickets/events, brokerage models, research notebooks and live deployment monitoring | Present order tickets as lifecycle objects and expose brokerage-specific capability differences | Verify which UI is first-party vs external; inspect transaction event semantics, brokerage status, stale order behavior and operator recovery workflows |
| Freqtrade | Web UI/API, trade and order views, configuration, logs, backtest results and dry-run status | Compact operational controls, explicit dry-run/live distinction, trade history and strategy performance views | Review auth/API exposure, config mutation, CSRF/CORS, secrets, dry-run parity, optimistic state and exchange connector error visibility |
| Hummingbot | Dashboard/CLI, strategy/connector status, executor lifecycle, performance reports and event logs | Expose executor lifecycle, connector health, balances and execution events with clear operational status | Review credential handling, UI/API trust boundary, connector-specific state, async event ordering, remote access and recovery behavior |

## 3. Evaluation dimensions

For every selected source component, record:
- repository URL, immutable commit SHA, exact file and test paths;
- project and subcomponent license/SPDX plus dependency license obligations;
- security advisories, auth model, API exposure, secret storage and browser threat controls;
- state authority and whether UI values are broker-confirmed, locally computed or estimated;
- command path, server-side authorization and mutation confirmation semantics;
- event delivery, ordering, replay, stale-state and reconnect behavior;
- accessibility, localization, responsive behavior and test coverage;
- deployment topology, operator burden, resource footprint and upgrade path;
- clean-checkout focused test output and reproducible benchmark.

## 4. Airbase decisions

- Do not embed engine dashboards or expose engine APIs directly to the browser.
- Use Airbase BFF and versioned read/command/event contracts.
- Keep frontend state as projections; backend aggregates remain authoritative.
- Distinguish dry-run, Capital.com DEMO, LIVE and replay in persistent UI state.
- Never infer fill/flat/protection from a submitted command or local chart overlay.
- Keep account lifecycle, account preference, leverage and API-key administration absent from frontend command surfaces.
- Preserve existing broker accounts while Airbase trading permission is suspended.
- Evaluate design systems and charting packages independently from trading-engine licenses; require separate ADR and SBOM.

## 5. Disposition

No upstream UI component is approved for code reuse. Exact immutable source pins, license review, security review, focused tests, accessibility audit and operational comparison are open work items. The existing [Broker Adapter Reference Component Review](BROKER-ADAPTER-REFERENCE-COMPONENT-REVIEW.md) remains the authoritative broker adapter comparison; this document adds the operator-experience lens only.
