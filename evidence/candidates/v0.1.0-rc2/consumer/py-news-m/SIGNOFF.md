# Consumer Signoff Input

- candidate tag: `v0.1.0-rc2`
- repo: `py-news-m`
- release role: `Consumer Validator/Signoff Contributor`
- status: `block`

## Pin confirmation

- pin line remains `@v0.1.0-rc1` in `requirements/m_cache_shared_external.txt`.
- `pin_confirmed=false` for RC2.

## Validation commands and outcomes

- `M_CACHE_SHARED_SOURCE=external pytest -q tests/test_m_cache_shared_shim.py` -> fail.
- `M_CACHE_SHARED_SOURCE=local pytest -q tests/test_m_cache_shared_shim.py` -> fail.
- `M_CACHE_SHARED_SOURCE=auto pytest -q tests/test_m_cache_shared_shim.py` -> pass.
- `pytest -q tests/test_m_cache_shared.py tests/test_m_cache_cli.py` -> fail (`5 failed, 17 passed`).
- `pytest -q` -> timeout (`exit 124`).

## Structured signoff

- `validation_status=fail`
- `signoff_state=block`
- `rollback_ready=false`
