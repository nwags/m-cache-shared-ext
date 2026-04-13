# m-cache-shared-ext

Canonical external shared package repo for the strict common v1 subset used by:
- `py-sec-edgar-m`
- `py-earnings-calls-m`
- `py-fed-m`
- `py-news-m`

Wave 7.2 scope in this repo is package-repo execution hardening only:
- package governance and release workflow,
- first real shared RC execution path,
- central evidence bundle and signoff ingestion,
- promotion/rejection/rollback decision records,
- explicit user-testing handoff gate artifact.

Out of scope in Wave 7.2:
- public API broadening,
- consumer-repo cleanup/removal,
- consumer runtime behavior redesign,
- domain-logic migration into this package.

## Core docs

- `GOVERNANCE.md`
- `PUBLIC_API_BOUNDARY.md`
- `RELEASE_WORKFLOW.md`
- `COMPATIBILITY_POLICY.md`
- `ROLLBACK_AND_INCIDENTS.md`
- `CHANGELOG.md`
- `evidence/README.md`

## First real shared RC in Wave 7.2

The first shared RC policy and execution path are defined in:
- `RELEASE_WORKFLOW.md`
- `docs/release/FIRST_REAL_SHARED_RC_EXECUTION.md`

## Strict Common v1 External Surface

`m_cache_shared_ext.augmentation` exposes the strict common v1 subset required by companion validators:
- models: `ProducerTargetDescriptor`, `ProducerRunSubmission`, `ProducerArtifactSubmission`, `RunStatusView`, `EventsViewRow`, `ApiAugmentationMeta`
- enums: `AugmentationType`, `ProducerKind`, `RunStatus`
- validators: `validate_producer_target_descriptor`, `validate_producer_run_submission`, `validate_producer_artifact_submission`, `validate_run_submission_envelope`, `validate_artifact_submission_envelope`
- helpers: `load_json_schema`, `pack_run_status_view`, `pack_events_view`, `parse_json_input_payload`
