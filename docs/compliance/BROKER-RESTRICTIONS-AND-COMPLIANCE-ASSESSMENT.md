# Compliance, Broker Restrictions and Jurisdiction Assessment
**ID:** AIR-COMP-BROKER-001 | **Version:** 1.0.0-proposed | **Status:** Assessment framework; no clearance implied

## Purpose and limits
Defines assessment required before offering or enabling automated CFD trading. It is not legal advice, regulatory opinion, Capital.com approval or confirmation of eligibility. Applicability depends on legal entity, residence, client classification, product, marketing, custody/agency role, automation and broker terms. Obtain qualified local counsel and written broker confirmation.

## Jurisdiction and entity assessment
For each entity and target user jurisdiction document incorporation/management/tax residence; client residency and classification; CFD instruments/leverage/margin/shorting; whether functions constitute software provision, investment advice, portfolio management, arranging/dealing, copy trading or signal service; marketing/financial promotions/performance claims; privacy/cross-border transfers/localization/retention/breach notices; AML/KYC responsibility; sanctions; recordkeeping/complaints/best execution/conflicts disclosures; consumer protection/appropriateness/suitability/risk warnings; tax; outsourcing/cloud/AI/subprocessors.

Do not infer legal status from user location or broker availability. Country-specific requirements need current primary sources and counsel review.

## Broker restrictions assessment
For each API/spec/terms revision capture official URL, publication/effective date, retrieval date, endpoint/product/region/account scope and verifier. Verify API eligibility, account/region restrictions, API key privileges, session expiry/rotation, DEMO/LIVE selection, order/protection semantics, instrument limits/precision, market-data display/redistribution/derived-data rights, rate limits/subscription caps, automated/unattended/HFT/third-party access restrictions, prohibited behavior, maintenance/change notice/termination, data export/commercial use and credential-sharing restrictions.

Unverified broker facts are tagged VERIFY_AGAINST_BROKER_SPEC. Observed behavior is not contractual permission.

## Platform controls
No credential sharing between tenants. Explicit operator-selected account identity. No browser/strategy/AI/plugin direct broker access. Airbase cannot enable/disable account lifecycle, change broker account configuration or preferences. Internal trading authorization is independent of account existence. Disclosures accurately describe CFD leverage, loss risk, execution limitations, slippage, financing, spreads and outages. Backtest/performance claims disclose costs, lookahead/survivorship risks and simulation limits. Uncertainty disables affected Airbase capability, not broker account.

## Workflow and gate
Identify legal entity/markets/client category; obtain current official broker terms and account-specific permission confirmation; map functions/data flows to regulatory/privacy/consumer requirements; obtain counsel and broker clarification; implement controls/disclosures; independent review; reassess on jurisdiction, instrument, automation, provider, marketing or terms change.

## Evidence register
Assessment record: ID, jurisdiction, entity, product/instrument, broker/account class, source version/date/URL, interpretation, owner, counsel/broker response, control mapping, test/evidence, unresolved issue, approval and expiry/review date. No jurisdiction is approved while material questions remain open.

## Current status
No local regulatory clearance, tax determination, broker commercial/API permission or account eligibility is asserted here. These require current primary evidence and qualified review. CFD trading involves substantial risk of loss.
