# Shared User-Testing Matrix (RC9 Baseline)

Baseline: `v0.1.0-rc9` (promoted)

## Matrix categories

1. Environment and Setup Validation
2. Shared Package Pin and Source-Mode Validation
3. Core Operator Workflows Exercised
4. CLI Behavior and Error Semantics
5. API Behavior and Contract Expectations
6. Storage/Lookup/Audit Observations (as applicable)
7. Facade/Fallback Safety and Applicability/Authority Boundaries
8. Defects, Severity, Reproducibility, and Likely Ownership

## Expected evidence inputs by repo

| Repo | Role | Required categories | Evidence outputs |
|---|---|---|---|
| py-sec-edgar-m | non-pilot validator/signoff contributor | 1,2,3,4,5,6,7,8 | `apps/py-sec-edgar-m/USER_TEST_REPORT.md`, `apps/py-sec-edgar-m/USER_TEST_REPORT.json` |
| py-earnings-calls-m | pilot transcript write-path validator | 1,2,3,4,5,6,7,8 | `apps/py-earnings-calls-m/USER_TEST_REPORT.md`, `apps/py-earnings-calls-m/USER_TEST_REPORT.json` |
| py-fed-m | strict applicability validator/signoff contributor | 1,2,3,4,5,6,7,8 | `apps/py-fed-m/USER_TEST_REPORT.md`, `apps/py-fed-m/USER_TEST_REPORT.json` |
| py-news-m | pilot article workflow validator | 1,2,3,4,5,6,7,8 | `apps/py-news-m/USER_TEST_REPORT.md`, `apps/py-news-m/USER_TEST_REPORT.json` |

## Completion rule

The synthesis should be finalized only after all four repo reports are present and machine-readable summaries are marked complete.
