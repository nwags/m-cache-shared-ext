# Release Workflow

Wave 7.2 defines a conservative package-side release lifecycle.

## Single shared RC-tag policy

- One single RC tag must be used across all four consumer repos for the first real shared RC cycle.
- Preferred tag is `v0.1.0-rc1` if not already used as a real package-side candidate.
- If already used, cut the next clean RC (`v0.1.0-rcN`) and record the reason in candidate metadata and decision records.

## First real RC execution sequence

1. Package-side change lands in `m-cache-shared-ext`.
2. Package-side tests pass and evidence is recorded.
3. Shared RC tag is cut.
4. Central evidence bundle is opened for the RC.
5. All four consumer repos pin and validate the same RC.
6. Standardized consumer signoff inputs are ingested into the central bundle.
7. Promotion/rejection decision is recorded.
8. If promoted, stable release may be cut.
9. If rejected, rollback/recovery and next-RC path are recorded.

## Promotion prerequisites

Promotion requires all of:
- package-side tests pass,
- all required consumer validations pass,
- required signoffs are present,
- evidence bundle is complete,
- no unresolved blocking incident.

## Rejection prerequisites

Reject the RC if any of:
- package-side validation fails,
- any required consumer repo blocks,
- evidence bundle is incomplete,
- applicability/authority drift is detected,
- rollback readiness cannot be demonstrated.
