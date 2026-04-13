# Consumer Signoff Input

- candidate tag: `v0.1.0-rc2`
- repo: `py-earnings-calls-m`
- release role: `Consumer Validator/Signoff Contributor`
- status: `block`

## Pin confirmation

- pin line remains `@v0.1.0-rc1` in `requirements/m_cache_shared_external.txt`.
- `pin_confirmed=false` for RC2.

## Validation commands and outcomes

- `python -m pip install -e ../m-cache-shared-ext --no-build-isolation` -> fail (read-only site-packages target).
- `pytest -q` -> timeout (`exit 124` under bounded execution).
- `pytest -q tests/test_augmentation_shared_facade.py tests/test_m_cache_shared.py tests/test_wave7_1_lifecycle_artifacts.py tests/test_wave7_2_companion_artifacts.py` -> pass (`25 passed`).
- `M_CACHE_SHARED_SOURCE=external python -c "import py_earnings_calls.augmentation_shared as m; print(m.shared_surface_source())"` -> pass (`external`).

## Structured signoff

- `validation_status=fail`
- `signoff_state=block`
- `rollback_ready=false`
