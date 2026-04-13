# Decision Record: v0.1.0-rc8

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

`v0.1.0-rc8` is rejected for promotion.

## Rejection basis (criteria-applied)

- `py-news-m` companion validation remains blocking in RC8,
- prior schema-loader, packer positional-call, and CLI schema-validation compatibility seams are resolved in RC8,
- refreshed blocker signature is now in news shim-mode validation scope (`B003_FACADE_MODE_REGRESSION`) alongside overall validation blocker (`B002_VALIDATION_FAILURE`),
- blocking incident recorded in `INCIDENT_2026-04-13_RC8_NEWS_SHIM_MODE_VALIDATION_BLOCKER.md`.

## Next-step path

- apply a narrowly targeted strict-v1-compatible shim/facade-mode compatibility remediation for the remaining `py-news-m` blocker,
- rerun `py-news-m` targeted shim + shared/CLI + augmentation contract validations,
- reopen next candidate after blocker-closure evidence is ingested.
