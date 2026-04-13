# Consumer Signoff Input

- candidate tag: `v0.1.0-rc2`
- repo: `py-fed-m`
- release role: `Consumer Validator/Signoff Contributor`
- status: `block`

## Pin confirmation

- pin line remains `@v0.1.0-rc1` in `requirements/m_cache_shared_external.txt`.
- `pin_confirmed=false` for RC2.

## Validation commands and outcomes

- `python -m pip install -e ../m-cache-shared-ext --no-build-isolation` -> fail (read-only site-packages target).
- `pytest -q tests/test_wave6_external_adoption.py` -> pass.
- `pytest -q tests/test_wave5_contracts.py` -> pass.
- `pytest -q tests/test_wave4_contracts.py` -> timeout (`exit 124`).
- `pytest -q tests/test_m_cache_cli.py` -> pass.

## Structured signoff

- `validation_status=fail`
- `signoff_state=block`
- `rollback_ready=false`
