# Incident Record: RC8 News Shim-Mode Validation Blocker

- incident id: `INCIDENT_2026-04-13_RC8_NEWS_SHIM_MODE_VALIDATION_BLOCKER`
- candidate tag: `v0.1.0-rc8`
- opened: `2026-04-13` (UTC)
- source evidence: `/home/nick/Code/py-news-m/evidence/candidates/v0.1.0-rc8/consumer/py-news-m/SIGNOFF.md`

## Summary

`py-news-m` RC8 companion evidence remains in blocking state after schema-loader, packer positional-call, and CLI schema-validation compatibility remediations. The remaining blocker is now isolated to shim local-mode validation behavior.

## Blocking signatures

- `B002_VALIDATION_FAILURE`
- `B003_FACADE_MODE_REGRESSION`
- specific failing path: local-mode shim suite includes an external-path assertion while `M_CACHE_SHARED_SOURCE=local` is forced.

## Impact

- required consumer validation for `py-news-m` is not passing,
- RC8 promotion prerequisites are not satisfied,
- rollback readiness remains available.

## Immediate containment

- keep RC8 status as rejected,
- preserve strict common v1 API boundary and consumer facade/fallback assumptions,
- open next narrow compatibility pass focused only on remaining shim-mode blocker.
