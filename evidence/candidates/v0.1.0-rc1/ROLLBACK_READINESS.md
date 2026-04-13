# Rollback Readiness: v0.1.0-rc1

## Current state

Not verified for promotion in this cycle.

## Evidence

- all four consumer signoff inputs reported `rollback_ready=false`,
- no known-good stable rollback target tag was recorded for this candidate,
- open incident exists: `INCIDENT_2026-04-12_RC1_VALIDATION_BLOCKERS`.

## Required before future promotion

- known-good stable rollback target tag,
- per-consumer rollback readiness confirmations (`rollback_ready=true` where appropriate),
- no unresolved rollback blockers/incidents.
