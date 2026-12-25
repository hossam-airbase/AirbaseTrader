# AI Tool Permission Matrix

**Document ID:** AIRBASE-AI-PERM-001  

**Document ID:** AIRBASE-AI-TOOLS-001  
**Version:** 1.1.0-proposed  
**Status:** Security-critical authorization specification  
**Owner:** Security Engineering / AI Governance  
**Last reviewed:** 2026-12-24

## 1. Enforcement principle

The Tool Gateway is the only route from an agent to tools. Every call is checked server-side against authenticated workload identity, agent manifest, user delegation, environment, resource, action, argument schema, rate budget, expiry and revocation state. Prompt instructions and model-provided tool names are not authorization.

## 2. Capability matrix

| Tool class | Market analyst | Strategy assistant | Risk explainer | Position analyst | Ops assistant | Engineering agent |
|---|---:|---:|---:|---:|---:|---:|
| Read approved market data | Allow | Allow | Scoped | Scoped | Scoped | Deny by default |
| Read strategy metadata | Scoped | Scoped | Scoped | Scoped | Scoped | Scoped |
| Read risk decision explanation | Deny | Scoped | Allow | Scoped | Scoped | Deny |
| Read reconciled positions | Deny | Scoped | Scoped | Allow | Scoped | Deny |
| Retrieve approved documentation | Allow | Allow | Allow | Allow | Allow | Allow |
| Run isolated research/backtest job | Scoped | Scoped | Deny | Deny | Deny | Scoped |
| Submit TradeIntent candidate | Deny | Proposal only | Deny | Deny | Deny | Deny |
| Submit ManagementProposal | Deny | Deny | Deny | Proposal only | Deny | Deny |
| Request reconciliation | Deny | Deny | Deny | Deny | Request only | Deny |
| Pause/quarantine own agent | Deny | Deny | Deny | Deny | Request only | Deny |
| Read secret values | Deny | Deny | Deny | Deny | Deny | Deny |
| Change risk policy/limits | Deny | Deny | Deny | Deny | Deny | Deny |
| Grant/revoke own permissions | Deny | Deny | Deny | Deny | Deny | Deny |
| Direct broker/order API | Deny | Deny | Deny | Deny | Deny | Deny |
| Direct position mutation/close | Deny | Deny | Deny | Deny | Deny | Deny |
| Change broker account preferences/hedging mode/leverage | Deny | Deny | Deny | Deny | Deny | Deny |
| Disable/delete/close broker account | Deny | Deny | Deny | Deny | Deny | Deny |
| Enable LIVE trading | Deny | Deny | Deny | Deny | Deny | Deny |
| Rewrite/delete audit evidence | Deny | Deny | Deny | Deny | Deny | Deny |

Scoped means an independently approved explicit resource/action grant, not inferred permission. ManagementProposal is proposal-only and binds position ID, aggregate version and source watermark; deterministic Risk Authority must approve before OMS/EMS can create any execution command.

## 3. Grant schema

Grant fields: grant_id, principal_id, agent_id/version, delegating_human, environment, resource selectors, action set, argument schema digest, data classification, rate/concurrency/cost budgets, not_before, expires_at, approver, policy version, nonce, status and revocation timestamp. Grants are signed or integrity-protected and stored in authoritative policy service.

## 4. Dispatch algorithm

1. Authenticate workload and bind to registered manifest.
2. Resolve user delegation and policy snapshot.
3. Verify agent/model revision and lifecycle.
4. Match exact tool ID, action, resource, environment and schema.
5. Validate arguments and reject extra/ambiguous fields.
6. Check expiry, nonce, rate, concurrency and cost budgets.
7. Re-check revocation immediately before side effect.
8. Execute through a purpose-built domain API with its own authorization.
9. Record request digest, decision, result digest and correlation IDs.

No arbitrary shell, SQL, Python, browser, filesystem, generic HTTP or broker connector tool is exposed in production. Any engineering sandbox tool requires a separate ephemeral environment and repository-scoped grant.

## 5. Revocation and race behavior

Revocation is monotonic and checked at dispatch. If revocation races with a request, define a linearization point at the final authorization check before the side effect. Calls not yet committed are denied. Already committed domain operations are not erased; they are tracked and compensated only through domain workflows. Revocation never disables the underlying broker account.

## 6. Negative tests

Test privilege escalation, forged agent ID, prompt-injected tool request, argument smuggling, path traversal, SSRF, IDOR, cross-account/environment scope, stale grants, nonce replay, rate exhaustion, concurrent revocation, schema confusion and tool response injection.


## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Adds explicit denial of direct position mutation and broker preference changes; binds ManagementProposal to position version/watermark. |
