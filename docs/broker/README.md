# Broker Integration Engineering

**Document ID:** AIRBASE-BRK-PKG-001  
**Version:** 1.1.0-proposed  
**Status:** Proposed broker documentation index; official facts and DEMO evidence tracked in capability matrix  
**Owner:** Broker Integration / Execution Engineering  
**Last reviewed:** 2026-12-24

## Normative package

| Document | Scope |
|---|---|
| [Capital.com integration master](CAPITAL-COM-INTEGRATION-PACKAGE.md) | Architecture, invariants, deployment boundary and implementation sequence |
| [Authentication and sessions](CAPITAL-COM-AUTHENTICATION-SESSION-SPEC.md) | API key secret references, session flow, token lifecycle and read-only enforcement |
| [Endpoint mapping and schemas](CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md) | REST endpoint inventory, canonical payloads, schema governance |
| [Instrument and market data](CAPITAL-COM-INSTRUMENT-AND-MARKET-DATA-SPEC.md) | Epic mapping, metadata, quotes, history and WebSocket ingestion |
| [Execution and position sync](CAPITAL-COM-EXECUTION-AND-POSITION-SYNC-SPEC.md) | OMS/EMS boundary, order states, unknown outcomes and broker-reconciled positions |
| [Errors, quotas and recovery](CAPITAL-COM-ERROR-RATE-LIMIT-RECOVERY-SPEC.md) | Error taxonomy, rate limiting, reconnect and recovery |
| [Integration tests and LIVE gates](CAPITAL-COM-INTEGRATION-TEST-AND-LIVE-GATES.md) | Test pyramid, DEMO mutation gate and independent LIVE activation |

## Authority chain

Strategy/AI/ITME proposal → TradeIntent → deterministic Risk Authority → atomic reservation → OMS → EMS → broker adapter → Capital.com → broker evidence → reconciliation → position projection/accounting.

No component outside the adapter has broker credentials. No component outside EMS can request adapter mutation. Broker acknowledgements are not fills; close requests are not flat confirmation.

## Implementation order

1. Pin official broker schema and capture sanitized fixtures.
2. Complete auth/session and protected read-only discovery.
3. Verify account and instrument mappings.
4. Complete streaming and REST recovery.
5. Implement execution and unknown-outcome reconciliation.
6. Complete position/protection synchronization.
7. Run DEMO contract, integration, fault and soak suites.
8. Assemble independent LIVE dossier; activation remains a separate explicit operator action.

## Status

All documents are proposed specifications. No API credentials, account identifiers, enabled mutation settings or LIVE authorization belong in this repository. Officially documented route facts are separated from selected-account/runtime DEMO evidence in CAPITAL-COM-CAPABILITY-MATRIX.md. Current official docs verify hedgingMode observation, dealId position GET/full DELETE, protection-only PUT and dealReference/affectedDeals confirmation. Partial close is not documented and MUST NOT be assumed.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Aligns package index with official-doc verified Capital.com capabilities and remaining DEMO gates. |
