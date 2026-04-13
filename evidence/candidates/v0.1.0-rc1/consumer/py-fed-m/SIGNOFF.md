# Consumer Signoff Input

- candidate tag: `v0.1.0-rc1`
- repo: `py-fed-m`
- release role: `Consumer Validator/Signoff Contributor`
- install method used: `python -m pip install -e ../m-cache-shared-ext --no-build-isolation` (failed due read-only site-packages path)
- status: `block`

## Pin confirmation

- `requirements/m_cache_shared_external.txt` references `m-cache-shared-ext ... @v0.1.0-rc1`.
- `pin_confirmed=true`.

## Validation commands and outcomes

1. `pytest -q tests/test_wave6_external_adoption.py` -> pass (`7 passed`).
2. `pytest -q tests/test_wave5_contracts.py` -> pass (`5 passed`).
3. `pytest -q tests/test_wave4_contracts.py` -> timeout in bounded execution (`exit 124`).
4. `pytest -q tests/test_m_cache_cli.py` -> pass (`10 passed`).

Failure summary:
- required validation set did not complete cleanly because `tests/test_wave4_contracts.py` timed out,
- package editable-install step could not be completed in this sandbox due read-only target path.

## Structured signoff

- `validation_status=fail`
- `signoff_state=block`
- `blockers=["B009_VALIDATION_TIMEOUT_TEST_WAVE4_CONTRACTS", "B010_RC_INSTALL_STEP_READONLY_FAILURE"]`
- `warnings=["W010_READONLY_PYTEST_CACHE_WARNING"]`
- `rollback_ready=false`
