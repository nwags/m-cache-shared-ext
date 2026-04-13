# Rollback Readiness: v0.1.0-rc3

## Current state

Rollback readiness is verified for RC3, but promotion is blocked by an open incident.

## Evidence

- all ingested companion inputs report `rollback_ready=true`,
- rollback target recorded as `v0.1.0-rc2`,
- fallback facade assumptions remain preserved,
- open incident exists: `INCIDENT_2026-04-12_RC3_NEWS_SCHEMA_LOADER_WAVE_VERSION_BLOCKER`.

## Implication

Rollback readiness is no longer the gating failure for RC3. Promotion remains blocked solely by unresolved consumer-validation incident status.
