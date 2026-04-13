# Consumer Signoff Input

- candidate tag: `v0.1.0-rc1`
- repo: `py-sec-edgar-m`
- release role: `Consumer Validator/Signoff Contributor`
- install method used: `python -m pip install -e ../m-cache-shared-ext --no-build-isolation` (failed due read-only site-packages path)
- status: `block`

## Pin confirmation

- `requirements/m_cache_shared_external.txt` references `m-cache-shared-ext ... @v0.1.0-rc1`.
- `pin_confirmed=true`.

## Validation commands and outcomes

1. `pytest -q` -> fail (`1 failed, 289 passed`; failure in external shared facade test).
2. `pytest -q tests/test_wave6_external_shared_facade.py tests/test_m_cache_cli.py tests/test_wave4_protocol_readonly.py tests/test_api_augmentations.py` -> fail (`1 failed, 24 passed`).
3. `M_CACHE_SHARED_SOURCE=external pytest -q tests/test_wave6_external_shared_facade.py` -> fail during collection/import.

Failure summary:
- external shared facade contract fails because expected modules/symbols under `m_cache_shared_ext.augmentation.*` are missing.

## Structured signoff

- `validation_status=failed`
- `signoff_state=block`
- `blockers=["B002_VALIDATION_FAILURE_EXTERNAL_SHARED_CONTRACT", "B010_RC_INSTALL_STEP_READONLY_FAILURE"]`
- `warnings=["W010_READONLY_PYTEST_CACHE_WARNING"]`
- `rollback_ready=false`
