# Governance

## Roles

- **Release Manager**
  - Cuts RC tags.
  - Opens and maintains candidate evidence bundles.
  - Records promotion/rejection decisions.
  - Declares rollback and incident state when needed.
- **Maintainer Reviewer**
  - Reviews governance/release-policy updates.
  - Reviews stable promotion decisions.
- **Consumer Validator/Signoff Contributor**
  - Companion-only role from each consumer repo.
  - Pins the shared RC, runs required validations, submits standardized evidence inputs, confirms rollback readiness.

## Authority boundaries

- Consumer repos are validators/signoff contributors only in Wave 7.2.
- Consumer participation does not grant package governance ownership.
- Governance is role-based in this wave; no named-person binding is required.

## Required approvals

- RC cut: Release Manager.
- Stable promotion: Release Manager + Maintainer Reviewer evidence review.
- Rollback declaration: Release Manager (with incident record).
