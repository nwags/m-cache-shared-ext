# First Real Shared RC Execution (Wave 7.2)

## RC tag selected

- `v0.1.0-rc1`

## Why this tag

- No existing git tags are present in this repo.
- No existing package-side candidate evidence bundles existed before initialization.
- Therefore `v0.1.0-rc1` is the first clean real shared RC tag.

## Execution runbook

1. Confirm strict common v1 API freeze remains in effect.
2. Run package-side tests and store result references in `PACKAGE_TEST_EVIDENCE.md`.
3. Cut `v0.1.0-rc1` tag.
4. Open `evidence/candidates/v0.1.0-rc1/`.
5. Collect companion inputs from four consumer repos:
   - `py-earnings-calls-m` (pilot transcript write-path safety)
   - `py-news-m` (pilot article workflows)
   - `py-fed-m` (non-pilot applicability safety)
   - `py-sec-edgar-m` (non-pilot/no-dual-authority safety)
6. Ingest structured inputs into per-repo consumer folders and update ingestion log.
7. Produce `CONSUMER_SIGNOFF_SUMMARY.json`.
8. Record decision in `DECISION.json` and `DECISION.md`.
9. If rejected, record incident and rollback references.
10. If promoted, cut stable tag and update changelog.
