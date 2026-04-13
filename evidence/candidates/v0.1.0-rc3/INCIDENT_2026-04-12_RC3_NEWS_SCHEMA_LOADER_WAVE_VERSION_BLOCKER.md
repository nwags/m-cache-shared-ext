# Incident: RC3 News Schema Loader `wave_version` Blocker (2026-04-12)

## Candidate

- `v0.1.0-rc3`

## Summary

RC3 included a narrowly targeted compatibility fix for `load_json_schema(..., project_root=...)` and resolved that prior signature issue for `py-news-m`, but refreshed companion validation exposed a remaining strict-v1 compatibility seam:

- `TypeError: load_json_schema() got an unexpected keyword argument 'wave_version'`

## Blocking conditions

- `py-news-m` signoff is `block`,
- required consumer validations are not all passing,
- promotion criteria are not met for RC3.

## Containment and safety

- strict common v1 boundary attestations remain true,
- no domain-logic migration or runtime redesign was introduced,
- rollback readiness remains demonstrable for this candidate cycle.

## Next-RC focus

- extend schema-loader compatibility narrowly for `wave_version` keyword path,
- keep strict common v1 API frozen and avoid speculative API growth,
- rerun `py-news-m` companion validation scope and ingest refreshed signoff.
