# Rollback Readiness: v0.1.0-rc6

## Current state

Rollback readiness is verified for RC6, but promotion is blocked by an open incident.

## Evidence

- all ingested companion inputs report `rollback_ready=true`,
- rollback target recorded as `v0.1.0-rc5`,
- fallback facade assumptions remain preserved,
- open incident exists: `INCIDENT_2026-04-12_RC6_NEWS_SCHEMA_LOADER_V_PREFIX_WAVE_VERSION_BLOCKER`.

## Implication

Rollback readiness is not the gating failure for RC6. Promotion remains blocked by unresolved consumer-validation incident status.
