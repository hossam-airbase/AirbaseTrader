# Deployment, Migration and Rollback Procedures
**ID:** AIR-OPS-DEPLOY-005 | **Version:** 1.0.0-proposed | **Status:** Proposed; bind commands to deployment platform

## Principles and stages
Promote immutable artifacts by digest through isolated environments; build once and promote same artifact with environment-scoped configuration. No secrets in Git/images, no environment fallback. Deployment never activates LIVE or changes broker-account lifecycle/configuration. Airbase permission is a separate control plane.

Pipeline: PR gates (review, lint/type, unit/property/contract, schema/migration, docs, secret/SAST/SCA/license, SBOM/build); main integration; staging config/identity/network/migration checks; DEMO read-only account identity/market/reconciliation validation; separately approved DEMO execution; production candidate with independent security/risk/operations/legal/broker evidence; LIVE only by separate explicit operator action after all release gates. CI, AI and deployment automation cannot activate LIVE.

## Pre-deployment checklist
Exact commit/artifact digest, SBOM/provenance/signature; reviewed change/ADR/owner; CI and reviews; API/event/schema compatibility; tested migration and verified restore point; environment-scoped secret references; network isolation; dashboards/alerts/on-call/runbooks; deployment window/commander/stop criteria; authorization bound to artifact/config/environment.

## Rollout and migration
Use canary/blue-green for stateless services. Stateful services use expand-migrate-contract: additive schema, dual-compatible readers/writers, idempotent backfill, verify, then remove old schema in a later release. Feature flags default off and are not authorization. Never run competing dispatchers for one account without fencing/single-writer guarantee.

Stop rollout on readiness failure, approved error/latency budget breach, queue growth, reconciliation drift, risk invariant failure, audit gap, stale market data, environment mismatch or unexplained UNKNOWN growth. Automated rollback never issues broker cancel/close/account operations.

## Rollback decision
Stateless defect: route to last verified artifact if schema-compatible. Additive schema: retain schema and rollback app only if compatible. Destructive migration: no blind reverse; use tested compensation/forward-fix. Financial uncertainty: suspend Airbase new exposure and reconcile. Secret/config issue: restore prior versioned reference under approval and verify account identity. Broker behavior change: disable affected Airbase capability and remain read-only; never modify broker account.

## Post-deploy verification
Verify artifact/config digest, readiness, authorization denials, account/environment identity, market freshness, queue lag, risk/reservations, OMS UNKNOWN, broker reconciliation, audit checkpoints, notifications and UI state. Compare SLIs and observe approved window.

## Rollback drills
Test deployment, migration, bad config, secret rotation, canary regression and partial-region failure. Evidence: timeline, artifact digests, commands, schema compatibility, state reconciliation, measured recovery and approvers. Rollback is incomplete until financial state and audit evidence are verified.
