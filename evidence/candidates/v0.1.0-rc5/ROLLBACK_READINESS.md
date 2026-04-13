# Rollback Readiness: v0.1.0-rc5

## Current state

Rollback readiness is verified for RC5, but promotion is blocked by an open incident.

## Evidence

- all ingested companion inputs report `rollback_ready=true`,
- rollback target recorded as `v0.1.0-rc4`,
- fallback facade assumptions remain preserved,
- open incident exists: `INCIDENT_2026-04-12_RC5_NEWS_SCHEMA_LOADER_SCHEMA_NAME_POSITIONAL_BLOCKER`.

## Implication

Rollback readiness is not the gating failure for RC5. Promotion remains blocked by unresolved consumer-validation incident status.
