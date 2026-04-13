# Consumer Signoff Input

- candidate tag: `v0.1.0-rc1`
- repo: `py-earnings-calls-m`
- release role: `Consumer Validator/Signoff Contributor`
- install method used: `python -m pip install -e ../m-cache-shared-ext` (exact command failed in offline build-isolation mode)
- status: `block`

## Pin confirmation

- `requirements/m_cache_shared_external.txt` references `m-cache-shared-ext ... @v0.1.0-rc1`.
- `pin_confirmed=true`.

## Validation commands and outcomes

1. `pytest -q` -> pass (`163 passed` after editable install fallback without build isolation).
2. `pytest -q tests/test_augmentation_shared_facade.py tests/test_m_cache_shared.py tests/test_wave7_1_lifecycle_artifacts.py tests/test_wave7_2_companion_artifacts.py` -> pass (`25 passed`).
3. `M_CACHE_SHARED_SOURCE=external python -c "import py_earnings_calls.augmentation_shared as m; print(m.shared_surface_source())"` -> fail.

Failure summary:
- external shared import reported missing strict-v1 symbols in `m_cache_shared_ext` for required augmentation surface.

## Structured signoff

- `validation_status=fail`
- `signoff_state=block`
- `blockers=["B002_VALIDATION_FAILURE_REQUIRED_EXTERNAL_IMPORT"]`
- `warnings=["W010_READONLY_PYTEST_CACHE_WARNING"]`
- `rollback_ready=false`
