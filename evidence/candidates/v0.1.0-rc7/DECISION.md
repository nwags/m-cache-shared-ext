# Decision Record: v0.1.0-rc7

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

`v0.1.0-rc7` is rejected for promotion.

## Rejection basis (criteria-applied)

- `py-news-m` companion validation remains blocking in RC7,
- prior RC6 schema-loader `v`-prefixed wave normalization seam is now resolved,
- refreshed RC7 blockers are outside schema-loader compatibility and currently present as:
  - `TypeError: pack_run_status_view() takes 0 positional arguments but 1 was given`,
  - `TypeError: pack_events_view() takes 0 positional arguments but 1 was given`,
  - CLI schema-validation semantic drift (`test_m_cache_aug_submit_run_schema_validation_error` expects non-zero exit, observed zero),
- blocking incident recorded in `INCIDENT_2026-04-13_RC7_NEWS_PACKER_AND_CLI_SEMANTIC_DRIFT_BLOCKER.md`.

## Next-step path

- apply strict-v1-compatible packer/CLI compatibility remediation for the remaining `py-news-m` blocker set,
- rerun `py-news-m` targeted shim + shared/CLI + augmentation contract tests,
- reopen next candidate after blocker-closure evidence is ingested.
