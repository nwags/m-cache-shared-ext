# Consumer Companion Inputs (Wave 7.2)

Consumer repos are companion-only validators/signoff contributors.

## Required from each consumer repo

- Pin confirmation for the shared RC tag.
- Required validation results.
- Signoff state (`pass`, `warn`, or `block`).
- Blocker/warning summary.
- Rollback readiness confirmation.

## Companion-only boundaries

Consumer repos must not be asked in Wave 7.2 to:
- own package governance,
- perform cleanup/removal waves,
- redesign runtime behavior,
- migrate domain logic into `m-cache-shared-ext`.
