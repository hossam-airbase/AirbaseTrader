# Capital.com Capability Verification Matrix

**Document ID:** AIR-BROKER-CAP-001  
**Version:** 1.3.0-detailed-design  
**Status:** Mixed official-documentation verification and DEMO-required capability checklist  
**Owner:** Broker Integration / Execution Engineering  
**Last reviewed:** 2026-12-24  
**Mandatory label:** VERIFY_AGAINST_BROKER_SPEC

## 1. Verification rule
A generic adapter interface or old code sample is not proof of broker support. Verify against current official Capital.com API documentation, actual account type/region and controlled DEMO tests. Store spec URL/revision, verification date, environment, instrument/epic and test evidence in the capability registry.

## 2. Capability matrix

| Capability | Adapter requirement | Evidence required | Status |
|---|---|---|---|
| Authentication/session | POST /session, CST/X-SECURITY-TOKEN, 10-minute idle expiry | Official API documentation verified 2026-12-24; account/session DEMO test pending | OFFICIAL_SPEC_VERIFIED / DEMO_REQUIRED |
| DEMO/LIVE separation | distinct endpoints/config/credential scopes | official docs and negative cross-env test | VERIFY_AGAINST_BROKER_SPEC |
| Account discovery | GET /accounts and GET /accounts/preferences; hedgingMode observable | Official API documentation verified 2026-12-24; selected-account response and account mode DEMO/runtime evidence pending | OFFICIAL_SPEC_VERIFIED / DEMO_REQUIRED |
| Balance/equity/margin | normalize currency and semantics | field definitions and UI reconciliation | VERIFY_AGAINST_BROKER_SPEC |
| Instrument discovery | broker epic to canonical instrument | sample account inventory | VERIFY_AGAINST_BROKER_SPEC |
| Market snapshots/history | OHLC, spread, timestamps, units | history/live comparison and session tests | VERIFY_AGAINST_BROKER_SPEC |
| Streaming | subscribe, heartbeat, gap/reconnect | protocol and disconnect tests | VERIFY_AGAINST_BROKER_SPEC |
| Order types | market/limit/stop and TIF mapping | exact support by instrument/account | VERIFY_AGAINST_BROKER_SPEC |
| Stops/limits | attach/modify/remove protection | distance, freeze and amendment rules | VERIFY_AGAINST_BROKER_SPEC |
| Full close | DELETE /positions/{dealId}; dealReference confirmation | Official full-close route documented; DEMO confirmation/reconciliation test pending | OFFICIAL_ROUTE_VERIFIED / DEMO_REQUIRED |
| Partial close | Partial quantity reduction | No partial-size field is documented for DELETE /positions/{dealId}; no quantity update in PUT /positions/{dealId} | NOT_SUPPORTED_BY_DOCUMENTED_API / DO_NOT_ASSUME |
| Confirmation | GET /confirms/{dealReference}; affectedDeals fan-out | Official API documentation verified 2026-12-24; multi-deal DEMO fixture pending | OFFICIAL_SPEC_VERIFIED / DEMO_REQUIRED |
| Execution reports | partial fills, price, fees, timestamps | stream/history consistency | VERIFY_AGAINST_BROKER_SPEC |
| Cancel/replace | cancellation and race behavior | DEMO cancel/fill race | VERIFY_AGAINST_BROKER_SPEC |
| Transactions/history | authoritative history and pagination | reconciliation completeness | VERIFY_AGAINST_BROKER_SPEC |
| Rate limits | per-endpoint 10 rps; auth and POST position/working-order quotas | Official API documentation verified 2026-12-24; live throttle test pending | OFFICIAL_SPEC_VERIFIED / DEMO_REQUIRED |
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


## 8. Official documentation findings (2026-12-24)

| Finding | Officially documented | Airbase constraint / remaining test |
|---|---|---|
| Read-only API keys | No read-only API-key privilege class is documented; API keys permit trading. | Read-only discovery is an Airbase method/path allowlist. Negative tests must prove mutation routes send zero network requests. |
| Account mode | `GET /accounts/preferences` returns `hedgingMode`; `PUT /accounts/preferences` can change it. | Read mode only. Airbase MUST NOT mutate preferences, leverage or hedging mode. DEMO/LIVE values must be read from each selected account independently. |
| Position identity | `GET /positions/{dealId}` and `DELETE /positions/{dealId}` use permanent deal ID for a confirmed trade; POST/PUT/DELETE responses require dealReference confirmation. | Preserve broker dealId as position reference; test independent hedges and close confirmation on DEMO. Partial close is not documented and must not be assumed. |
| Opening confirmation | `POST /positions` returns dealReference; `GET /confirms/{dealReference}` returns status and affectedDeals, which may contain several opened position IDs. | Persist parent-intent to every affected deal ID; no single-position assumption. |
| Protection constraints | PUT /positions/{dealId} amends protection only; guaranteed stop and trailing stop have documented mutual exclusions; guaranteed stop cannot be used when hedgingMode is true; real-stock stop/take-profit support is limited. | Capability is instrument/account scoped; CFD assumptions cannot be generalized to all instruments. |
| Rate/stream quotas | Official per-endpoint request rate, auth/POST quotas, 5-minute WebSocket idle close, 40 market-data and 40 OHLC instruments per connection, 4500 slow-consumer and 1008 session-revoked close codes. | Configure headroom; test reconnect/backfill and quotas in DEMO. Do not apply POST quotas to DELETE routes without documentation. |

**Source:** [Capital.com Public API](https://open-api.capital.com/), current documentation/changelog observed 2026-12-24. This verifies documentation facts, not behavior of the operator's actual accounts or instruments.



## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-detailed-design | 2026-12-24 | Expanded broker capability matrix and verification requirements. |


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-detailed-design | 2026-12-24 | Expanded broker capability matrix and verification requirements. |
| 1.2.0-detailed-design | 2026-12-24 | Adds official-doc verified session/account-mode/position identity/confirmation/quota facts while preserving DEMO test gates. |
| 1.3.0-detailed-design | 2026-12-24 | Distinguishes full close from protection amendment and records that partial close is not documented by the current API route set. |
