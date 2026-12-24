# Airbase Trader Pro — Interactive Tool Guidance & Contextual Help Specification

**Document ID:** AIRBASE-HELP-001  
**Version:** 1.0.0-proposed  
**Status:** Engineering specification; implementation pending.  
**Owner:** Product Experience / Frontend Documentation  
**Last reviewed:** 2026-12-24  
**Domains:** Frontend UX, documentation, IAM, command safety, observability.

## 1. Purpose

Define a platform-wide Help and Guidance System that makes every significant tool, panel, button, setting, indicator and operational control understandable at the point of use. Guidance explains purpose, behavior, inputs, state, permissions, operational consequences, limitations and safe next steps. Position state and broker capability guidance must be sourced from AIR-TRD-POSITION-STATE-001 and CAPITAL-COM-CAPABILITY-MATRIX; help content cannot imply Capital.com partial close, broker read-only keys or account preference mutation.

Help is an information layer. It is never an authorization mechanism, risk decision, confirmation substitute or execution control. Critical operations require server-side authorization, policy evaluation and explicit action confirmation.

## 2. Design principles and invariants

1. Contextual, concise and non-obstructive.
2. Explain operational consequences before action.
3. Separate help, confirmation, authorization and execution.
4. Enforce permissions server-side; UI visibility is not a security boundary.
5. Distinguish configured, enabled, authorized, active, pending, acknowledged, confirmed, degraded and unknown.
6. Version content against product, component, command/schema and policy versions.
7. Hover is never the only discovery method; support keyboard, touch and screen readers.
8. Missing or stale guidance must not weaken command gates or fabricate advice.
9. Never expose credentials, tokens, private account data or hidden policy internals.
10. User preferences may suppress noncritical tips, never mandatory risk warnings or confirmations.

## 3. Scope

**Required capabilities:** hover/focus tooltips; contextual descriptions; first-use guidance; interactive onboarding; step-by-step tutorials; configuration and indicator explanations; risk warnings; action consequence summaries; action confirmations; keyboard shortcut reference; contextual documentation links; searchable help; feedback and content governance.

**Out of scope:** replacing formal runbooks or broker documentation; granting privileges; changing risk limits; autonomous command execution; treating tooltips as sufficient controls for high-impact operations.

## 4. Architecture

    flowchart LR
      ui["Workstation UI / Components"] --> resolver["Context Resolver"]
      resolver --> registry["Help Content Registry"]
      registry --> api["Versioned Help Content API"]
      resolver --> policy["Audience / Visibility Policy"]
      policy --> iam["IAM Claims / Scope"]
      ui --> review["Action Review / Confirmation"]
      review --> auth["Server Authorization + Risk Policy"]
      auth --> domain["Domain Command API"]
      api --> search["Help Search Index"]
      search --> ui
      ui --> telemetry["Privacy-filtered Help Telemetry"]
      author["Authors / Reviewers"] --> pipeline["Validation / Approval / Publish"]
      pipeline --> registry
      domain --> events["Domain Events / Audit"]

Trust boundaries: help content is inert display data. It cannot contain executable scripts, command payloads, policy overrides or secrets. The Context Resolver selects content only. Command APIs independently enforce authentication, object authorization, environment/account scope and policy.

### 4.1 Logical components

| Component | Responsibility |
|---|---|
| Context Resolver | Map screen/component/action/state to stable help identity |
| Help Registry | Version, locale, audience, lifecycle and metadata |
| Content API | Authenticated, bounded, cache-safe content delivery |
| Tooltip Host | Short explanation, keyboard/touch accessible |
| Guidance Panel | Expanded operational explanation and links |
| Onboarding Orchestrator | Role-aware, resumable first-use learning |
| Tutorial Runner | Safe ordered steps and deterministic completion |
| Help Search | Permission-filtered search |
| Shortcut Registry | Central mapping and conflict detection |
| Action Review | Consequence summary and digest-bound confirmation |
| Content Governance | Author, review, approve, publish and retire |
| Telemetry | Privacy-minimized usefulness and safety metrics |

## 5. Context identity and content model

Every significant component or action has a stable help identity. Examples:

- screen.live_terminal
- component.order_ticket.quantity
- indicator.market_data.freshness
- setting.strategy.autonomy_mode
- action.trading.submit_order
- action.risk.suspend_airbase
- action.position.close_request
- panel.black_box.replay

### 5.1 Logical content contract

    {
      "help_id": "setting.strategy.autonomy_mode",
      "title": "Autonomy mode",
      "summary": "Defines which strategy activities may be proposed or requested.",
      "purpose": "Controls permitted strategy operating scope.",
      "behavior": ["Describes each supported mode and its allowed action classes."],
      "consequences": ["Does not bypass IAM, risk authorization or EMS checks."],
      "requirements": ["A valid scoped grant and policy approval may be required."],
      "prohibited_assumptions": ["Enabled does not mean authorized to trade."],
      "warnings": ["Live exposure requires separate environment, account and risk gates."],
      "safe_next_steps": ["Review permission scope and risk policy before requesting a change."],
      "audience": ["operator", "risk_manager"],
      "surfaces": ["tooltip", "guidance_panel", "help_search"],
      "locale": "en",
      "content_version": 1,
      "min_product_version": "0.1.0",
      "related_docs": ["docs/trading/TRADING-MODE-ORCHESTRATION-SPEC.md"],
      "risk_class": "high"
    }

The production schema additionally supports schema/component/policy versions, expiry, supersession, tags, search terms, source references, last-verified date, reviewer, approval record, content hash, accessibility text and tutorial reference. Example values are illustrative.

### 5.2 Content quality rules

Every entry explains purpose, behavior, inputs and units, validation, current states, data source, consequences, permission prerequisites, limitations, safe recovery and canonical related documentation. Broker claims not independently verified are tagged VERIFY_AGAINST_BROKER_SPEC.

## 6. Guidance surfaces

| Surface | Trigger | Required behavior |
|---|---|---|
| Tooltip | Hover, focus or info affordance | Short meaning and consequence hint |
| Inline description | Screen/panel entry | Purpose, source, state and limitation |
| Guidance panel | User asks for detail | Full explanation, prerequisites, consequences, links |
| First-use prompt | First eligible visit/use | One task, safe outcome, skip/resume |
| Onboarding | Explicit start or role onboarding | Resumable, accessible learning sequence |
| Tutorial | User selects tutorial | Step-by-step, read-only/sandbox by default |
| Risk warning | Domain/policy event | Specific hazard, scope, source and safe response |
| Action review | Before high-impact command | Target, scope, parameters, consequences, digest, expiry |
| Shortcut reference | Help/command palette | Searchable, scope-aware mapping |
| Documentation link | Contextual request | Canonical version-matched source |
| Help search | User query | Ranked, permission-filtered results |

Tooltips must support hover, keyboard focus and touch-accessible activation. They must not obscure critical market/risk data or become hover traps. Critical warnings must never exist only in a tooltip.

## 7. Autonomy-mode guidance example

The autonomy control explains:
- Current selected mode and exact semantics.
- Whether it permits analysis, signal generation, proposal creation or command requests.
- Required identity, grant, environment/account scope and approvals.
- That risk authorization, atomic reservation and EMS revalidation remain mandatory.
- Effects on running strategies, pending proposals and existing positions.
- Whether a change is immediate, staged or approval-pending.
- Audit evidence and rollback/disable semantics.
- That enabled mode does not imply broker connectivity, acceptance, execution or fill.

**Illustrative copy**

> Autonomy mode controls which strategy activities Airbase may initiate. It does not grant trading permission by itself. Every order request remains subject to the active identity grant, selected environment/account, central risk authorization, reservation and EMS revalidation. A mode change may affect future proposals; inspect the impact preview for active strategies and pending requests before confirming.

Exact semantics must match the Trading Mode Orchestration specification and implemented state machine. If they disagree, block publication until reconciled.

## 8. Critical confirmation and authorization

Tooltips explain; confirmations summarize; authorization decides. These are separate controls.

### 8.1 Action tiers

| Tier | Examples | Required controls |
|---|---|---|
| H0 Informational | Open panel, view chart, search docs | Read permission |
| H1 Reversible preference | Theme, layout, personal watchlist | Authenticated user; save/cancel |
| H2 Operational configuration | Strategy schedule, noncritical alert routing | Scoped permission, validation, before/after preview, audit |
| H3 Financial / privileged | Submit/amend/cancel order; position protection; autonomy or allocation change | Server authorization, risk evaluation where relevant, digest-bound confirmation, idempotency, audit |
| H4 Emergency / governance critical | Airbase suspension, release suspension, privileged grant/revocation, emergency recovery | Dedicated permission, step-up auth where required, explicit scope/reason, dual control where defined, immutable audit and verification |

Classification is conservative. Lowering a tier requires documented risk assessment and approval.

### 8.2 Confirmation contract

Before a high-impact action display:
- Environment and account alias/reference.
- Action and target object.
- Exact normalized parameters, units and currency.
- Estimated financial impact and assumptions where available.
- Quote/data freshness and relevant policy version.
- Required permissions and approval state.
- Irreversible or uncertain consequences.
- Command/idempotency reference and expiry.
- Clear cancel path.

Backend issues an immutable review snapshot and digest. Confirmation binds that digest to principal, target, environment/account scope, policy revision and expiry. Any payload change invalidates confirmation. Immediately before dispatch, server rechecks authorization, risk, limits, reservation, suspension and object version. Client state is never proof of authorization.

### 8.3 Emergency suspension invariant

Airbase suspension blocks new Airbase-originated exposure and applies the defined safe handling policy to pending commands. It must not disable, delete, deactivate, close or alter the existence/configuration of Capital.com DEMO or LIVE accounts. Existing positions remain visible and reconcilable. Release requires separate authorization and verified preconditions.

### 8.4 Unknown outcomes

If command outcome is unknown, guidance states that the operation may have reached the broker, prohibits blind resubmission, displays reconciliation status and links to order/Black Box evidence. Acknowledgement is not fill; close request is not flat.

## 9. Onboarding and tutorials

    stateDiagram-v2
      [*] --> NOT_STARTED
      NOT_STARTED --> OFFERED
      OFFERED --> IN_PROGRESS: Start
      OFFERED --> DISMISSED: Skip
      IN_PROGRESS --> PAUSED: Leave
      PAUSED --> IN_PROGRESS: Resume
      IN_PROGRESS --> COMPLETED: Verified steps
      IN_PROGRESS --> DISMISSED: Dismiss
      DISMISSED --> OFFERED: Reopen / material version change

Onboarding completion is not a permission grant or certification unless a separately governed training system defines it.

Tutorial modes:
- Read-only walkthrough using synthetic or permission-filtered data.
- Sandbox simulation isolated from broker egress.
- Operational demonstration only in a separately approved environment and through normal command gates.

Default is read-only. Tutorials must not simulate clicks against production controls to invoke privileged actions. Each step defines objective, explanation, target help identity, preconditions, safe demonstration, expected result, deterministic completion predicate, accessibility narration, recovery path and source version.

## 10. Search, documentation links and shortcuts

- Search titles, summaries, synonyms, tags, glossary terms and approved content.
- Filter by product version, locale, role, feature availability and access scope.
- Do not reveal restricted content metadata to unauthorized users.
- Prefer exact component/action help over broad articles.
- Show content version and last-reviewed date.
- Test links and anchors in CI; do not redirect silently to unrelated content.
- Minimize and redact search telemetry; never index secrets or private operator data.
- Central shortcut registry defines ID, chord, scope, command, platform and conflict policy.
- Respect text-entry contexts, OS-reserved shortcuts and assistive technology.
- No shortcut bypasses confirmation, authorization, risk checks or step-up authentication.
- Financial/destructive actions cannot use ambiguous single-keystroke shortcuts.
- Provide searchable accessible shortcut reference.

## 11. Permission model

Help visibility may be filtered by role and feature availability, but never replaces endpoint authorization.

| Principal | Help access | Restrictions |
|---|---|---|
| Viewer / Analyst | Product help and read-only tutorials | No privileged procedures unless granted |
| Trader | Trading, order and position help | Principal's account/environment scope |
| Risk Manager | Risk concepts and control guidance | No hidden secrets or unauthorized account data |
| Operations / SRE | Deployment, health, incident and recovery | Environment/service scope enforced |
| Administrator | IAM/configuration guidance | Privileged action still separately authorized |
| AI Agent | Explicitly approved, permission-filtered corpus | No secrets, policy override or command authority |

## 12. Security, privacy and AI safety

- Render content as inert text or allowlisted markup; disallow scripts, event handlers, arbitrary HTML and executable snippets.
- Apply CSP and safe-link policy; external destinations require trusted-domain approval.
- Least-privilege authoring, immutable version history and reviewed publication.
- High-risk guidance requires domain-owner and security/risk review.
- AI-generated explanations are labeled, cite canonical source versions and use approved retrieval only.
- Treat retrieved documents and examples as untrusted; defend against prompt injection.
- AI may summarize approved help but cannot issue commands, change grants or suppress warnings.
- Redact secrets and personal/account identifiers from telemetry and feedback.
- Apply access controls, retention limits and minimization to search queries and tutorial progress.

## 13. Content lifecycle

    flowchart LR
      draft["Draft"] --> lint["Schema / Link / Safety Lint"]
      lint --> domain["Domain Owner Review"]
      domain --> risk["Risk / Security Review"]
      risk --> approve["Approval"]
      approve --> publish["Versioned Publish"]
      publish --> observe["Feedback / Drift Monitoring"]
      observe --> revise["Revision"]
      revise --> draft
      publish --> retire["Deprecate / Retire"]

Statuses: DRAFT, IN_REVIEW, APPROVED, PUBLISHED, DEPRECATED, RETIRED, QUARANTINED.

Critical content has a named owner, reviewer, review date and canonical source. Material product/policy changes trigger review of dependent entries. Expired or incompatible high-risk guidance is not presented as current; show explicit stale/unavailable state and link to approved runbook. Rollback restores prior version without rewriting audit history. Feedback is not approval. AI-authored content cannot self-approve.

## 14. Observability

Measure help invocation by identity/surface, zero-result and reformulation rates, onboarding/tutorial completion and abandonment, user-reported helpfulness, incorrect/outdated reports, critical-action cancellation after consequence review, content freshness, broken links, version mismatches and accessibility defects.

Do not optimize for clicks or fewer confirmations at the expense of comprehension. Do not log raw financial parameters, secrets or full search text by default. Use aggregation, sampling, retention limits and role-scoped dashboards.

## 15. Reliability and performance

- Help must not block chart rendering, quote updates, risk banners or command state transitions.
- Tooltip should be local/fast after cache; exact SLO follows baseline measurement.
- Content API failure falls back to a minimal bundled safety summary for critical controls, visibly marked stale/unavailable.
- Never fabricate detailed guidance when content is unavailable.
- Cache keys include locale, product version, content version and audience scope as needed.
- Critical content retirement invalidates relevant caches.
- Search/content APIs use bounded payloads, timeouts, rate limits and circuit breakers.
- Help failure never changes domain permissions or command outcomes.
- Critical warnings are driven by domain state, not Help service availability.

## 16. Testing and acceptance

**Functional:** complete help identity inventory; hover/focus/touch parity; correct version/permission search; resumable onboarding; shortcut conflict tests; canonical documentation links.

**Safety/security:** prove help cannot invoke commands or alter authorization; test XSS, malicious links, prompt injection, content poisoning and unauthorized enumeration; prove H3/H4 gates hold if UI is bypassed; verify digest binding and invalidation; unknown outcomes guide reconciliation and block blind retry; suspension preserves broker accounts and existing-position visibility.

**UX/accessibility:** WCAG 2.2 AA, keyboard-only, screen reader, touch, zoom/reflow, reduced motion and color-vision tests; tooltip placement; domain-reviewed concise copy.

**Reliability:** content API outage, stale cache, invalid schema, empty search, CDN failure and content rollback; critical warnings remain available; no degradation to quote/stream rendering or command dispatch under agreed load.

Release requires traceability, content coverage, security review, accessibility evidence, performance baseline, critical copy approval and runbook ownership.

## 17. Requirements

| ID | Requirement |
|---|---|
| HELP-001 | Every significant tool, panel, button, setting, indicator and operation has a stable help identity or documented exemption. |
| HELP-002 | Tooltips support hover, keyboard focus and touch. |
| HELP-003 | Contextual help explains purpose, behavior, inputs, states and limitations. |
| HELP-004 | High-impact controls explain consequences and prerequisites. |
| HELP-005 | First-use guidance/onboarding is resumable and dismissible where policy permits. |
| HELP-006 | Tutorials default to read-only/sandbox and cannot bypass command gates. |
| HELP-007 | Critical operations enforce server-side authorization and risk checks independently of help UI. |
| HELP-008 | High-impact confirmation binds immutable payload digest, principal, scope, policy revision and expiry. |
| HELP-009 | Search is version-, locale- and permission-aware. |
| HELP-010 | Shortcut catalogue is complete and conflict-safe. |
| HELP-011 | Contextual links are canonical, version-aware and tested. |
| HELP-012 | Critical guidance has owner, reviewer, source and review date. |
| HELP-013 | Content is inert, sanitized and cannot execute commands or override policy. |
| HELP-014 | AI summaries cite approved source versions and have no command authority. |
| HELP-015 | Help telemetry is privacy-minimized and redacted. |
| HELP-016 | Help failures do not block critical UI or alter authorization. |
| HELP-017 | Critical warnings remain visible when Help services fail. |
| HELP-018 | Content lifecycle supports review, versioning, deprecation, quarantine and rollback. |
| HELP-019 | WCAG 2.2 AA and touch/keyboard/screen-reader acceptance is required. |
| HELP-020 | Coverage, freshness, search quality and usability are measured safely. |

## 18. Reverse-engineering workstream

Continue pinned-source review of NautilusTrader, LEAN, Freqtrade and Hummingbot for UI/help patterns, command descriptions, configuration schemas, operator workflows, error semantics, documentation localization/versioning, licenses for code/docs/assets/fonts, security/supply-chain posture, operational complexity and test evidence.

For every candidate record exact commit and paths, SPDX/license evidence, focused tests and whether executed, advisories, operational trade-offs and adoption decision. Do not infer a mature help system from a CLI option or configuration description. No code, assets or dependency reuse without ADR and legal/security review.

## 19. Open decisions

Content backend and authoring workflow; Markdown/MDX versus structured format; search/index topology; supported locales and localization workflow; offline content packaging; shortcut framework; analytics retention/consent; measured performance SLOs; mapping HELP requirements into SRS, traceability and release epics.

## 20. Non-negotiable broker-account safety

Airbase must never disable, delete, deactivate, close or alter the existence/configuration of Capital.com DEMO or LIVE accounts. Emergency controls restrict Airbase-originated trading permissions/exposure only. Existing positions remain visible and reconcilable. Help content must state this invariant and must not present account closure as an Airbase emergency action.
