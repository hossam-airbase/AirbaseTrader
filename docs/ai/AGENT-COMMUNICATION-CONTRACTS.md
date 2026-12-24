# Agent Communication Contracts

**Document ID:** AIRBASE-AI-COMM-001  

**Document ID:** AIRBASE-AI-MSG-001  
**Version:** 1.1.0-proposed  
**Version:** 1.1.0-proposed  
**Status:** Normative messaging contract  
**Owner:** AI Platform / Messaging Engineering  
**Last reviewed:** 2026-12-24

## 1. Communication rules

Agents communicate through the orchestrator and versioned message bus. Direct agent-to-agent network calls are prohibited by default. Messages are data, not instructions with authority. PositionAssessment and ManagementProposal messages carry canonical position ID, aggregate version and source watermark; they cannot mutate position state or authorize execution. All messages are authenticated, authorized, correlated, bounded and schema-validated.

## 2. Envelope

```json
{
  "message_id": "uuid",
  "message_type": "MarketAssessmentRequested",
  "schema_version": "2.0",
  "producer": {"agent_id": "market-analyst", "version": "1.0.0"},
  "consumer": {"agent_id": "strategy-assistant", "version": "2.1.0"},
  "task_id": "uuid",
  "correlation_id": "uuid",
  "causation_id": "uuid",
  "created_at": "2026-12-24T10:00:00Z",
  "expires_at": "2026-12-24T10:00:20Z",
  "environment": "DEMO",
  "scope": {"instrument_id": "canonical-instrument-id"},
  "classification": "INTERNAL",
  "payload_digest": "sha256:<digest>",
  "payload": {}
}
```

## 3. Message families

- Task: TaskRequested, TaskAccepted, TaskProgress, TaskCompleted, TaskFailed, TaskCancelled.
- Evidence: ContextSnapshotReady, EvidenceReference, DataQualityWarning.
- Analysis: MarketAssessment, ResearchHypothesis, RiskExplanation, PositionAssessment.
- Proposal: TradeIntentCandidate, ManagementProposal, OperationsRecommendation.
- Governance: GrantIssued, GrantRevoked, AgentQuarantined, ModelRevisionRevoked.
- Reliability: DeadlineExceeded, RetryScheduled, DeadLettered, ReplayStarted.

No message type named OrderSubmit, BrokerCommand, RiskOverride, LiveEnable or AccountDisable is exposed to agents.

## 4. Delivery and ordering

Delivery is at-least-once. Consumers deduplicate by message_id and idempotency key. Ordering is guaranteed only within a declared aggregate/partition key and sequence; cross-agent global order is not guaranteed. Expired messages are rejected. Replay is marked with replay metadata and cannot invoke external side effects. Poison messages move to a quarantined dead-letter store with restricted access and retention.

## 5. Schema evolution

Use additive-compatible changes within a major version. Breaking changes require a new major schema and explicit consumer compatibility. Unknown fields may be ignored only where schema policy allows; unknown message types are rejected. Contract registry retains schemas and compatibility test results.

## 6. Trust and validation

Validate producer identity against registered agent manifest; consumer subscription against ACL; payload digest; environment/account/instrument scope; classification; expiry; size; and schema. Do not trust payload-provided identity. Resolve authority from authenticated transport metadata and policy store.

## 7. Failure handling

Retry only transient infrastructure failures with bounded exponential backoff and jitter. Never retry policy denials, expired messages or schema failures. A task deadline caps retries. Duplicate and out-of-order delivery must be harmless. Revocation is checked at consumption and tool dispatch, not only at message publication.

## 8. Acceptance tests

Duplicate delivery; replay; out-of-order sequence; expired grant; wrong environment; spoofed producer; schema downgrade; oversized payload; poison message; cancellation propagation; dead-letter access control; and replay-without-side-effects.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Aligns agent messages with canonical position IDs, aggregate versions and source watermarks; proposal messages remain non-authoritative. |
