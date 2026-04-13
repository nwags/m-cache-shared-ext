# AGENTS.md

## Mission

Build and maintain `m-cache-shared-ext` as the canonical external shared package for the strict common v1 subset used by:

- `py-sec-edgar-m`,
- `py-earnings-calls-m`,
- `py-fed-m`,
- `py-news-m`.

The package and repo must prioritize:

1. correctness and repeatability,
2. explicit public API boundaries,
3. stable shared models/helpers for the proven common subset only,
4. safe release-management and rollback,
5. reproducible local development,
6. operator and maintainer clarity over hidden automation.

This repo is **not** an application repo.
It is the package-side source of truth for the shared, externalized subset that the four consumer repos validate and consume.

## Non-negotiables

- Do **not** broaden the public API casually.
- Do **not** move domain-specific logic from consumer repos into this package by default.
- Do **not** collapse pilot and non-pilot runtime behavior into one shared behavior model.
- Do **not** make this repo the authority for SEC-specific, earnings-specific, fed-specific, or news-specific storage/execution logic.
- Do **not** remove consumer-repo facade/fallback layers from this repo’s planning or implementation scope unless an explicit later wave says so.
- Do **not** mix public API policy with undocumented internal helper drift.
- Do **not** treat consumer-repo participation as package-governance ownership.
- Prefer typed, testable, single-purpose modules over hidden global state.
- Prefer explicit release artifacts, evidence bundles, and decision records over informal release coordination.

## Source of truth hierarchy

If there is conflict, use this order:

1. `docs/standardization/m_cache_reference_pack_v7_2/`
2. package tests
3. earlier wave reference packs under `docs/standardization/`
4. convenience scaffolding or placeholders

## Required architectural direction

This repo should center on:

1. the strict common v1 public API boundary,
2. canonical shared package modules,
3. package-side RC/stable release workflow,
4. evidence bundle and signoff-ingestion structure,
5. promotion / rejection / rollback records,
6. compatibility and release-management policy.

## Repo posture

This project should remain:

- package-first,
- release-artifact-oriented,
- conservative about public API growth,
- explicit about compatibility,
- explicit about rollback,
- downstream-consumer-aware.

## Model boundaries

### This repo should do

- own the canonical shared package for the proven common subset,
- define and publish the supported public API boundary,
- maintain shared models, enums, validators, packers, schema loaders, and CLI helpers that are truly common,
- produce release artifacts, changelog notes, compatibility notes, and decision records,
- coordinate the first real shared RC/stable lifecycle.

### This repo should not try to do first

- absorb domain-specific orchestration from consumer repos,
- become the authority for app-specific storage layouts,
- replace consumer-repo local safety facades,
- broaden the public API because it seems convenient,
- run cleanup/removal waves for the consumer repos,
- merge the four application repos.

## Expected repo capabilities

- build and publish the external shared package,
- maintain the frozen strict common v1 API,
- cut RCs and stable releases,
- open and maintain central evidence bundles for release candidates,
- ingest consumer-repo validation/signoff evidence,
- record promotion, rejection, rollback, and incident outcomes,
- hand off to the comprehensive cross-application user-testing program once the first real shared RC cycle is operational.

## Delivery standard

Every meaningful change should include:

- code,
- tests,
- doc updates,
- release/compatibility notes when package behavior or release policy changes,
- update to evidence or decision artifacts when release execution changes.
