# Signoff Ingestion Log: v0.1.0-rc4

## Ingestion execution date

- `2026-04-12` (UTC)

## Canonical per-repo consumer input paths (contract)

- `evidence/candidates/v0.1.0-rc4/consumer/py-earnings-calls-m/SIGNOFF.json`
- `evidence/candidates/v0.1.0-rc4/consumer/py-news-m/SIGNOFF.json`
- `evidence/candidates/v0.1.0-rc4/consumer/py-fed-m/SIGNOFF.json`
- `evidence/candidates/v0.1.0-rc4/consumer/py-sec-edgar-m/SIGNOFF.json`

## Ingestion notes

- `py-news-m` RC4 signoff was ingested directly from refreshed companion evidence.
- `py-sec-edgar-m`, `py-earnings-calls-m`, and `py-fed-m` were refreshed using lightweight RC4 compatibility carry-forward from their previously green companion signoffs, with explicit attestation that RC4 change scope remains limited to news schema-loader compatibility seams and outside their previously passing validation scopes.

| Consumer Repo | Input Received | Signoff State | Blocker | Rollback Ready |
|---|---|---|---|---|
| py-earnings-calls-m | yes | pass | none | true |
| py-news-m | yes | block | B002_VALIDATION_FAILURE; B006_CLI_API_SEMANTIC_DRIFT | true |
| py-fed-m | yes | pass | none | true |
| py-sec-edgar-m | yes | pass | none | true |
