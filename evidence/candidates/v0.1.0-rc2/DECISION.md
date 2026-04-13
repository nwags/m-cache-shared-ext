# Decision Record: v0.1.0-rc2

## Current state

- Decision status: `rejected`
- Authority role: `Release Manager`

## Promotion checklist

- package-side tests pass: true
- required consumer validations pass: false
- required signoffs present: true
- evidence bundle complete: true
- no unresolved blocking incident: false

## Boundary attestations

- strict common v1 API unchanged: true
- pilot vs non-pilot behavior preserved: true
- consumer applicability/authority boundaries preserved: true

## Outcome

`v0.1.0-rc2` is rejected for promotion.

## Rejection basis (criteria-applied)

- required companion validations/signoffs are blocking,
- RC2 pin alignment is not complete across required companions,
- rollback readiness is not verified,
- blocking incident recorded in `INCIDENT_2026-04-12_RC2_COMPANION_BLOCKERS.md`.
