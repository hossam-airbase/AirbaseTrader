# Requirements Traceability Matrix

| Requirement | Owning component | Contract/data | UI | Verification |
|---|---|---|---|---|
| REQ-GOV-001 | Account boundary / IAM | TradingAccountRef | Broker Connections | Account-preservation invariant and API-surface tests |
| REQ-GOV-002, REQ-RSK-001/002 | Risk Authority | RiskDecision, RiskReservation | Risk & Defense | Concurrent reservation and bypass tests |
| REQ-GOV-003 | Broker adapter / Config | Environment-scoped credentials | Broker Connections | Demo/live isolation tests |
| REQ-EXE-002..007 | OMS/EMS/Reconciler | Order, Fill, Reconciliation | Orders / Terminal | Timeout, duplicate, partial-fill and reconciliation tests |
| REQ-MKT-001/002 | Market Data | Quote, Bar, DataQuality | Intelligence / Charts | Sequence, stale and gap tests |
| REQ-FLT-001..004 | Strategy Fleet | StrategyVersion, TradeIntent | Fleet | Sandbox and unauthorized execution tests |
| REQ-ITM-001..006 | ITME/Risk/OMS | ManagementProposal | ITME / Positions | Replay, expiry and authorization tests |
| REQ-AUD-001..004 | Black Box | AuditEvent, checkpoint | Black Box | Tamper detection and reconstruction |
| REQ-AI-001..003 | AI Gateway | ToolGrant, Recommendation | AI & Agents | Permission denial and credential isolation |
| REQ-NOT-001/002 | Notification | NotificationEvent | Notifications | Distinct alert and escalation |
| REQ-ENG-001..007 | Rust Engine / Python Boundary | Model types, clock, event sequence, FFI | Engine Health | Type, clock, FFI, recovery and benchmark tests |
| REQ-REP-001..006 | Replay / Simulation / Catalog | RunManifest, DatasetRevision | Research / Black Box | Seeded digest parity, immutable correction and no-live-route tests |
| REQ-MDL-001..005 | Instrument Catalog / Broker Adapter | InstrumentSpec, CapabilityEvidence | Broker / Charts | Payoff, precision, unsupported-capability tests |
| REQ-DAT-001..004 | Market Data Catalog | DatasetManifest, QualityReport | Intelligence / Research | Golden fixtures, checksum, gap and unit tests |
| REQ-SEC-010..012 | Build / Release Engineering | SBOM, Provenance, Signature | Release status | Pinned build, signature, provenance and immutability tests |
| REQ-QA-010..012 | Quality Engineering | SeedArtifact, BenchmarkReport | CI / System Health | Reproducible failures, fault matrix and benchmark metadata |
| NFR-LAT-001..003 | Risk, OMS, Market Data | Traces/metrics | System Health | Tail-latency benchmarks |
| NFR-DUR-001 / NFR-REC-001 | Outbox, Audit, Reconciler | Event/outbox/position | Black Box / Orders | Crash recovery and reconciliation |

## Change impact procedure
For every change: identify requirement and owner; list producers/consumers and persisted schemas; identify UI and permissions; update ADR/diagrams; update contract/migration tests; update manuals only when deployed behavior changes; record compatibility and rollback; link PR and CI evidence. A requirement without owner and verification path is not implementation-ready.