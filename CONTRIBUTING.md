# Contributing

Welcome. This public engineering project welcomes developers, researchers and domain experts.

## Foundation phase
Contributors may propose architecture, documentation, code, tests, research and design. No branch protection or special contributor restrictions are currently imposed. Use issues and pull requests to preserve continuity and review rationale.

## Before changing code
Read README, SRS, SAD, ADRs and traceability. Search existing issues/PRs. Identify requirement IDs and bounded context. Architectural changes require ADR. API/event/schema changes require compatibility and migration notes.

## Engineering rules
- Never commit API keys, broker tokens, account identifiers, personal data or real trading exports.
- Use synthetic fixtures.
- Never add code that disables/deletes/deactivates broker accounts.
- Strategies and AI receive no raw broker credentials or direct execution access.
- All exposure-increasing actions pass deterministic risk.
- Never blindly retry uncertain broker submissions.
- Distinguish design, implementation, test and production status.
- Add unit, contract and failure-mode tests for financial state changes.

## Pull request checklist
- [ ] Requirement IDs and scope identified.
- [ ] Tests added/updated and run.
- [ ] Security and failure modes considered.
- [ ] API/event/database compatibility assessed.
- [ ] Docs, diagrams and traceability updated.
- [ ] No credentials or sensitive data.
- [ ] CI evidence references exact tested commit.

AI-assisted contributions are welcome and subject to the same review, tests, license, security and financial invariants as human-authored changes. AI may not bypass risk controls or live release approval.

No license has yet been selected; do not assume unrestricted reuse.
