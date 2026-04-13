# Incident: RC5 News Schema Loader Schema-Name Positional Blocker (2026-04-12)

## Candidate

- `v0.1.0-rc5`

## Summary

RC5 included a narrowly targeted compatibility fix for positional wave-argument calls to `load_json_schema` and refreshed companion validation confirms that seam improved. However, a remaining strict-v1 compatibility seam persists in `py-news-m`:

- `TypeError: load_json_schema() missing 1 required keyword-only argument: 'schema_filename'`

The companion evidence indicates active call shape still uses positional schema-name style (`load_json_schema(schema_name, ...)`) that is not yet accepted.

## Blocking conditions

- `py-news-m` signoff is `block`,
- required consumer validations are not all passing,
- promotion criteria are not met for RC5.

## Containment and safety

- strict common v1 boundary attestations remain true,
- no domain-logic migration or runtime redesign was introduced,
- rollback readiness remains demonstrable for this candidate cycle.

## Next-RC focus

- extend schema-loader compatibility narrowly for positional schema-name call path,
- keep strict common v1 API frozen and avoid speculative API growth,
- rerun `py-news-m` companion validation scope and ingest refreshed signoff.
