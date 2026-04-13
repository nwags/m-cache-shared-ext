# Consumer Signoff Input

- candidate tag: `v0.1.0-rc2`
- repo: `py-sec-edgar-m`
- release role: `Consumer Validator/Signoff Contributor`
- status: `block`

## Pin confirmation

- pin line remains `@v0.1.0-rc1` in `requirements/m_cache_shared_external.txt`.
- `pin_confirmed=false` for RC2.

## Validation commands and outcomes

- `python -m pip install -e ../m-cache-shared-ext --no-build-isolation` -> fail (read-only site-packages target).
- `pytest -q` -> fail (`3 failed, 287 passed`).
- `pytest -q tests/test_wave6_external_shared_facade.py tests/test_m_cache_cli.py tests/test_wave4_protocol_readonly.py tests/test_api_augmentations.py` -> fail (`1 failed, 24 passed`).
- `M_CACHE_SHARED_SOURCE=external pytest -q tests/test_wave6_external_shared_facade.py` -> fail (`1 failed, 4 passed`).

## Structured signoff

- `validation_status=failed`
- `signoff_state=block`
- `rollback_ready=false`
