# Incident: RC4 News Schema Loader Positional-Call Blocker (2026-04-12)

## Candidate

- `v0.1.0-rc4`

## Summary

RC4 included a narrowly targeted compatibility fix for `load_json_schema(..., wave_version=...)` and refreshed companion validation confirms that blocker is resolved. However, a remaining strict-v1 compatibility seam persists in `py-news-m`:

- `TypeError: load_json_schema() takes 0 positional arguments but 1 positional argument (and 2 keyword-only arguments) were given`

## Blocking conditions

- `py-news-m` signoff is `block`,
- required consumer validations are not all passing,
- promotion criteria are not met for RC4.

## Containment and safety

- strict common v1 boundary attestations remain true,
- no domain-logic migration or runtime redesign was introduced,
- rollback readiness remains demonstrable for this candidate cycle.

## Next-RC focus

- extend schema-loader compatibility narrowly for the positional wave argument call shape,
- keep strict common v1 API frozen and avoid speculative API growth,
- rerun `py-news-m` companion validation scope and ingest refreshed signoff.
