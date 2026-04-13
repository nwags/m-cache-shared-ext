# py-fed-m RC4 Signoff (Lightweight Refresh)

- candidate tag: `v0.1.0-rc4`
- repo: `py-fed-m`
- release role: `Consumer Validator/Signoff Contributor`

## Refresh basis

RC2 companion signoff for `py-fed-m` is green (`pin_confirmed=true`, `validation_status=pass`, `signoff_state=pass`, `rollback_ready=true`).

RC4 shared-package delta is narrowly scoped to news compatibility seams in shared schema loading (`wave_version` and then positional call-shape path) and does not alter `py-fed-m` validation scope (strict applicability, reserved non-pilot submit behavior, strict-v1 boundary, CLI/API invariance).

## RC4 compatibility attestation

- strict-v1 shared API boundary relevant to `py-fed-m` remains compatible,
- no fed-domain runtime semantic redesign was introduced,
- no fed-specific blockers were newly observed in this refresh.

## Machine-readable outcome

- `pin_confirmed=true`
- `validation_status=pass`
- `signoff_state=pass`
- `blockers=[]`
- `warnings=[]`
- `rollback_ready=true`
