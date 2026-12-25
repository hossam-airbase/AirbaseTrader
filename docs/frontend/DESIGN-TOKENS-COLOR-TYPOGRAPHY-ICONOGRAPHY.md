# Design Tokens, Color, Typography and Iconography

**Document ID:** AIRBASE-UX-VIS-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed token specification; implementation and contrast tests pending  
**Owner:** Product Design / Design Systems  
**Last reviewed:** 2026-12-24

## 1. Token architecture

Tokens use three layers:
1. **Primitive:** raw palette, spacing, type scale, radii, elevation and motion values.
2. **Semantic:** surface, text, border, focus, status, market and risk meaning.
3. **Component:** control-specific aliases mapped only to semantic tokens.

Feature code may consume semantic/component tokens, never primitive palette values directly. Theme changes must not alter meaning.

## 2. Required semantic token families

- Surface: canvas, panel, elevated, overlay, inverse.
- Text: primary, secondary, muted, inverse, link, disabled.
- Border: subtle, default, strong, focus.
- Status: neutral, info, success, warning, danger, critical.
- Trading: bid, ask, positive movement, negative movement, volume.
- Execution: proposed, authorized, pending, acknowledged, partial, confirmed, rejected, unknown.
- Position: ABSENT, OPENING, OPEN, MODIFYING, PARTIALLY_CLOSING, CLOSING, CLOSED, RECONCILIATION_REQUIRED, UNKNOWN.
- Position mode: NETTING, HEDGING, UNKNOWN.
- Protection: NOT_REQUESTED, REQUESTED, SUBMISSION_UNKNOWN, ACTIVE_CONFIRMED, AMEND_PENDING, CANCEL_PENDING, REJECTED, TRIGGERED_CONFIRMED, CLOSED, RECONCILIATION_REQUIRED.
- Risk: within-limit, near-limit, breached, reserved, suspended.
- Data quality: realtime, delayed, stale, gap, unknown.
- Interaction: hover, pressed, selected, disabled, focus-visible.
- Spacing: 4, 8, 12, 16, 24, 32, 40, 48 px baseline.
- Radius: 4, 8, 12 px; elevation levels 0–3.
- Motion: short/standard/long durations with reduced-motion override.

## 3. Color system

Define light and dark themes with equivalent semantic roles. Exact color values are implementation artifacts and must be validated using automated contrast tests and human review. Requirements:
- WCAG 2.2 AA contrast for normal text (4.5:1) and large text (3:1); non-text UI indicators generally 3:1 against adjacent colors.
- Positive/negative market movement must also use signs, labels or directional glyphs.
- Warning/critical states use icon + text + shape/pattern; never color alone.
- Bid/ask are distinguishable without relying only on hue.
- Focus ring is visible in both themes.
- Color vision deficiency simulations are part of visual QA.
- Do not encode DEMO/LIVE distinction solely by color; use persistent text labels.

## 4. Typography

Use a readable system sans-serif stack for interface text and a monospaced/tabular-numeric stack for prices, quantities, IDs and timestamps. Define semantic roles: display, page title, section title, body, compact body, label, caption, numeric large, numeric compact and code. Use a modular scale with documented line heights and weights; avoid font size below accessible platform defaults for critical data. Price and P&L columns use tabular numerals and fixed alignment. Support 200% text zoom without loss of critical functionality.

## 5. Iconography

Use one consistent licensed icon family with a documented version and attribution. Icons must have consistent stroke/filled grammar, optical sizing and baseline alignment. Every icon-only control has an accessible name and tooltip; decorative icons are hidden from assistive technology. Do not use ambiguous icons for buy/sell, risk, LIVE, broker acknowledgement or position closure without accompanying text. Avoid emoji as production status indicators.

## 6. Asset governance

Store token definitions as versioned JSON/CSS variables and generate typed exports. Validate schema, duplicate names, unresolved aliases, contrast, theme parity and unused tokens in CI. Font/icon license notices and asset provenance are retained. Theme customization is limited to approved semantic token overrides; users cannot recolor critical safety states to conceal them.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds canonical position, account-mode and protection semantic tokens. |
