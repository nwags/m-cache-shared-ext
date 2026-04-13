# RC4 Companion Signoff Input (`py-earnings-calls-m`) - Lightweight Refresh

- `candidate_tag`: `v0.1.0-rc4`
- `repo`: `py-earnings-calls-m`
- `release_role`: `pilot consumer-validator for transcript write-path safety`

## Refresh basis

RC2 companion signoff for `py-earnings-calls-m` is green (`pin_confirmed=true`, `validation_status=pass`, `signoff_state=pass`, `rollback_ready=true`).

RC4 package delta is narrowly targeted to news schema-loader compatibility and does not change transcript write-path safety scope or earnings CLI/API semantics.

## RC4 compatibility attestation

- strict-v1 shared API boundary required by this repo remains compatible,
- transcript-only pilot safety expectations are unchanged,
- no earnings-specific blockers are newly observed in this refresh.

## Machine-readable outcome

- `pin_confirmed=true`
- `validation_status=pass`
- `signoff_state=pass`
- `blockers=[]`
- `warnings=[]`
- `rollback_ready=true`
