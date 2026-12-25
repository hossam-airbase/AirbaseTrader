# Audio Alert Catalog and Semantic Sound Mapping

**Document ID:** AIRBASE-OPS-NOTIFY-004  
**Version:** 1.1.0-proposed  
**Status:** Proposed audio semantic catalog; asset licensing and device tests pending  
**Owner:** Product Experience / Accessibility Engineering  
**Last reviewed:** 2026-12-24

## 1. Principles

Audio is a redundant semantic cue, never the sole carrier of meaning. Every event remains understandable without sound. Audio MUST NOT imply execution, protection or profitability beyond source evidence. Catalog references use stable sound IDs; asset filenames are implementation details. Semantic stage takes precedence over direction, instrument and strategy.

## 2. Catalog contract

Each entry defines sound ID, semantic family/version, source classes/stages, priority eligibility, default enabled state, pattern description, duration budget, cooldown, concurrency/preemption, asset format, loudness normalization, accessible text label, preview asset, provenance/license and integrity hash.

Initial technical baseline: short locally bundled audio assets with a browser-compatible derivative selected by platform ADR and device testing. Do not fetch third-party audio at alert time. Verify asset hash and fall back to a neutral generated tone if an asset is unavailable. Codec/device behavior is VERIFY_AGAINST_TARGET_PLATFORM.

## 3. Initial catalog

| Sound ID | Meaning | Pattern concept | Default priority | Default |
|---|---|---|---|---|
| signal.opportunity | Signal detected; no order implied | One soft brief neutral note | P3 | Off |
| intent.proposed | Trade intent proposed | Two quiet separated notes | P3/P2 | Off |
| intent.authorized | Policy/approval passed | Short neutral confirmation pair | P2 | Off |
| order.submitted | Airbase submitted command | One dry low transient | P1/P2 | P1 on |
| order.unknown | Submission unresolved | Two uneven neutral pulses | P1 | On |
| broker.acknowledged | Broker acknowledged command | Distinct confirmation tone | P1/P2 | On |
| broker.rejected | Broker rejected command | Two descending short tones | P1 | On |
| execution.partial_fill | Partial fill confirmed | Three short evenly spaced notes | P1/P2 | On |
| execution.fill_confirmed | Fill confirmed | Clear concise confirmation motif | P1/P2 | On |
| position.reconciled_open | Position reconciled open | Warm short pair | P1/P2 | On |
| position.reconciled_closed | Position reconciled closed | Resolved short motif | P1/P2 | On |
| accounting.realized_final | Realized result finalized | Neutral finalization, no win/loss judgment | P2 | Off |
| pnl.unrealized_threshold | Provisional P&L threshold | Soft single note, rate-limited | P3 | Off |
| protection.requested | Protection change requested | Soft pending cue | P1/P2 | Off |
| protection.confirmed | Broker-confirmed protection change | Distinct confirmation motif | P1/P2 | On |
| protection.rejected | Protection change rejected | Caution motif | P1 | On |
| risk.warning | Risk threshold warning | Three measured caution pulses | P1 | On |
| risk.critical | Critical safety incident | Urgent but non-startling repeated motif | P0 | On; policy-locked |
| strategy.state_changed | Strategy lifecycle transition | Neutral two-part cue | P2 | Off |
| broker.disconnected | Broker connectivity lost | Repeating low-urgency warning | P1/P0 | On |
| broker.reconnected | Transport reconnected; reconciliation may remain pending | Neutral reconnect cue | P2 | Off |
| reconciliation.completed | Scope reconciled to broker evidence | Completion motif | P1/P2 | On |
| execution.failed | Known execution failure | Caution motif | P1 | On |
| mission.completed | Mission lifecycle complete | Neutral completion motif | P2 | Off |
| system.degraded | Platform service degraded | Repeating service warning | P1/P0 | On |
| system.recovered | Authoritative service recovery | Resolved neutral cue | P2 | Off |

A broker reconnect sound MUST NOT be the reconciliation-completed sound. P&L sounds must not imply a guaranteed result. Critical visual/inbox fallback is mandatory even if audio is enabled.

## 4. Semantic mapping

| Source class/stage | Sound ID | Text label | Forbidden implication |
|---|---|---|---|
| SIGNAL/DETECTED | signal.opportunity | Signal detected | Order submitted or trade opened |
| INTENT/PROPOSED | intent.proposed | Trade proposed | Approved or executed |
| INTENT/AUTHORIZED | intent.authorized | Intent authorized | Broker accepted |
| ORDER/SUBMITTED | order.submitted | Order submitted | Acknowledged or filled |
| ORDER/UNKNOWN | order.unknown | Order outcome unknown | Failed, rejected or filled |
| BROKER_ACK/ACKNOWLEDGED | broker.acknowledged | Broker acknowledged | Filled |
| BROKER_ACK/REJECTED | broker.rejected | Broker rejected | Position closed |
| EXECUTION/PARTIALLY_FILLED | execution.partial_fill | Partially filled | Fully filled |
| EXECUTION/FILLED | execution.fill_confirmed | Fill confirmed | Position fully closed |
| POSITION/RECONCILED | position.reconciled_closed | Position closed (reconciled) | Close merely requested |
| RISK/DETECTED | risk.warning / risk.critical | Risk warning / critical risk | Mitigation completed |
| PROTECTION/REQUESTED | protection.requested | Protection change requested | Protection active |
| PROTECTION/CONFIRMED | protection.confirmed | Protection confirmed by broker | Future protection guaranteed |
| SYSTEM/RECONNECTED | broker.reconnected | Connection restored; reconciliation may be pending | Positions reconciled |
| RECONCILIATION/COMPLETED | reconciliation.completed | Reconciliation completed | No future discrepancy possible |

## 5. Playback arbitration

One sound at a time per client by default. P0 may pre-empt P1/P2/P3; P1 may pre-empt P2/P3 only by policy. Do not stack competing sounds. Coalesce repeated identical low-priority sounds inside a configurable cooldown; never coalesce distinct fills or P0 incidents. Apply global and per-event rate limits. On rate limit, retain inbox events and show grouped count.

Replay is silent by default. Preview is an explicit user action and is labelled preview. If autoplay is blocked, device unavailable, OS mute active or tab suspended, update channel status and retain persistent visual notification. Avoid high-frequency, startling, excessively loud or long sounds. Test speakers, headphones and assistive-technology use cases.

## 6. Accessibility and asset governance

Every sound has a text equivalent and keyboard-accessible preview. Provide independent channel volume, optional haptic where supported and a no-audio profile. Critical routing remains enabled as policy, but playback cannot override browser/OS restrictions; visual and configured alternate channels are fallback. Do not use pitch alone for buy/sell, profit/loss, risk or environment.

Each asset requires source/author, license or original-creation declaration, attribution, binary hash, duration, loudness measurement and accessibility review. Reject unclear provenance or incompatible licenses. Catalog metadata is version-controlled; changes require UX/accessibility and operations review.

## 7. Acceptance

- Semantic stages are distinguishable in blinded operator testing.
- Signal, submitted, broker acknowledgement, partial/full fill and reconciled close are not confused.
- Replay is silent by default.
- Missing asset, denied autoplay and OS mute produce visible fallback.
- Ordinary preference updates cannot disable required critical routing.
- Assets pass duration, loudness, provenance/license, hash and accessibility checks.


## 8. Source-event mapping

Sound IDs are presentation identifiers, not domain event types. Map only registered source events:
- AIR-EVT-POS-002 `position.opened` -> `position.reconciled_open` after broker confirmation/reconciliation.
- AIR-EVT-POS-004 `position.partiallyclosed` -> partial-reduction text/audio cue (never the full-close cue).
- AIR-EVT-POS-005 `position.closed` -> `position.reconciled_closed` only after zero quantity and reconciliation.
- AIR-EVT-POS-006 `position.reconciliationrequired` -> critical discrepancy cue, never a closure cue.
- AIR-EVT-POS-008 `position.protectionstatechanged` -> protection-state cue that distinguishes ACTIVE_CONFIRMED from requested/rejected/unknown.
- AIR-EVT-POS-001/003/007 update or correct position context and must not imply a new fill unless the source event itself contains the confirmed execution fact.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Binds sound IDs to canonical position source events and forbids unconfirmed close/protection implications. |
