# Visual Notification, Inbox and Accessibility Specification

**Document ID:** AIRBASE-OPS-NOTIFY-005  
**Version:** 1.1.0-proposed  
**Status:** Proposed visual/accessibility contract; user testing and E2E evidence pending  
**Owner:** Product Experience / Accessibility Engineering  
**Last reviewed:** 2026-12-24

## 1. Objectives

Visual notifications communicate what happened, what is known, source authority, freshness and safe next step. They MUST NOT imply an unconfirmed financial transition. Toasts never replace durable inbox records.

## 2. Presentation classes

| Class | Use | Lifetime | Interaction |
|---|---|---|---|
| Toast | P2/P3 transient update | Brief; item remains in inbox | Open authorized detail; dismiss toast only |
| Persistent alert | P0/P1 or unresolved material event | Until policy/source resolution | Acknowledge, permitted snooze, open runbook |
| Grouped feed item | Repeated equivalent P2/P3 | Retained with count/member history | Expand and inspect members |
| Inbox item | Durable notification record | Retention-policy governed | Filter, search, acknowledge, snooze if allowed |
| System banner | Cross-screen service/environment degradation | Until authoritative recovery | Navigate to health/incident view |
| Inline marker | Contextual chart/order/position notice | Contextual, non-blocking | Open scoped detail |

Dismissing a toast changes presentation only. It does not acknowledge or resolve unless a separate explicit action is invoked.

## 3. Notification card contract

Render, where applicable: semantic title; concise body; instrument/strategy; environment and masked account; priority and severity text; occurred and received timestamps; source authority and freshness; status; authorized deep link/actions; grouped count and first/last time; replay badge.

Use truthful verbs: Signal detected; Order submitted; Broker acknowledged; Partially filled; Fill confirmed; Position closed — reconciled (AIR-EVT-POS-005 only, after broker-confirmed zero quantity). Unknown or stale data is explicit. Estimated P&L is not realized P&L. A close request is not flatness. Internal stop logic is not broker-confirmed protection.

## 4. Visual hierarchy and motion

Use established Airbase semantic design tokens. Pair color with text, icon and accessible label; never rely on red/green alone. Ordinary alerts are non-modal. Modal interruption is reserved for approved critical workflows requiring operator action. Animation is restrained and compatible with reduced-motion preferences. No flashing/strobing. Toasts cannot obscure order ticket, risk, position protection or environment/account rail. Critical state remains visible when animation is disabled.

## 5. Inbox behavior

Support cursor-based pagination, stable server ordering, filters by priority/class/status/environment/account/instrument/strategy/time, sanitized search, grouping with member history, policy-permitted bulk acknowledgement, authorized export, server-derived unread/unacknowledged counts and cursor resume after reconnect.

Client cannot infer missed events from wall-clock time. Resume from server-issued cursor; duplicate frames are idempotent. Inbox read state is user-specific; source incident state belongs to authoritative domain. Retention and legal hold require approved policy.

## 6. Deep links and actions

Deep links carry opaque references, not credentials or bearer permissions. Backend re-evaluates tenant, identity, environment, account, resource and action permissions on navigation. Revoked access is denied without revealing inaccessible resource details.

Allowed targets: positions, orders, charts, missions, trade reconstruction, broker health, risk incidents and system health. Notification actions may acknowledge, snooze or open a runbook. They MUST NOT place/amend/cancel orders, change risk policy, activate LIVE mode or mutate broker account configuration. A subsequent financial action follows normal command, risk and confirmation workflow.

## 7. Accessibility and responsive behavior

Target WCAG 2.2 AA for applicable surfaces: keyboard-only operation, visible focus, semantic headings/landmarks/button names/live regions, suitable contrast, non-color status, reduced motion, reflow/zoom, usable touch targets and screen-reader announcements. P0/P1 are announced appropriately; routine P3 updates are grouped/throttled to prevent announcement flooding. Audio has text alternative. User testing with keyboard and screen reader is mandatory in addition to automated scans.

Compact layouts prioritize P0/P1, account/environment identity, active position/risk warnings and inbox access. No critical control may depend on hover. Workspace customization cannot suppress P0/P1 indicators.

## 8. Security and privacy

Mask account identifiers. Never render secrets, full broker payloads, unnecessary personal data or stack traces. Sanitize HTML/Markdown and URL parameters. External links are allow-listed. Clipboard/export is permission-checked and audited where sensitive.

## 9. Acceptance

- Each semantic stage is visually distinct and truthful.
- Toast dismissal does not acknowledge/resolve.
- Acknowledgement does not resolve source incident.
- Screen readers announce P0/P1 and do not flood on P3.
- Keyboard-only workflows cover inbox and permitted actions.
- Reduced-motion preserves visibility.
- Responsive layout preserves critical status/controls.
- Cross-account/environment deep links are denied after permission revocation.
- XSS and unsafe external links are blocked.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds position event authority and explicit broker-confirmed closure wording. |
