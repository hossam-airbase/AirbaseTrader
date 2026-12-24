# Repository and Package Structure

**Document ID:** AIR-ARCH-REPO-001  
**Version:** 1.1.0-detailed-design  
**Status:** Proposed target layout; create packages incrementally behind accepted contracts.

## Target monorepo
    AirbaseTrader/
      apps/
        workstation/              # TypeScript/React operator UI
        api/                       # public API and BFF
        control-plane/             # identity, config, missions and fleet orchestration
      crates/
        airbase-model/             # Rust domain types and validated values
        airbase-core/              # clock, event loop, cache and lifecycle
        airbase-market/            # market normalization and feature primitives
        airbase-risk/              # deterministic policy primitives
        airbase-execution/         # OMS/EMS state machine and execution models
        airbase-sim/               # virtual time, fills and venue simulation
        airbase-adapters/          # broker protocol implementations
        airbase-python/            # Python bindings
      python/
        airbase_sdk/               # public strategy SDK
        research/                  # experiments, notebooks and evaluation
        strategies/                # versioned example strategies
      schemas/
        openapi/
        events/
        protobuf/
        json-schema/
      migrations/
        postgres/
      infrastructure/
        containers/
        local/
        deployment/
        observability/
      tests/
        contract/
        integration/
        acceptance/
        fault-injection/
        performance/
        fixtures/
      docs/
      scripts/
      .github/

## Package dependency rules
- airbase-model has no dependency on transport, broker SDK, database or UI.
- airbase-core depends on model; market/risk/execution/sim depend on model and declared core ports.
- Adapters implement ports; core does not import adapter implementation.
- Python SDK depends only on stable public bindings and schemas.
- Strategy packages depend on SDK, never internal application database or broker packages.
- UI depends on versioned API contracts only.
- Research may consume catalog and simulation interfaces but cannot import live broker credentials or live execution adapters.
- Migrations are owned by the service/module owning the corresponding tables.
- Schema changes update producer, consumer, compatibility tests and documentation together.

## Build strategy
Begin with a Cargo workspace for Rust crates, Python package with pinned build backend and TypeScript workspace for UI. Add workspace tooling only when initial packages exist. Avoid placeholder services and empty microservices. CI runs affected-package checks plus mandatory cross-cutting safety tests.

## Initial implementation order
1. model + schemas + clock abstractions
2. core event loop/cache + deterministic fixtures
3. persistence/outbox + identity/policy
4. risk reservation + intent gateway
5. broker adapter read-only DEMO
6. OMS/EMS + reconciliation
7. simulation + strategy SDK
8. ITME + workstation + analytics

Directory names are proposed; ADR and code review may revise them without changing domain ownership.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0-proposed | 2026-12-24 | Clarifies client-side read-only discovery controls versus broker API-key privileges and preserves the later DEMO/LIVE execution target. |
