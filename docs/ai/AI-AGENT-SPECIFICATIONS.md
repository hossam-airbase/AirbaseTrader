# AI Agent Specifications

**Document ID:** AIRBASE-AI-AGENT-001  

**Document ID:** AIRBASE-AI-AGENT-001  
**Version:** 1.1.0-proposed  
**Status:** Normative agent contract; agent inventory is capability-scoped  
**Owner:** AI Platform / Agent Runtime  
**Last reviewed:** 2026-12-24

## 1. Agent manifest

Every agent MUST be registered as an immutable, versioned manifest:

```yaml
agent_id: market-analyst
version: 1.0.0
owner: domain-market-intelligence
purpose: summarize_market_context
artifact_digest: sha256:<digest>
model_profile: reasoning-standard-v3
prompt_bundle: market-analyst-prompts@4
input_schema: MarketContext/v2
output_schema: MarketAssessment/v2
capabilities: [market.read, research.retrieve, assessment.propose]
environment_scopes: [DEMO, LIVE_READ_ONLY] # Airbase-side read scope; not a broker read-only API-key privilege
data_classification_max: CONFIDENTIAL_MINIMIZED
limits:
  max_steps: 8
  max_tool_calls: 6
  max_wall_time_ms: 20000
  max_tokens: 12000
  max_cost_units: 100
  max_concurrency: 4
approval_profile: analyst-reviewed
```

The manifest is illustrative. `LIVE_READ_ONLY` means Airbase-enforced read-only method/path grants. Capital.com does not document a separate read-only API-key privilege class, so the adapter must enforce an allowlist and negative network-call tests. Digests, providers, limits and scopes require environment-specific configuration and approval.

## 2. Standard agent roles

| Agent | Inputs | Output | Permitted capability | Explicit prohibition |
|---|---|---|---|---|
| Market Intelligence | Market events, news, instrument metadata | MarketAssessment | Read and analyze | No order or risk mutation |
| Strategy Research | Historical datasets, strategy artifacts | ResearchHypothesis/ExperimentPlan | Research and backtest request | No live market execution |
| Strategy Assistant | Feature snapshots, strategy state | TradeIntentCandidate | Proposal only | No reservation or OMS call |
| Risk Explainer | RiskDecision, policy version, exposure snapshot | RiskExplanation | Read/explain | Cannot alter limits or approve |
| Position Analyst | Reconciled position, thesis, market context | ManagementProposal | Proposal only | Cannot submit/amend/close |
| Portfolio Analyst | Ledger and portfolio projections | PortfolioAssessment | Read/analyze | Cannot post accounting entries |
| Execution Analyst | Broker-confirmed order/fill evidence | ExecutionAssessment | Read/analyze | Cannot change order state |
| Operations Assistant | Health, incidents, runbooks | OperationsRecommendation | Read and narrowly approved operational request | No account lifecycle or LIVE activation |
| Engineering Agent | Repository, issue and CI context | Patch/PR proposal | Scoped repository work | No secret access or deployment authority |
| Supervisor/Orchestrator | Agent manifests and task status | Delegation plan | Delegate and cancel | No privilege escalation or domain authority |

## 3. Agent lifecycle

REGISTERED → SECURITY_REVIEW → EVALUATED → APPROVED_FOR_SCOPE → ACTIVE → SUSPENDED / QUARANTINED → RETIRED.

Transitions require an authenticated actor, reason, prior/new manifest digest, evaluation evidence and audit record. A new model, prompt, tool, data class, output schema or capability scope creates a new version and triggers impact-based re-evaluation. Rollback restores a previously approved immutable revision; it does not erase prior activity.

## 4. Runtime isolation

Each agent invocation runs with:
- short-lived workload identity;
- immutable manifest and policy snapshot;
- bounded CPU, memory, wall time, tokens, steps and tool calls;
- per-task ephemeral workspace;
- deny-by-default egress;
- no shared writable filesystem between tenants;
- no broker, vault or trading database credentials;
- cancellation and lease expiry;
- output schema validation and content-size limits.

Untrusted strategy code must execute in a separate sandbox from model orchestration. Model tools must never expose arbitrary shell, Python, SQL, browser or network access. Where engineering agents need code execution, use an isolated CI/dev environment with repository-scoped credentials and explicit review gates.

## 5. Delegation contract

Delegation passes a task ID, parent correlation ID, child agent ID/version, minimal context references, deadline, allowed output schema and bounded capability grant. Child agents cannot inherit parent permissions implicitly. Parent cancellation propagates; child output is treated as untrusted and validated. Cycles, excessive fan-out, recursive delegation and unbounded retries are rejected.

## 6. State and continuity

Persist task state, checkpoints and artifact references, not hidden chain-of-thought. Store concise decision summaries, evidence citations, open questions, tool outcomes and next action. Agent memory is separate from authoritative business state. Rehydrate from versioned records; never assume a model session is durable.

## 7. Acceptance tests

- Manifest signature/digest mismatch prevents activation.
- Agent cannot obtain credentials or reach broker network.
- Child agent cannot exceed parent task scope.
- Expired/revoked grant denies in-flight tool call at dispatch.
- Quarantine stops new tasks and safely cancels active inference.
- Resource exhaustion terminates worker without affecting OMS, risk or reconciliation.
- Agent outputs are schema-valid, provenance-linked and non-authoritative.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Clarifies LIVE_READ_ONLY as Airbase-side access scope and prohibits direct position mutation, broker preferences and execution authority. |
