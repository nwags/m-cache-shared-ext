# Incident Record: RC7 News Packer + CLI Semantic Drift Blocker

- incident id: `INCIDENT_2026-04-13_RC7_NEWS_PACKER_AND_CLI_SEMANTIC_DRIFT_BLOCKER`
- candidate tag: `v0.1.0-rc7`
- opened: `2026-04-13` (UTC)
- source evidence: `/home/nick/Code/py-news-m/evidence/candidates/v0.1.0-rc7/consumer/py-news-m/SIGNOFF.md`

## Summary

`py-news-m` RC7 companion evidence remains in blocking state after schema-loader wave normalization completion. The remaining failures are compatibility seams in augmentation packer call shape and CLI schema-validation error semantics.

## Blocking signatures

- `TypeError: pack_run_status_view() takes 0 positional arguments but 1 was given`
- `TypeError: pack_events_view() takes 0 positional arguments but 1 was given`
- CLI semantic drift: `test_m_cache_aug_submit_run_schema_validation_error` expected non-zero exit code, observed zero.

## Impact

- required consumer validation for `py-news-m` is not passing,
- RC7 promotion prerequisites are not satisfied,
- rollback readiness remains available.

## Immediate containment

- keep RC7 status as rejected,
- preserve strict common v1 API boundary and consumer facade/fallback assumptions,
- open next narrow compatibility pass focused only on remaining blocker signatures.
