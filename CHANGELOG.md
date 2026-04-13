# Changelog

## Unreleased

- Added Wave 7.2 package-side governance and release workflow documents.
- Added machine-readable decision-critical evidence bundle structure.
- Initialized first real shared RC candidate bundle for `v0.1.0-rc1`.
- Added explicit Wave 7.2 user-testing handoff artifact.
- Added strict common v1 external augmentation surface modules under `m_cache_shared_ext.augmentation`.
- Added minimal package-side validation tests so `pytest -q` executes real checks.
- Opened remediation candidate bundle for `v0.1.0-rc2`.
- Added strict-v1 compatibility handling for `load_json_schema(..., project_root=...)` used by `py-news-m`.
- Prepared next candidate label/bundle artifacts for `v0.1.0-rc3`.
- Refreshed RC3 package-side decision flow with companion evidence ingestion and recorded RC3 rejection due remaining `py-news-m` `wave_version` compatibility blocker.
- Added strict-v1 compatibility handling for `load_json_schema(..., wave_version=...)` while preserving `project_root` path behavior.
- Prepared next candidate label/bundle artifacts for `v0.1.0-rc4`.
- Refreshed RC4 package-side decision flow with companion evidence ingestion and recorded RC4 rejection due remaining `py-news-m` positional `load_json_schema` call-shape compatibility blocker.
- Added strict-v1 compatibility handling for positional wave-argument `load_json_schema(...)` calls while preserving `project_root` and `wave_version` behavior.
- Prepared next candidate label/bundle artifacts for `v0.1.0-rc5`.
- Refreshed RC5 package-side decision flow with companion evidence ingestion and recorded RC5 rejection due remaining `py-news-m` positional schema-name `load_json_schema` call-shape compatibility blocker.
- Completed strict-v1 schema-loader compatibility for positional schema-name `load_json_schema(...)` calls while preserving `project_root`, `wave`, and `wave_version` behavior.
- Prepared next candidate label/bundle artifacts for `v0.1.0-rc6`.
- Refreshed RC6 package-side decision flow with companion evidence ingestion and recorded RC6 rejection due remaining `py-news-m` `v`-prefixed `wave_version` normalization compatibility blocker.
- Completed strict-v1 schema-loader compatibility for `v`-prefixed wave-version normalization while preserving `project_root`, `wave`, `wave_version`, and positional schema-name behavior.
- Prepared next candidate label/bundle artifacts for `v0.1.0-rc7`.
- Completed strict-v1 compatibility for positional `pack_run_status_view`/`pack_events_view` call forms and submission-schema fallback signaling to preserve expected CLI schema-validation failure semantics.
- Prepared next candidate label/bundle artifacts for `v0.1.0-rc8`.
- Refreshed RC8 package-side decision flow with companion evidence ingestion and recorded RC8 rejection due remaining `py-news-m` shim-mode validation blocker.
- Refreshed RC9 package-side decision flow with companion evidence ingestion and recorded RC9 promotion.
