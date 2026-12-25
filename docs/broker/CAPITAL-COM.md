# Capital.com Broker Adapter Specification

**Document ID:** AIRBASE-BRK-CAP-BASE-001  
**Version:** 1.0.0-proposed  
**Status:** Proposed broker adapter baseline; all broker-specific claims require official-spec and DEMO verification  
**Owner:** Broker Integration / Execution Engineering  
**Last reviewed:** 2026-12-24

**Status:** design baseline. Broker-specific facts are **VERIFY_AGAINST_BROKER_SPEC** until checked against current official documentation and exercised on the operator's demo account.

## Canonical broker port
Proposed operations: authenticate(environment, credential_ref); get_accounts(); get_account_snapshot(account_ref); search_instruments(); get_instrument(); subscribe_market_data(); get_historical_bars(); submit_order(command, idempotency_key); get_order_confirmation(reference); amend_protection(); close_position(); get_open_positions(); get_working_orders(); get_transactions(cursor); reconcile(account_ref); health().

Unsupported operations return explicit capability results, never silent emulation.

## Environment isolation
DEMO and LIVE have separate base URLs, credentials, session state, account references, permission flags and telemetry. Selected environment appears on every trading surface. No automatic fallback between environments. Adapter exposes no account disable/delete/deactivate operation.

## Capability discovery
Discover broker-provided account and instrument metadata. Capture epic/symbol, asset class, status, market hours, currency, precision, min/max size, step, margin factors and available order/protection features where supplied. Requested FX, commodities, crypto, indices, rates, equities and bonds are product requirements, not universal availability claims.

## Authentication and streaming
Secrets manager only; never browser storage, source or logs. Verify session expiry/renewal, headers, token behavior, quotas and reconnect rules against official docs. For supported streaming, implement heartbeat, gap detection, reconnect jitter, subscription restoration, backpressure and REST reconciliation.

## Order semantics
Canonical states distinguish accepted, authorized, dispatch pending, submission unknown, acknowledged, partial, filled, rejected, cancel pending, cancelled, amend pending and reconciliation required. An acknowledgement/deal reference is not necessarily a fill. Resolve using the current documented confirmation mechanism.

## Error and rate handling
Do not hardcode remembered quotas. Configure per-endpoint token buckets from verified limits. Classify authentication, validation, rate limit, transient network, market closed, margin, invalid instrument, broker rejection and unknown errors. Retry only reads or operations proven safe by broker semantics.

## Test matrix
Invalid/expired credentials; DEMO/LIVE isolation; unsupported instrument; closed market; precision/min size; timeout before/after broker acceptance; duplicate/delayed confirmation; partial/multiple fills; cancel/amend race; stream disconnect/gap; rate limit; snapshot mismatch; unsupported protection.

## Live readiness
Requires current spec review, operator-confirmed account selection, broker permission verification, successful demo soak, reconciliation proof, risk sign-off, legal/regulatory assessment, secret rotation, incident runbooks and explicit operator activation. Do not claim permits or permissions without evidence.


## Detailed integration specification

The implementation-ready broker abstraction, Capital.com REST/WebSocket mapping, session security, account/instrument discovery, market data, order/protection lifecycle, rate limits, recovery, reconciliation, security controls, test gates and reference-engine evaluation are defined in [Broker Abstraction and Capital.com Integration Engineering Specification](BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md).

This document remains the concise adapter baseline. The detailed specification is subordinate to the global authority boundaries and account-preservation invariants. All broker facts remain `VERIFY_AGAINST_BROKER_SPEC` until current documentation and controlled DEMO evidence are attached.
