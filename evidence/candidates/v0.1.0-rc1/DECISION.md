# Decision Record: v0.1.0-rc1

## Current state

- Decision status: `rejected`
- Authority role: `Release Manager`

## Promotion checklist

- package-side tests pass: false
- required consumer validations pass: false
- required signoffs present: true
- evidence bundle complete: true
- no unresolved blocking incident: false

## Boundary attestations

- strict common v1 API unchanged: true
- pilot vs non-pilot behavior preserved: true
- consumer applicability/authority boundaries preserved: true

## Outcome

`v0.1.0-rc1` is rejected for promotion in the first real shared RC cycle.

## Rejection basis (criteria-applied)

- package-side validation failed (`pytest -q` produced no passing test run),
- required consumer repos reported blocking signoff inputs,
- rollback readiness was not demonstrated,
- blocking incident recorded in `INCIDENT_2026-04-12_RC1_VALIDATION_BLOCKERS.md`.
