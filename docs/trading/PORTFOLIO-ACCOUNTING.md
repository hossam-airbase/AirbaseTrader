# Portfolio Accounting, Valuation and Reconciliation

**Document ID:** AIRBASE-TRD-PORTFOLIO-001  
**Version:** 1.1.3-proposed  
**Status:** Proposed accounting authority; Accounting/Risk/Data owner approval and golden fixture execution pending  
**Owner:** Portfolio Accounting / Quantitative Engineering  
**Last reviewed:** 2026-12-24

## 1. Authority

The broker is authoritative for broker-side cash, equity, margin, orders, executions and positions to the extent verified reports support them. Airbase maintains an auditable internal ledger and projections; it must not silently replace broker facts. Every displayed value identifies source, currency, as-of time and freshness.

## 2. Separate ledgers and projections

- Execution ledger: broker-confirmed fills, corrections, fees and references.
- Cash/financing ledger: deposits, withdrawals, adjustments, financing, dividends, taxes and charges where reported.
- Position projection: quantity, direction, average entry, realized/unrealized P&L estimate, protection and broker snapshot.
- Risk ledger: authorization, reservations, consumption, release and policy version.
- Valuation snapshot: prices, FX rates, instrument metadata, calculation version and timestamp.
- Audit ledger: immutable evidence and correction events.

Do not collapse these into one mutable balance field.

## 3. Financial event fields

Persist broker-confirmed executions using the canonical `broker_execution_fact` entity in [SCHEMA-SPECIFICATION.md](../data/SCHEMA-SPECIFICATION.md). This accounting specification owns ledger semantics and posting rules, not a competing execution-fact schema.

Each event includes internal ID, broker/account/environment reference, instrument, event type, signed amount/currency, quantity/price units, broker event or execution ID, broker event time, receive/effective time, source payload reference, adapter version, correction reference and correlation ID.

Deduplicate by broker identity plus account/environment where stable IDs exist. If stable IDs are absent, use a documented composite fingerprint with collision handling; never silently discard ambiguous events.

## 4. Valuation

For a simple linear contract, candidate gross P&L is signed quantity × price movement × contract multiplier × quote-to-account FX. This is not universal. Long/short sign, contract currency, multiplier, point value, inverse/quanto payoff, broker spread convention, financing and fee treatment must be defined per verified instrument.

Every valuation records instrument metadata revision, side/quantity, mark source and bid/ask/last convention, price/FX timestamps and freshness, payoff model version, cost inputs, account currency, rounding policy, calculation version and uncertainty. Unknown charges are disclosed, not silently treated as zero.

## 5. Risk reservation versus broker margin

Maintain separate values for approved risk budget, active Airbase reservation, estimated exposure, broker-reported margin used/free, pending order exposure, broker-confirmed position exposure and stressed exposure. Reservation is not broker margin.

Reservation consumption/release is deterministic, transactional and idempotent. Partial fills convert corresponding reserved amount to consumed exposure under policy; residual reservation remains while unfilled order outcome is unresolved. Timeout alone never releases capacity.

## 6. Reconciliation

Compare account snapshot, working orders, transactions, executions, positions, cash and margin where available. Store query window, cursor/page coverage, source timestamps, adapter/spec version, completeness flags, internal snapshot version, discrepancies and operator disposition.

Outcomes include MATCHED, INTERNAL_MISSING, BROKER_MISSING, QUANTITY_MISMATCH, PRICE_MISMATCH, CASH_MISMATCH, DUPLICATE, STALE_SOURCE, INCOMPLETE_WINDOW, UNKNOWN and MANUAL_REVIEW.

Missing position data is not proof of flatness. Authoritative flat state requires a complete broker response for the correct account/instrument/time horizon with no unresolved stream/history gap. Unresolved financial discrepancy blocks new exposure for affected scope.

## 7. Corrections and audit

Never rewrite historical fill, fee, balance or position events. Append correction/reversal events referencing original record and broker evidence. Preserve original and corrected calculations, model versions and approvals. Rebuild projections from ordered events and compare with broker snapshots.

## 8. Golden fixtures

Test long/short linear positions, partial/multiple fills, fees, financing, FX conversion, currency rounding, stale FX, broker adjustments, duplicate events, corrected fills, partial close, overnight holding, market gaps, incomplete history and reconciliation mismatch. Expected values require independent review and verified contract metadata.


## Position lifecycle and ledger posting invariants

Position aggregate and position-state semantics are defined by [Active Position Management and ITME](POSITION-MANAGEMENT-ITME-SPEC.md); OMS order and EMS execution-attempt lifecycles are defined separately by [Canonical OMS and EMS State Machines](ORDER-LIFECYCLE-STATE-MACHINES.md). `position_projection` is a rebuildable projection; broker execution, financing and commission facts are immutable evidence. Synthetic reconciliation fills or inferred adjustments MUST NOT be represented as broker-confirmed execution facts. Corrections append linked compensating transactions and preserve original evidence.

Posted financial transactions require the logical entities `ledger_account`, `ledger_transaction` and `ledger_entry`. These entities are not yet present in the canonical [SCHEMA-SPECIFICATION.md](../data/SCHEMA-SPECIFICATION.md); their field definitions, keys, constraints and ownership must be added there through an owner-approved change before ledger implementation. Until then, this posting model remains proposed and non-deployable. For each posted transaction and currency, total debits MUST equal total credits; each entry has exactly one positive debit or credit side. Posted entries are immutable; corrections use compensating transactions. Broker-reported balances/margin remain external facts and are not overwritten by internal projections.

## Unified database and engine compatibility

This document owns ledger posting, valuation provenance and accounting invariants. The integrated entity model, immutable fact storage, transaction boundaries and recovery rules are defined by the canonical [SCHEMA-SPECIFICATION.md](../data/SCHEMA-SPECIFICATION.md). NautilusTrader Portfolio is treated as a derived runtime projection, not Airbase's financial ledger authority; see [AIR-NT-COMPAT-001](../engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md).


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Links position state authority and defines double-entry posting and non-authoritative synthetic reconciliation boundaries. |
| 1.1.1-proposed | 2026-12-25 | Removes references to unintegrated AIR-TRD-POSITION-STATE-001 and AIR-DB-001 paths; links to the existing position-management, OMS/EMS and canonical schema authorities without claiming absent artifacts. |
| 1.1.2-proposed | 2026-12-25 | Removes the remaining stale AIR-DB-001 reference and makes SCHEMA-SPECIFICATION the sole linked logical schema authority. |
| 1.1.3-proposed | 2026-12-25 | Corrects the false assertion that ledger entities already exist in SCHEMA-SPECIFICATION and records their addition as an owner-approved schema dependency; fixes the escaped-newline section formatting. |
