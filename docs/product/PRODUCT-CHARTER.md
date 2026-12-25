# Airbase Trader Pro — Product and Engineering Charter

**Document ID:** AIR-PROD-CHARTER-001  
**Version:** 1.1.0-detailed-design  
**Status:** Proposed product charter; corporate facts require owner approval.  
**Owner:** Product Management / Executive Sponsor  
**Last reviewed:** 2026-12-24

## Product purpose
Airbase Trader Pro is intended to be an open, extensible operating system for quantitative trading research, strategy orchestration, risk-controlled execution and continuous operational analysis. Its purpose is not simply to submit orders; it coordinates the full lifecycle from market observation and opportunity evaluation through authorization, execution, active management, reconciliation and learning.

## Vision
Build a trusted, extensible platform that allows quantitative traders and engineering teams to integrate models and strategies with reliable market-data, simulation, portfolio, risk and execution infrastructure.

## Mission
Advance algorithmic trading through correctness-first engineering, measurable performance, transparent operations, open collaboration and disciplined research-to-production workflows.

## Product principles
1. **One domain model:** shared instrument, order, position, clock and event semantics across research and live.
2. **Research-to-live parity:** same strategy interface and domain transitions; different environment adapters and execution reality.
3. **Risk before speed:** optimize only after correctness; no latency target bypasses authorization.
4. **Broker-neutral core:** venue-specific behavior remains in adapters and capability registries.
5. **Evidence over claims:** performance, reliability, test coverage and certification are reported only with reproducible evidence.
6. **Open development:** transparent contribution, versioned contracts, reviewable ADRs and responsible disclosure.
7. **Operator control:** clear environment/account context, visible uncertainty and safe suspension.
8. **Long-term maintainability:** stable interfaces, migrations, documented trade-offs and backward-compatible evolution.

## Product positioning and scope
The architecture targets multi-asset/multi-venue extensibility. Initial real execution scope is restricted to verified instruments and operations available through the selected Capital.com account and current API. Future asset classes and venues require separate adapters, payoff models, risk validation and acceptance gates.

## Company and team statements
Claims concerning founding date, funding status, legal entity, team composition, years of experience, customer base, open-source commitments and company headquarters are not inferred from technical architecture. They require explicit owner/legal review before publication as corporate facts. Team names and biographies must be confirmed by each individual before public release.

## Claims policy
Do not describe the engine as fastest, nanosecond-accurate, certified, production-grade, supporting every asset class or containing a specific number of tests unless measured and evidenced against a published methodology and exact release. Distinguish timestamp resolution from timing accuracy and internal processing from broker execution latency.

## Success measures
Measure: order-state correctness, reconciliation completeness, risk invariant violations (target zero), event durability, recovery time, data freshness, strategy replay determinism, test reproducibility, tail latency, resource efficiency, operator task success and security remediation. Publish methodology and scope with every metric.