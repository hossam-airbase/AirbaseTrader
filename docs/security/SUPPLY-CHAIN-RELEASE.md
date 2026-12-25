# Supply-Chain Security, CI/CD and Release Assurance

**Document ID:** AIR-SEC-SUPPLY-001  
**Version:** 1.2.0-detailed-design
**Status:** Proposed controls; certification not yet achieved.  
**Owner:** Security Engineering / Release Engineering  
**Last reviewed:** 2026-12-24

## Build integrity
- Pin Rust toolchain, Cargo.lock, Python lockfile, Node lockfile, container base image digests and build actions to reviewed versions/SHAs.
- Use reproducible build checks where toolchain supports; record unavoidable nondeterminism.
- Generate SBOM for binaries, wheels and containers.
- Scan dependencies, licenses, known vulnerabilities, secrets and generated artifacts.
- Sign release artifacts and provenance; verify signatures after publishing.
- Keep build credentials short-lived and least-privilege; isolate release signing from ordinary CI.
- Preserve build logs, source commit, toolchain, dependency manifest and artifact digest.

## Pipeline
PR: formatting, lint, type checks, unit/property/contract tests, docs/link checks, secret scan, dependency/license scan, SAST and build.  
Main: repeat required checks, produce non-production artifacts, attest provenance and publish to development channel.  
Release candidate: full integration, deterministic simulation, fault injection, performance comparison, SBOM, security review and restore/replay drill.  
Release: immutable tag, signed artifacts, provenance verification, release notes, migration/runbook and post-publish digest verification.

## Unsafe Rust and FFI
Use forbid-unsafe-code by default where possible. Unsafe blocks require localized safety comments, review ownership and Miri coverage when applicable. FFI boundary fuzzing, memory leak tests and panic/exception containment are mandatory. Miri detects classes of undefined behavior; it is not proof of safety.

## Release assurance levels
- **Development:** internal CI passed; not production-approved.
- **Verified:** pinned artifact, required test suite, SBOM and provenance validated.
- **Certified:** release-specific criteria approved by maintainers, security reviewer and SRE; evidence bundle attached.
- **Production-approved:** certified artifact plus broker/account/legal/risk/operations approval for the specific deployment.

A badge is an attestation about an exact immutable release, not a marketing label or separate binary. Never claim a test count, 24-hour soak, SLSA level, Sigstore signing, SBOM completeness or certification until pipeline evidence exists.

## Incident response
Publish security contact and responsible disclosure process. Define severity, acknowledgement, triage, remediation, disclosure and affected-release matrix. Revoke compromised build credentials, rotate secrets, rebuild from trusted commit, verify artifacts and notify users. Do not publish sensitive exploit details before coordinated remediation.

## Acceptance
Secret scan catches test fixtures; pinned dependency audit; provenance subject matches release artifact; signature verifies; SBOM generated; release cannot be overwritten; rollback and key-rotation drill; vulnerability remediation SLA defined and measured.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.2.0-detailed-design | 2026-12-24 | Adds release/security owner and review metadata. |
