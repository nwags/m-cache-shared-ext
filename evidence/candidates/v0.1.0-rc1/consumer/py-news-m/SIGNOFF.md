# Consumer Signoff Input

- candidate tag: `v0.1.0-rc1`
- repo: `py-news-m`
- release role: `Consumer Validator/Signoff Contributor`
- install method used: existing environment plus package-side editable attempt in this cycle
- status: `block`

## Pin confirmation

- `requirements/m_cache_shared_external.txt` references `m-cache-shared-ext ... @v0.1.0-rc1`.
- `pin_confirmed=true`.

## Validation commands and outcomes

1. `M_CACHE_SHARED_SOURCE=external pytest -q tests/test_m_cache_shared_shim.py` -> fail.
2. `M_CACHE_SHARED_SOURCE=local pytest -q tests/test_m_cache_shared_shim.py` -> fail.
3. `M_CACHE_SHARED_SOURCE=auto pytest -q tests/test_m_cache_shared_shim.py` -> pass.
4. `pytest -q tests/test_m_cache_shared.py tests/test_m_cache_cli.py` -> pass.
5. `pytest -q` -> timeout (`exit 124` under timed execution).

Failure summary:
- shim-mode tests report missing strict external symbols / source-mode expectation mismatches,
- full suite did not complete in bounded runtime.

## Structured signoff

- `validation_status=fail`
- `signoff_state=block`
- `blockers=["B002_VALIDATION_FAILURE_SHIM_EXTERNAL_MODE", "B003_FACADE_MODE_REGRESSION_LOCAL_MODE", "B009_VALIDATION_TIMEOUT_FULL_SUITE"]`
- `warnings=["W010_READONLY_PYTEST_CACHE_WARNING"]`
- `rollback_ready=false`
