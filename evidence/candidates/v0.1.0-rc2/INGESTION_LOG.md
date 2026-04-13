# Signoff Ingestion Log: v0.1.0-rc2

## Ingestion execution date

- `2026-04-12` (UTC)

## Canonical per-repo consumer input paths (contract)

- `evidence/candidates/v0.1.0-rc2/consumer/py-earnings-calls-m/SIGNOFF.json`
- `evidence/candidates/v0.1.0-rc2/consumer/py-news-m/SIGNOFF.json`
- `evidence/candidates/v0.1.0-rc2/consumer/py-fed-m/SIGNOFF.json`
- `evidence/candidates/v0.1.0-rc2/consumer/py-sec-edgar-m/SIGNOFF.json`

| Consumer Repo | Input Received | Signoff State | Blocker | Rollback Ready |
|---|---|---|---|---|
| py-earnings-calls-m | yes | block | B001_PIN_MISMATCH_RC2_NOT_PINNED; B009_VALIDATION_TIMEOUT_FULL_SUITE; B010_RC_INSTALL_STEP_READONLY_FAILURE | false |
| py-news-m | yes | block | B001_PIN_MISMATCH_RC2_NOT_PINNED; B002_VALIDATION_FAILURE_SHIM_EXTERNAL_MODE; B003_FACADE_MODE_REGRESSION_LOCAL_MODE; B002_VALIDATION_FAILURE_NEWS_CLI_TARGETED; B009_VALIDATION_TIMEOUT_FULL_SUITE | false |
| py-fed-m | yes | block | B001_PIN_MISMATCH_RC2_NOT_PINNED; B009_VALIDATION_TIMEOUT_TEST_WAVE4_CONTRACTS; B010_RC_INSTALL_STEP_READONLY_FAILURE | false |
| py-sec-edgar-m | yes | block | B001_PIN_MISMATCH_RC2_NOT_PINNED; B002_VALIDATION_FAILURE_EXTERNAL_SHARED_CONTRACT; B010_RC_INSTALL_STEP_READONLY_FAILURE | false |
