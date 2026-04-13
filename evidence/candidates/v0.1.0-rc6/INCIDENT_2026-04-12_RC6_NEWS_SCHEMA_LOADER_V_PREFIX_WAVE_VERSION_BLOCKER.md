# Incident: RC6 News Schema Loader `v`-Prefixed Wave-Version Blocker (2026-04-12)

## Candidate

- `v0.1.0-rc6`

## Summary

RC6 included compatibility completion for positional schema-name `load_json_schema` calls. Companion validation confirms prior signature-level blockers (`project_root`, `wave_version` keyword, positional-call shape, missing schema_filename path) are resolved. However, a remaining strict-v1 compatibility seam persists:

- `ValueError: invalid literal for int() with base 10: 'v4'` (and `'v3'`)

The companion evidence indicates residual wave-version normalization mismatch for `v`-prefixed values.

## Blocking conditions

- `py-news-m` signoff is `block`,
- required consumer validations are not all passing,
- promotion criteria are not met for RC6.

## Containment and safety

- strict common v1 boundary attestations remain true,
- no domain-logic migration or runtime redesign was introduced,
- rollback readiness remains demonstrable for this candidate cycle.

## Next-RC focus

- extend schema-loader compatibility narrowly for `v`-prefixed wave-version normalization,
- keep strict common v1 API frozen and avoid speculative API growth,
- rerun `py-news-m` companion validation scope and ingest refreshed signoff.
