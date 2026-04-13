# Rollback Readiness: v0.1.0-rc7

## Current state

Rollback readiness is verified for RC7, but promotion is blocked by an open incident.

## Evidence

- all ingested companion inputs report `rollback_ready=true`,
- rollback target recorded as `v0.1.0-rc6`,
- fallback facade assumptions remain preserved,
- open incident exists: `INCIDENT_2026-04-13_RC7_NEWS_PACKER_AND_CLI_SEMANTIC_DRIFT_BLOCKER`.

## Implication

Rollback readiness is not the gating failure for RC7. Promotion remains blocked by unresolved consumer-validation incident status.
