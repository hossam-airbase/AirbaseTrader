## Summary

Describe the change and intended outcome.

## Change impact

- **Change ID:** [stable change or work-package ID]
- **Reason:** [why the change is required]
- **Requirements:** [requirement IDs affected; include N/A rationale]
- **Architecture / diagrams:** [SAD/C4/sequence/state/ERD views affected]
- **Services / APIs / events / schemas:** [owners, contract IDs and versions; producers/consumers]
- **State machines / risk / security:** [transitions, invariants, permissions and threat impact]
- **UI / runbooks / help:** [screens, operator actions, manuals and operational procedures]
- **Tests / evidence:** [test IDs, CI, fixtures, commit and evidence references]
- **Compatibility / rollout / rollback:** [migration, consumer rollout, deprecation and recovery plan]
- **Assumptions / approvals:** [explicit assumptions, broker verification, ADRs and required reviewers]

## Verification

- [ ] Documentation metadata and local links pass.
- [ ] Requirement and contract IDs resolve.
- [ ] API/event/schema/state-machine impacts are reconciled.
- [ ] Relevant tests and negative/failure tests are identified.
- [ ] No undocumented interface or hidden dependency is introduced.
- [ ] Account-preservation and DEMO/LIVE isolation invariants are unchanged.
- [ ] Evidence references exact commit and environment.

## Safety and release boundary

State explicitly whether this change affects trading code, broker configuration, credentials, DEMO/LIVE permissions, account lifecycle or real-capital release authorization. Documentation changes do not authorize LIVE trading.
