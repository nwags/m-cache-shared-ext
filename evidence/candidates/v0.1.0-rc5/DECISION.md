# Decision Record: v0.1.0-rc5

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

`v0.1.0-rc5` is rejected for promotion.

## Rejection basis (criteria-applied)

- `py-news-m` companion validation remains blocking in RC5,
- `project_root`, `wave_version`, and positional-wave compatibility seams are resolved, but refreshed blocker signature is now `TypeError: load_json_schema() missing 1 required keyword-only argument: 'schema_filename'`,
- blocking incident recorded in `INCIDENT_2026-04-12_RC5_NEWS_SCHEMA_LOADER_SCHEMA_NAME_POSITIONAL_BLOCKER.md`.

## Next-step path

- add strict-v1-compatible support for positional schema-name `load_json_schema(<schema_name>, ...)` call shape used by `py-news-m` while keeping public API frozen,
- rerun `py-news-m` targeted shim + augmentation contract + CLI/shared tests,
- reopen next candidate after blocker-closure evidence is ingested.
