# Capital.com Capability Verification Matrix

**Document ID:** AIR-BROKER-CAP-001  
**Version:** 1.1.0-detailed-design  
**Status:** Unverified integration checklist  
**Mandatory label:** VERIFY_AGAINST_BROKER_SPEC

## 1. Verification rule
A generic adapter interface or old code sample is not proof of broker support. Verify against current official Capital.com API documentation, actual account type/region and controlled DEMO tests. Store spec URL/revision, verification date, environment, instrument/epic and test evidence in the capability registry.

## 2. Capability matrix

| Capability | Adapter requirement | Evidence required | Status |
|---|---|---|---|
| Authentication/session | credential exchange, token lifecycle, re-auth | current official spec and DEMO test | VERIFY_AGAINST_BROKER_SPEC |
| DEMO/LIVE separation | distinct endpoints/config/credential scopes | official docs and negative cross-env test | VERIFY_AGAINST_BROKER_SPEC |
| Account discovery | enumerate permitted accounts | schema and operator-selected account test | VERIFY_AGAINST_BROKER_SPEC |
| Balance/equity/margin | normalize currency and semantics | field definitions and UI reconciliation | VERIFY_AGAINST_BROKER_SPEC |
| Instrument discovery | broker epic to canonical instrument | sample account inventory | VERIFY_AGAINST_BROKER_SPEC |
| Market snapshots/history | OHLC, spread, timestamps, units | history/live comparison and session tests | VERIFY_AGAINST_BROKER_SPEC |
| Streaming | subscribe, heartbeat, gap/reconnect | protocol and disconnect tests | VERIFY_AGAINST_BROKER_SPEC |
| Order types | market/limit/stop and TIF mapping | exact support by instrument/account | VERIFY_AGAINST_BROKER_SPEC |
| Stops/limits | attach/modify/remove protection | distance, freeze and amendment rules | VERIFY_AGAINST_BROKER_SPEC |
| Close/reduce | partial/full close semantics | DEMO test and quantity units | VERIFY_AGAINST_BROKER_SPEC |
| Confirmation | resolve asynchronous deal reference | official semantics and timeout test | VERIFY_AGAINST_BROKER_SPEC |
| Execution reports | partial fills, price, fees, timestamps | stream/history consistency | VERIFY_AGAINST_BROKER_SPEC |
| Cancel/replace | cancellation and race behavior | DEMO cancel/fill race | VERIFY_AGAINST_BROKER_SPEC |
| Transactions/history | authoritative history and pagination | reconciliation completeness | VERIFY_AGAINST_BROKER_SPEC |
| Rate limits | endpoint quotas and retry semantics | official quota table and throttle test | VERIFY_AGAINST_BROKER_SPEC |
| Regional eligibility | product/account permissions | operator account and broker confirmation | VERIFY_AGAINST_BROKER_SPEC |

## 3. Domain-facing adapter ports
authenticate(environment); list_accounts(); get_account_snapshot(account_ref); list_instruments(account_ref); get_instrument_metadata(instrument_ref); get_market_snapshot(instrument_ref); subscribe_market_data(instruments); get_historical_bars(instrument_ref, range, timeframe); submit_order(authorized_command, idempotency_context); get_submission_confirmation(broker_reference); cancel_order(broker_order_ref); get_open_orders(account_ref); get_positions(account_ref); close_position(position_ref, quantity); modify_protection(position_ref, protection_spec); get_transactions(account_ref, range); health().

Every method returns normalized data plus raw evidence reference, broker timestamp, request correlation and capability status. Unsupported operations return explicit UNSUPPORTED_CAPABILITY; never silently emulate unsupported behavior.

## 4. Execution semantics
EMS persists a unique dispatch attempt before network submission. A timeout after write becomes SUBMISSION_UNKNOWN, not proof of failure. Resolve through broker confirmation, order lookup, transaction history and reconciliation. Never blindly repeat an ambiguous command. Retain broker references and raw evidence. Retry safe idempotent reads automatically; mutation retry requires broker-specific idempotency evidence and resolution of the prior attempt.

## 5. Account preservation and environment isolation
Adapter may disconnect its local token cache or suspend Airbase trading permission, but exposes no operation to disable, close, delete or deactivate the broker account. DEMO and LIVE are separate namespaces and visibly labeled. Operator explicitly selects account for protected discovery. Initial acceptance is read-only DEMO discovery and market-data validation; mutation testing is a separately approved DEMO phase.

## 6. Evidence record
Each capability record includes broker, environment, account type, region, instrument epic, capability, spec revision/URL, verified_at, test_run_id, result, limitations and reviewer.

## 7. Exit criteria
No execution approval until required capabilities are evidenced for the actual selected DEMO account and target instruments; unknown outcome, partial fills, reconnects, quotas and reconciliation pass; no critical discrepancy remains.
