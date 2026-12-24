# AI Contributor Instructions — Airbase Trader Pro

Before editing, read:
1. /README.md
2. /docs/README.md
3. /docs/requirements/SRS.md
4. /docs/architecture/SAD.md
5. /docs/architecture/DOMAIN-MODEL.md
6. /docs/architecture/ADRs.md
7. /docs/governance/TRACEABILITY.md
8. The relevant interface, trading and roadmap documents.

## Non-negotiable invariants
- Never disable, delete, close or deactivate the operator's Capital.com demo or live accounts.
- Never give strategy workers or AI agents broker credentials or direct broker execution access.
- Every exposure-increasing action must pass deterministic central risk authorization and atomic reservation.
- Never blindly retry an order submission with an unknown outcome; reconcile first.
- Demo and live environments must remain isolated and explicitly identified.
- Never commit credentials, tokens, personal account data or real trading exports.
- Do not claim a capability is implemented, tested or production-ready without evidence tied to an exact commit.

## Engineering workflow
- Identify requirement IDs and owning bounded context before implementation.
- Preserve existing behavior unless an explicit migration is designed.
- Update API/event/database contracts, ADRs, C4 views, traceability and tests together when affected.
- Use decimal arithmetic for money, prices, quantities and contract calculations.
- Make state transitions explicit, idempotent and auditable.
- Add failure-mode tests for timeouts, duplicate events, partial fills, disconnects and reconciliation.
- Treat broker documentation as authoritative; mark unverified behavior VERIFY_AGAINST_BROKER_SPEC.
- Prefer small reviewable changes. Do not rewrite or delete project history to simplify a task.

AI-generated code is a proposal subject to the same test, security, license and review standards as human-authored code. These instructions do not grant an agent permission to deploy or activate live trading.
