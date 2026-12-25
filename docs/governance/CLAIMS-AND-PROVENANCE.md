# Engineering Claims, Provenance and Product Identity Policy

**Document ID:** AIR-GOV-CLAIMS-001  
**Version:** 1.2.0-proposed  
**Status:** Proposed governance control  
**Owner:** Engineering Governance / Legal Review  
**Last reviewed:** 2026-12-24

## 1. Purpose

Prevent third-party product descriptions, biographies, company claims, performance statements and certification language from being accidentally represented as verified facts about Airbase Trader Pro.

## 2. Supplied material disposition

The recent product/engineering narrative includes detailed language and architecture descriptions that closely match publicly available NautilusTrader materials: Rust-native core, Python control plane, single event-driven architecture for research/backtest/live, deterministic replay, kernel/message bus/cache, asset-class list, and quality/certification descriptions. Treat those passages as third-party benchmark material pending source-level attribution and independent rewriting. The component source-level attribution pass is now recorded in [AIR-NT-RE-002](../research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md) against v2.0.0rc11; this does not establish that Airbase has implemented, adopted or independently benchmarked those capabilities.

The following statements are **not verified Airbase facts** and must not be placed on Airbase public pages, investor material, release notes or technical documentation as factual claims without evidence:
- founded in 2025; self-funded; no external investors;
- company legal status, team size, named employee roles or biographies;
- global-standard ambitions represented as achieved market position;
- fastest or most reliable engine;
- nanosecond-accurate processing or execution;
- exact automated test counts, soak duration or certification;
- support for every asset category or venue;
- production-grade status or proven live performance.

## 3. Evidence required for claims

| Claim class | Required evidence |
|---|---|
| Company history/funding/legal identity | owner-supplied records and legal approval |
| Team/biographies | individual consent and verified role/experience |
| Open-source status | published repository license and governance policy |
| Supported asset/instrument | instrument and account capability evidence, broker API version, demo test |
| Performance/latency | reproducible benchmark, hardware, workload, sample size and p50/p95/p99/max |
| Reliability/availability | defined SLI/SLO, measurement window, incident data |
| Test count/coverage | reproducible CI report, exact commit and counting methodology |
| Certification | named standard, scope, independent evidence and exact immutable release |
| Production readiness | completed release gates, operations evidence, security review and explicit authorization |

## 4. Language rules

Use “designed to”, “proposed”, “candidate”, or “target” for unimplemented capabilities. Use “implemented” only with merged code. Use “tested” only with test evidence on a named commit. Use “verified” only with reproducible evidence. Use “production-approved” only after all required gates and sign-offs.

Do not use “nanosecond trading” to describe timestamps represented in nanoseconds. Distinguish timestamp resolution, clock accuracy, internal processing latency and broker round-trip/execution latency.

## 5. Third-party engineering research

Architecture diagrams, API concepts and implementation descriptions must be independently authored and attributed. Do not reproduce third-party documentation or copy code. Any code reuse requires exact commit pinning, license compatibility review, attribution/notices, dependency/SBOM review and security approval. GPL/LGPL obligations require legal review before distribution.

## 6. Approval

Product owner and legal reviewer must approve public company identity, named personnel, funding and compliance claims. Engineering owner approves technical claims only when source and measurement evidence are attached.
