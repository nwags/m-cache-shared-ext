# Rollback Readiness: v0.1.0-rc8

## Current state

Rollback readiness is verified for RC8, but promotion is blocked by an open incident.

## Evidence

- all ingested companion inputs report `rollback_ready=true`,
- rollback target recorded as `v0.1.0-rc7`,
- fallback facade assumptions remain preserved,
- open incident exists: `INCIDENT_2026-04-13_RC8_NEWS_SHIM_MODE_VALIDATION_BLOCKER`.

## Implication

Rollback readiness is not the gating failure for RC8. Promotion remains blocked by unresolved consumer-validation incident status.
