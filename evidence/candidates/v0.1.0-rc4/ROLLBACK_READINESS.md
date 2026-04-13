# Rollback Readiness: v0.1.0-rc4

## Current state

Rollback readiness is verified for RC4, but promotion is blocked by an open incident.

## Evidence

- all ingested companion inputs report `rollback_ready=true`,
- rollback target recorded as `v0.1.0-rc3`,
- fallback facade assumptions remain preserved,
- open incident exists: `INCIDENT_2026-04-12_RC4_NEWS_SCHEMA_LOADER_POSITIONAL_CALL_BLOCKER`.

## Implication

Rollback readiness is not the gating failure for RC4. Promotion remains blocked by unresolved consumer-validation incident status.
