# Decision Record: v0.1.0-rc3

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

`v0.1.0-rc3` is rejected for promotion.

## Rejection basis (criteria-applied)

- `py-news-m` companion validation remains blocking in RC3,
- refreshed blocker signature is `TypeError: load_json_schema() got an unexpected keyword argument 'wave_version'`,
- blocking incident recorded in `INCIDENT_2026-04-12_RC3_NEWS_SCHEMA_LOADER_WAVE_VERSION_BLOCKER.md`.

## Next-step path

- add strict-v1-compatible support for the `wave_version` call shape in shared schema-loading surface without broadening public API,
- rerun `py-news-m` targeted shim + CLI/shared tests,
- reopen next candidate after blocker closure evidence is ingested.
