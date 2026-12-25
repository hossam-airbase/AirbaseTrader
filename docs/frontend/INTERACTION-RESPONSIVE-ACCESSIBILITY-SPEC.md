# Interaction, Responsive Layout and Accessibility Specification

**Document ID:** AIRBASE-UX-INT-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed interaction/accessibility contract; implementation and assistive-technology tests pending  
**Owner:** Frontend Interaction / Accessibility Engineering  
**Last reviewed:** 2026-12-24

## 1. Interaction state machine

All asynchronous interactions use explicit states:
`IDLE → VALIDATING → SUBMITTING → ACCEPTED/PENDING → CONFIRMED | REJECTED | UNKNOWN`.
A client timeout is UNKNOWN unless the server proves the command was not received. Retry uses the same idempotency key and exact payload digest. Editing a submitted proposal creates a new command identity.

## 2. Financial interaction rules

- Display selected environment/account and instrument before confirmation.
- Require explicit quantity unit and currency.
- Disable submission on stale/unknown quote, account identity mismatch, unresolved prior submission, permission denial or missing risk authorization.
- Show risk preview and reservation separately from order submission.
- Confirmations bind to immutable payload digest and expire.
- Cancel/amend/close are requests; UI waits for broker evidence and reconciliation.
- Close requested, API acknowledgement or dealReference is never shown as flat; CLOSED is shown only after broker-confirmed zero remaining quantity and current reconciliation.
- A broker acknowledgement is not a fill.
- Rejected/unknown protection is not displayed as active broker protection; ACTIVE_CONFIRMED is rendered only from the canonical broker-reconciled position projection.
- Emergency suspension is a clearly labelled Airbase permission action, not a broker-account action.

## 3. Responsive breakpoints and layout policy

Use content-driven breakpoints rather than device labels; initial design targets:
- compact: below 640 CSS px;
- medium: 640–1023 px;
- wide: 1024–1439 px;
- workstation: 1440 px and above.

Breakpoints are tunable from usability testing. At compact width, replace multi-column workspace with prioritized single-column panels, bottom/side navigation and full-screen trade review. At medium, use two-column panels and collapsible inspector. At wide/workstation, enable docked multi-panel layouts, dense tables and multi-chart grids.

Critical environment/account/risk state remains visible or is repeated in a persistent compact header. Do not simply shrink dense desktop controls to mobile. Preserve logical focus order after panel reflow. Multi-monitor geometry is advisory and must recover when display topology changes.

## 4. Accessibility baseline

Target WCAG 2.2 AA, with applicable native platform accessibility guidance:
- full keyboard operation; no keyboard traps;
- visible focus and logical focus order;
- semantic headings, landmarks, labels, table headers and live regions;
- screen-reader announcement of order/risk/connection state changes without noisy repeated announcements;
- minimum contrast requirements;
- non-color indicators for severity, market movement and state;
- scalable text and reflow at 200% zoom;
- reduced motion and no flashing content;
- adequate pointer target sizes and spacing;
- accessible alternatives for chart interaction (table, summaries and keyboard selection);
- error messages identify field, reason and corrective action;
- timeouts and session expiry are announced and recoverable.

## 5. Critical state announcements

Use polite live regions for ordinary status and assertive announcements only for urgent, actionable events. Deduplicate repeated announcements. P0/P1 incidents remain in persistent alert center. Audio may supplement but never replace visual and screen-reader accessible notifications.

## 6. Validation

Automated: axe or equivalent, keyboard traversal, contrast, focus, responsive snapshots and reduced-motion tests. Manual: screen reader on supported browsers/OS, zoom/reflow, chart alternatives, high-density terminal usability and critical financial journey task testing. Record browser/OS/AT versions and test evidence.
