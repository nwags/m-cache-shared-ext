# Evidence Bundle Root

This directory is the package-side source of truth for RC/stable candidate evidence.

## Planning artifacts

- `evidence/plans/WAVE7_2_EXTERNAL_REPO_EXECUTION_PLAN.json`
- `evidence/plans/<tag>_RC_CANDIDATE_PLAN.json`
- `evidence/plans/<tag>_CONSUMER_COMPANION_PLAN_<repo>.json`
- `evidence/handoffs/WAVE7_2_USER_TESTING_HANDOFF.json`

## Candidate structure

- `evidence/candidates/<tag>/CANDIDATE.json`
- `evidence/candidates/<tag>/PACKAGE_TEST_EVIDENCE.md`
- `evidence/candidates/<tag>/INGESTION_LOG.md`
- `evidence/candidates/<tag>/consumer/<repo>/SIGNOFF.json`
- `evidence/candidates/<tag>/consumer/<repo>/SIGNOFF.md`
- `evidence/candidates/<tag>/CONSUMER_SIGNOFF_SUMMARY.json`
- `evidence/candidates/<tag>/DECISION.json`
- `evidence/candidates/<tag>/DECISION.md`
- `evidence/candidates/<tag>/ROLLBACK_OR_INCIDENT_REFERENCES.json`
- `evidence/candidates/<tag>/ROLLBACK_READINESS.md`

## Post-Promotion User Testing

User-testing artifacts for a promoted baseline are stored outside candidate bundles:

- `evidence/user_testing/<promoted-tag>/BASELINE.json`
- `evidence/user_testing/<promoted-tag>/SHARED_TEST_MATRIX.md`
- `evidence/user_testing/<promoted-tag>/APP_REPORT_REQUIREMENTS.md`
- `evidence/user_testing/<promoted-tag>/SHARED_SUMMARY.json`
- `evidence/user_testing/<promoted-tag>/apps/<repo>/USER_TEST_REPORT.md`
- `evidence/user_testing/<promoted-tag>/apps/<repo>/USER_TEST_REPORT.json`
- `evidence/user_testing/<promoted-tag>/synthesis/RC9_USER_TEST_SYNTHESIS.md`
- `evidence/user_testing/<promoted-tag>/synthesis/RC9_USER_TEST_SYNTHESIS.json`

## Decision-critical machine-readable files

The required JSON files for release decisions are:
- `CANDIDATE.json`
- `CONSUMER_SIGNOFF_SUMMARY.json`
- `DECISION.json`
- `ROLLBACK_OR_INCIDENT_REFERENCES.json`
