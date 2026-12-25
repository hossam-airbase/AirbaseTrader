# AIR-TRD-POSITION-STATE-001 — Position Lifecycle and Netting/Hedging State Machines

**Document ID:** AIR-TRD-POSITION-STATE-001  
**Version:** 0.5.0-proposed  
**Status:** Proposed canonical position lifecycle; Broker, OMS/EMS, Risk and Portfolio owner approval pending  
**Owner:** Trading Engineering / Broker Integration  
**Last reviewed:** 2026-12-24  
**Authority:** Canonical Airbase position aggregate semantics. Broker account-mode and position-ID behavior remain broker-specific and must be verified before adapter activation.  
**Related:** [OMS/EMS order lifecycle](ORDER-LIFECYCLE-STATE-MACHINES.md), [Position Management and ITME](POSITION-MANAGEMENT-ITME-SPEC.md), [AIR-DB-001](../data/AIR-DB-001-UNIFIED-TRADING-DATABASE-AND-FINANCIAL-LEDGER.md), [AIR-NT-COMPAT-001](../engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md), [AIR-TEST-002](../quality/AIR-TEST-002-ENGINE-CONFORMANCE-AND-DIFFERENTIAL-TESTING.md).

## 1. Position authority and identity

A position is an account-scoped projection of broker-confirmed execution facts and broker position reports. Airbase may maintain strategy allocations and projected intraday values, but a strategy allocation is not a broker position and must not be confused with broker identity.

Position identity includes broker, account, immutable environment, instrument, position mode and (where supported) broker position reference. The position projection includes source watermark, reconciliation freshness, calculation version and unresolved discrepancy state.

Account position mode is one of:
- **NETTING:** one net position identity per broker-defined account/instrument aggregation scope.
- **HEDGING:** multiple independent position identities may coexist for the same account/instrument, including opposing sides.
- **UNKNOWN:** mode or broker identity semantics have not been verified. UNKNOWN is not silently coerced to NETTING or HEDGING.

**Broker mode, close-by-ID support, reduce-only semantics and position identifier behavior are broker-specific.** Capital.com official documentation confirms `GET /accounts/preferences` exposes `hedgingMode`, and `GET/DELETE /positions/{dealId}` use a permanent deal reference; opening/close/amend commands require `GET /confirms/{dealReference}`. The selected DEMO/LIVE account mode and exact behavior still require runtime read and controlled DEMO tests. Capital.com documents no partial-close size field; do not assume partial close. Never call `PUT /accounts/preferences` to change hedging mode or leverage.

## 2. Position aggregate

Required fields:
- position_id — stable Airbase aggregate ID.
- broker_position_ref — external identity where the broker provides one.
- account_id, environment, instrument_id, position_mode.
- side, open_quantity, closed_quantity, remaining_quantity.
- average_open_price, realized/unrealized P&L and currency/valuation metadata.
- opening_execution_refs, closing_execution_refs, correction references.
- allocation_version, strategy allocations and unallocated quantity.
- protection_refs and independent protection status.
- state, aggregate_version, source_watermark, last_reconciled_at.
- freshness, discrepancy_state, calculation_version.

All financial values use exact decimal types and instrument precision snapshots. Position quantity is never mutated solely from a strategy request or unconfirmed order acknowledgment.

## 3. Canonical lifecycle state machine

States:
- ABSENT — no confirmed open position exists.
- OPENING — one or more opening executions confirmed; position remains partially established.
- OPEN — broker-confirmed remaining quantity is positive and reconciled.
- MODIFYING — a position-management request is in flight; underlying exposure remains separately recorded.
- PARTIALLY_CLOSING — confirmed close executions reduce, but do not eliminate, remaining quantity.
- CLOSING — full close requested/in flight; position is not closed until confirmed.
- CLOSED — broker-confirmed remaining quantity is zero and reconciliation is current.
- RECONCILIATION_REQUIRED — broker facts conflict, are incomplete or are stale.
- UNKNOWN — external outcome or position identity cannot be resolved.

**Diagram ID:** AIR-DIAG-POS-001 · **Type:** UML state machine · **Owner:** Position / OMS

~~~mermaid
stateDiagram-v2
  [*] --> ABSENT
  ABSENT --> OPENING: broker-confirmed opening fill
  OPENING --> OPEN: opening quantity complete / broker snapshot reconciled
  OPENING --> RECONCILIATION_REQUIRED: incomplete or conflicting facts
  OPEN --> MODIFYING: authorized protection / management request
  MODIFYING --> OPEN: broker confirms modification
  MODIFYING --> RECONCILIATION_REQUIRED: reject / timeout / mismatch
  OPEN --> PARTIALLY_CLOSING: close fill < remaining quantity
  OPEN --> CLOSING: full close requested
  PARTIALLY_CLOSING --> OPEN: residual quantity confirmed
  PARTIALLY_CLOSING --> CLOSED: remaining quantity confirmed zero
  CLOSING --> CLOSED: broker confirms zero quantity
  CLOSING --> PARTIALLY_CLOSING: partial close confirmed
  CLOSING --> UNKNOWN: outcome ambiguous
  RECONCILIATION_REQUIRED --> OPEN: broker facts resolve positive quantity
  RECONCILIATION_REQUIRED --> CLOSED: broker facts resolve zero quantity
  RECONCILIATION_REQUIRED --> UNKNOWN: evidence incomplete
  UNKNOWN --> RECONCILIATION_REQUIRED: broker query / history available
  CLOSED --> RECONCILIATION_REQUIRED: late correction / reopened broker fact
~~~

CLOSED is not inferred from a local close request, cancel request, UI action, strategy decision, timeout or stale snapshot.

## 4. Netting account semantics

For NETTING, the broker-defined aggregate key is normally account + environment + instrument, subject to verified venue semantics. Opposing executions can reduce existing exposure, close it, or cross through zero into the opposite direction.

**Diagram ID:** AIR-DIAG-POS-002 · **Type:** UML state machine · **Owner:** Position / Accounting

~~~mermaid
stateDiagram-v2
  [*] --> FLAT
  FLAT --> LONG: confirmed buy opens
  FLAT --> SHORT: confirmed sell opens
  LONG --> LONG: buy increases long
  LONG --> REDUCING_LONG: sell quantity < long quantity
  LONG --> FLAT: sell quantity = long quantity
  LONG --> SHORT: sell quantity > long quantity; confirmed zero crossing
  REDUCING_LONG --> LONG: residual long confirmed
  SHORT --> SHORT: sell increases short
  SHORT --> REDUCING_SHORT: buy quantity < short quantity
  SHORT --> FLAT: buy quantity = short quantity
  SHORT --> LONG: buy quantity > short quantity; confirmed zero crossing
  REDUCING_SHORT --> SHORT: residual short confirmed
  LONG --> RECONCILIATION_REQUIRED: conflicting report
  SHORT --> RECONCILIATION_REQUIRED: conflicting report
  FLAT --> RECONCILIATION_REQUIRED: late execution / correction
~~~

Rules:
1. Apply each execution fact exactly once by broker execution identity/idempotency key.
2. A crossing execution must be split into close-old-side and open-new-side accounting legs; preserve the source execution reference on both derived legs.
3. Average open price, realized P&L, financing and fees follow the approved instrument/accounting model; no generic formula may override broker contract semantics.
4. Strategy allocations must be deterministically reduced/rebalanced when a net position is reduced. Unallocated external exposure remains explicit.
5. A broker report that omits position identity or scope is not sufficient to silently assign strategy ownership.
6. Netting behavior must be compared against broker reports and the pinned reference engine; reference parity does not establish broker capability.

## 5. Hedging account semantics

For HEDGING, each broker position identity remains independent. Multiple same-instrument positions may exist concurrently and may have opposite directions.

**Diagram ID:** AIR-DIAG-POS-003 · **Type:** UML state machine · **Owner:** Position / Reconciliation

~~~mermaid
stateDiagram-v2
  [*] --> NO_POSITIONS
  NO_POSITIONS --> POSITION_A_OPEN: broker position ref A confirmed
  NO_POSITIONS --> POSITION_B_OPEN: broker position ref B confirmed
  POSITION_A_OPEN --> POSITION_A_PARTIAL_CLOSE: close against A confirmed partially
  POSITION_A_PARTIAL_CLOSE --> POSITION_A_OPEN: residual A confirmed
  POSITION_A_PARTIAL_CLOSE --> NO_POSITIONS: A quantity reaches zero
  POSITION_A_OPEN --> POSITION_A_CLOSED: full close against A confirmed
  POSITION_B_OPEN --> POSITION_B_CLOSED: full close against B confirmed
  POSITION_B_OPEN --> POSITION_B_PARTIAL_CLOSE: close against B confirmed partially
  POSITION_B_PARTIAL_CLOSE --> POSITION_B_OPEN: residual B confirmed
  POSITION_B_PARTIAL_CLOSE --> NO_POSITIONS: B quantity reaches zero
  POSITION_A_OPEN --> RECONCILIATION_REQUIRED: identity/quantity mismatch
  POSITION_B_OPEN --> RECONCILIATION_REQUIRED: identity/quantity mismatch
  RECONCILIATION_REQUIRED --> POSITION_A_OPEN: A identity resolved
  RECONCILIATION_REQUIRED --> POSITION_B_OPEN: B identity resolved
  RECONCILIATION_REQUIRED --> NO_POSITIONS: all scoped positions confirmed absent
~~~

Rules:
1. Position ID is mandatory for close/modify if broker semantics require it; never substitute instrument-only close for position-specific close without verified support.
2. Long and short positions remain separate; do not net them internally unless the broker reports a verified netting account mode.
3. Each position has independent opening/closing execution references, protection state and allocation.
4. Closing one hedge must not mutate another position's quantity or protection.
5. Portfolio exposure may aggregate across hedges for risk, but the position ledger retains each position identity.
6. If broker position references are unstable or absent, reconciliation matching rules must be explicit and ambiguous matches remain unresolved.

## 6. Protection lifecycle

Protection orders (stop loss, take profit, trailing protection where supported) are independent OMS/EMS order aggregates linked to a position. A position's protection status is derived from broker-confirmed protection facts, not from a local intended stop value.

Protection states: NOT_REQUESTED, REQUESTED, SUBMISSION_UNKNOWN, ACTIVE_CONFIRMED, AMEND_PENDING, CANCEL_PENDING, REJECTED, TRIGGERED_CONFIRMED, CLOSED, RECONCILIATION_REQUIRED.

**Diagram ID:** AIR-DIAG-POS-004 · **Type:** UML state machine · **Owner:** OMS / EMS / Position

~~~mermaid
stateDiagram-v2
  [*] --> NOT_REQUESTED
  NOT_REQUESTED --> REQUESTED: approved protection intent
  REQUESTED --> ACTIVE_CONFIRMED: broker confirms active
  REQUESTED --> SUBMISSION_UNKNOWN: ambiguous submit
  REQUESTED --> REJECTED: broker rejects
  ACTIVE_CONFIRMED --> AMEND_PENDING: authorized amendment
  ACTIVE_CONFIRMED --> CANCEL_PENDING: authorized cancellation
  AMEND_PENDING --> ACTIVE_CONFIRMED: amendment confirmed
  CANCEL_PENDING --> CLOSED: cancellation confirmed
  ACTIVE_CONFIRMED --> TRIGGERED_CONFIRMED: broker confirms trigger/execution
  SUBMISSION_UNKNOWN --> RECONCILIATION_REQUIRED: lookup required
  RECONCILIATION_REQUIRED --> ACTIVE_CONFIRMED: broker reports active
  RECONCILIATION_REQUIRED --> CLOSED: broker confirms absent/closed
  RECONCILIATION_REQUIRED --> UNKNOWN: evidence incomplete
~~~

Protection quantity must be reconciled against residual position quantity after partial fills/closes. If protection is rejected, missing or undersized, Risk Authority applies the configured policy (block new exposure, alert, or approved remediation). It must not falsely display a protected position.

## 7. Event and persistence mapping

Canonical position event mapping is registered in [EVENT-CONTRACTS.md](../interfaces/EVENT-CONTRACTS.md): `AIR-EVT-POS-001` position.reconciled; `AIR-EVT-POS-002` position.opened; `AIR-EVT-POS-003` position.modified; `AIR-EVT-POS-004` position.partiallyclosed; `AIR-EVT-POS-005` position.closed; `AIR-EVT-POS-006` position.reconciliationrequired; `AIR-EVT-POS-007` position.correction.applied; `AIR-EVT-POS-008` position.protectionstatechanged. `OPENING`, `CLOSING` and other in-flight states remain aggregate states/commands, not published fact events. Payload requirements are owned by EVENT-CONTRACTS.

Persist position projections and allocations using AIR-DB-001. Broker execution facts remain immutable. Corrections append reversal/correction facts and rebuild affected position and ledger projections. Every event carries account/environment, instrument, position ID, aggregate version, source watermark, execution references, broker timestamps and correction lineage.

## 8. Risk, portfolio and execution boundaries

- Strategy and ITME emit ManagementProposal; they do not mutate a position or broker.
- Risk Authority validates the exact close/modify intent, account mode, position ID, residual quantity, margin and protection consequences.
- OMS owns canonical close/modify order lifecycle; EMS owns broker dispatch attempt and response.
- Execution facts update position projection only after idempotent broker fact ingestion.
- Portfolio aggregates risk exposure across positions without destroying per-position identity.
- Reconciliation is authoritative for broker-side position identity and quantity within verified broker report scope.
- An unresolved position discrepancy blocks exposure increase in the affected account/instrument scope; permitted risk-reducing actions follow a separately approved recovery policy.
- Broker account existence and configuration are never changed by position lifecycle or emergency handling.

## 9. Required conformance tests

| Test ID | Scenario | Acceptance |
|---|---|---|
| POS-001 | Netting buy opens long | One account/instrument net position; exact confirmed quantity |
| POS-002 | Netting same-side fill increases | Quantity and weighted average open price correct |
| POS-003 | Netting opposite fill partial close | Residual quantity and realized P&L correct |
| POS-004 | Netting opposite fill exactly closes | Closed only after broker-confirmed zero |
| POS-005 | Netting cross-zero reversal | Close and open legs separately traceable to source execution |
| POS-006 | Hedging same-instrument long and short | Two independent position IDs preserved |
| POS-007 | Close one hedge | Other position and protection unchanged |
| POS-008 | Missing/ambiguous broker position ID | No guessed match; reconciliation required |
| POS-009 | Partial close with active protection | Protection quantity reconciled to residual position |
| POS-010 | Protection submission timeout | State unknown; lookup before retry |
| POS-011 | Protection rejection | Not shown as active; configured safety policy applied |
| POS-012 | Duplicate execution fact | No duplicate position or ledger mutation |
| POS-013 | Late correction / fill bust | Original evidence preserved; compensating correction applied |
| POS-014 | Stale position snapshot | Cannot overwrite newer execution-derived quantity |
| POS-015 | Account mode unknown | No implicit netting/hedging assumption; exposure increase blocked |
| POS-016 | DEMO/LIVE cross-scope position reference | Rejected; no cross-environment projection |
| POS-017 | Portfolio aggregate across hedges | Risk aggregation correct while individual positions remain separate |
| POS-018 | Reconciliation incomplete | Position remains UNKNOWN/RECONCILIATION_REQUIRED, never falsely flat |

## 10. Acceptance and open decisions

- [ ] Broker-specific account mode and position ID behavior verified for Capital.com DEMO and LIVE independently.
- [ ] Close-by-position, reduce-only, partial close and protection capabilities verified from official broker documentation and DEMO evidence.
- [ ] Event names registered in EVENT-CONTRACTS and schema references reconciled.
- [ ] Database FK/unique/index constraints reconciled with SCHEMA-SPECIFICATION and AIR-DB-001.
- [ ] OMS/EMS command mapping and Risk Authority policies approved.
- [ ] Netting/hedging differential tests executed against the supported NautilusTrader subset and broker DEMO.
- [ ] Accounting formulas independently reviewed for each supported CFD contract model.

No broker account is disabled, deleted, deactivated or closed by any position state transition. Airbase trading permissions may be independently restricted without changing broker account lifecycle.

## 10.1 Capital.com documentation facts (2026-12-24)

Official API documentation confirms the `hedgingMode` account preference, permanent `dealId` position reference, position-specific GET/DELETE routes, protection-only PUT route and asynchronous `dealReference` confirmation with `affectedDeals`. The close endpoint has no documented partial-size parameter. These facts do not verify the actual selected account mode or guarantee support for every CFD instrument. See [Capital.com API endpoint map](../broker/CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md) and [capability matrix](../broker/CAPITAL-COM-CAPABILITY-MATRIX.md).

## 11. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0-proposed | 2026-12-24 | Established canonical position lifecycle, separate netting/hedging state machines, protection lifecycle and conformance matrix. |
| 0.2.0-proposed | 2026-12-24 | Mapped all position facts to registered AIR-EVT-POS event IDs and separated in-flight states from emitted facts. |
| 0.3.0-proposed | 2026-12-24 | Assigned stable diagram IDs and registered all four position state machines in the C4 diagram registry. |
| 0.4.0-proposed | 2026-12-24 | Normalizes position event type identifiers to the canonical lowercase alphanumeric dotted-segment grammar enforced by CI. |
| 0.5.0-proposed | 2026-12-24 | Adds Capital.com official position identity and confirmation facts; prohibits undocumented partial-close assumptions and account preference mutation. |
