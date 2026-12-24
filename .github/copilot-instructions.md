# AI Contributor Instructions — Airbase Trader Pro

Before editing, read:
1. /agent.md
2. /README.md
3. /docs/README.md
4. /docs/PROJECT-COMPLETENESS-REVIEW.md
5. /docs/requirements/SRS.md
6. /docs/architecture/SAD.md
7. /docs/architecture/DOMAIN-MODEL.md
8. /docs/architecture/ADRs.md
9. /docs/governance/TRACEABILITY.md
10. Relevant interface, trading, security, operations and roadmap documents.

## Non-negotiable invariants
- Never disable, delete, close or deactivate the operator's Capital.com demo or live accounts.
- Never give strategy workers or AI agents broker credentials or direct broker execution access.
- Every exposure-increasing action must pass deterministic central risk authorization and atomic reservation.
- Never blindly retry an order submission with an unknown outcome; reconcile first.
- Demo and live environments remain isolated and explicitly identified.
- Never commit credentials, tokens, personal account data or real trading exports.
- Do not claim implementation, test or production status without evidence tied to an exact commit.

## Engineering workflow
- Identify requirement IDs and owning bounded context.
- Preserve existing behavior unless an explicit migration is designed.
- Update API/event/database contracts, ADRs, C4, traceability and tests together when affected.
- Use decimal arithmetic for money, prices, quantities and contract calculations.
- Make state transitions explicit, idempotent and auditable.
- Test timeouts, duplicates, partial fills, disconnects and reconciliation.
- Treat broker documentation as authoritative; mark unverified behavior VERIFY_AGAINST_BROKER_SPEC.
- Use scoped branches and reviewable PRs; do not rewrite project history.

AI-generated code is a proposal subject to the same test, security, license and review standards as human-authored code. These instructions do not grant permission to deploy or activate live trading.
