# Security, Quality and Operations Reference-Engine Review

**ID:** AIR-RESEARCH-SECOPS-001  
**Review date:** 2026-12-24  
**Status:** Source-level screening; no dependency adoption and no certification

## 1. Decision

NautilusTrader, LEAN, Freqtrade and Hummingbot remain reference implementations, not runtime dependencies. Airbase's security, QA, deployment and recovery requirements exceed any single component inspected. Adopt patterns only through an ADR after pinned-source review, license assessment, SBOM, vulnerability review, focused tests and operational benchmarking.

## 2. Reproducible pins and observed evidence

| Project | Commit | Inspected source/test evidence | License screening | Assessment |
|---|---|---|---|---|
| NautilusTrader | 3bc9d273aa472d18c5b5a9a5ddc0c604e56a234c | crates/common/src/msgbus/core.rs; typed and Any-based routing; source comments identify separate routing paths and API mismatch risk | LGPL-3.0 per pinned source header/repository license | Useful typed event contracts; not a security boundary, durable store or recovery service. Dynamic routing requires runtime validation. |
| LEAN | 41a14bf0c535525f235b53c3b2677e5e0c04f31d | Common/Notifications/NotificationManager.cs and corresponding tests inspected in notification review; manager distinguishes live/non-live behavior and queues notification objects | Apache-2.0 per repository license | Useful environment-aware feature gating and injectable notification boundary; not complete authorization, secrets, incident response or durable delivery. |
| Freqtrade | 98b7264b67284b0d5b50d6886e88d46528e5be31 | freqtrade/configuration/configuration.py; freqtrade/rpc/rpc_manager.py; tests/rpc/test_rpc_manager.py inspected in notification review. RPC manager has per-provider worker queues; queue construction is unbounded in inspected source. | GPL-3.0-only declared in package metadata/repository | Useful configuration composition and provider isolation patterns; unbounded queues and copyleft make direct adoption unattractive without controls/legal review. |
| Hummingbot | 3351adad0a09f6a57a202219d3e52fe794672421 | hummingbot/client/config/config_helpers.py; hummingbot/core/utils/async_utils.py; PubSub, event and recorder sources/tests inspected in notification review | Apache-2.0 per repository license | Pydantic/SecretStr configuration types and async exception wrappers are useful patterns; exception logging alone is not recovery, and async task ownership/cancellation needs explicit lifecycle tests. |

The source links use immutable commit identifiers. Examples:
- [NautilusTrader message bus](https://github.com/nautechsystems/nautilus_trader/blob/3bc9d273aa472d18c5b5a9a5ddc0c604e56a234c/crates/common/src/msgbus/core.rs)
- [Freqtrade configuration](https://github.com/freqtrade/freqtrade/blob/98b7264b67284b0d5b50d6886e88d46528e5be31/freqtrade/configuration/configuration.py)
- [Freqtrade RPC manager](https://github.com/freqtrade/freqtrade/blob/98b7264b67284b0d5b50d6886e88d46528e5be31/freqtrade/rpc/rpc_manager.py)
- [Hummingbot configuration helpers](https://github.com/hummingbot/hummingbot/blob/3351adad0a09f6a57a202219d3e52fe794672421/hummingbot/client/config/config_helpers.py)
- [Hummingbot async utilities](https://github.com/hummingbot/hummingbot/blob/3351adad0a09f6a57a202219d3e52fe794672421/hummingbot/core/utils/async_utils.py)

## 3. Architectural fit and trade-offs

### NautilusTrader
Typed routing is a useful model for compile-time event contracts and explicit hot-path schemas. Typed and Any-based paths are distinct, so adapters must validate message type and subscription symmetry. In-process routing is not a durable queue, IAM policy engine, audit ledger or cross-process recovery mechanism. LGPL-3.0 obligations require legal review before code reuse or linking.

### LEAN
The notification manager demonstrates environment-aware behavior and queue abstraction, with tests for live/non-live semantics. A boolean enqueue result is not provider delivery or human receipt. In-memory queueing does not establish durable retry, per-resource authorization, secret lifecycle or disaster recovery. Apache-2.0 requires preservation of notices and transitive license review.

### Freqtrade
Configuration composition and per-provider worker isolation are useful patterns. The inspected per-provider Queue is unbounded, so Airbase must implement bounded queues, admission control, backpressure, DLQ, persistent delivery attempts and circuit breakers. Dedicated threads increase resource/lifecycle complexity. GPL-3.0-only is a significant constraint for code reuse/linking in a proprietary platform; legal review is mandatory.

### Hummingbot
Typed event objects, configuration validation and async task wrappers offer useful implementation ideas. SecretStr-like types reduce accidental display but do not replace vault storage, redaction or workload ACLs. Async exception logging does not prove retry, supervision or restart recovery. Cython/native components increase build/debug complexity; Apache-2.0 obligations and transitive licenses still require review.

## 4. Airbase decisions

1. Keep broker credentials adapter-only; strategy/AI/frontend/analytics have no broker egress.
2. Use typed, versioned canonical contracts and validate all dynamic/plugin boundaries.
3. Keep durable transactional outbox/inbox and append-only evidence as system of record; never rely on in-memory queues for financial or incident truth.
4. Bound every queue, retry, concurrency, payload and timeout; expose backpressure and dead-letter metrics.
5. Use external RBAC/ABAC authorization at each service boundary; no engine's internal mode flag is a substitute.
6. Treat UNKNOWN as unresolved; reconciliation precedes retry or exposure resumption.
7. Require signed artifact provenance, SBOM, dependency/license/security scans and restore evidence.
8. Benchmark candidate components under Airbase workloads; do not adopt based on source comments or upstream performance claims.
9. Preserve the DEMO/LIVE account lifecycle invariant; Airbase suspension is independent of broker account existence/configuration.
10. No candidate dependency or source code is approved by this review.

## 5. Evidence limitations

This is source inspection at the listed immutable commits, not a full security audit. Some LEAN paths could not be independently re-fetched at the selected commit in this pass; earlier notification review records its notification manager/test inspection. No upstream suite was executed, no SBOM or CVE scan generated, no penetration test, no performance benchmark, and no legal opinion performed. License labels are repository-level screening, not file-by-file SPDX clearance.

Before adoption, repeat review against exact release; inspect all relevant files and tests; generate SPDX/CycloneDX SBOM and transitive license inventory; inspect advisories and maintenance; run upstream and Airbase contract/fault tests; benchmark throughput/latency/resource use; test crash/restart/rotation/rollback; obtain security, architecture and legal approval through ADR.

## 6. Traceability

Supports security requirements SEC-001–018, operational/QA requirements OPSQA-001–018 and release epic E26. It is reference evidence only and does not establish implementation, test pass, certification or production readiness.
