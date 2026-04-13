# Decision Record: v0.1.0-rc6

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

`v0.1.0-rc6` is rejected for promotion.

## Rejection basis (criteria-applied)

- `py-news-m` companion validation remains blocking in RC6,
- previously observed signature-level compatibility seams are resolved, but refreshed blocker signature is now `ValueError: invalid literal for int() with base 10: 'v4'` (also observed for `'v3'`) in wave-version normalization,
- blocking incident recorded in `INCIDENT_2026-04-12_RC6_NEWS_SCHEMA_LOADER_V_PREFIX_WAVE_VERSION_BLOCKER.md`.

## Next-step path

- add strict-v1-compatible support for `v`-prefixed wave-version inputs (`v3`, `v4`) in schema-loader normalization without broad API expansion,
- rerun `py-news-m` targeted shim + augmentation contract + CLI/shared tests,
- reopen next candidate after blocker-closure evidence is ingested.
