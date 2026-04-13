# Incident: RC2 Companion Blockers (2026-04-12)

## Candidate

- `v0.1.0-rc2`

## Summary

RC2 package-side remediation fixed missing strict-v1 external augmentation surface exports and package-side test execution (`pytest -q` now runs and passes), but RC2 is not promotable.

## Blocking conditions

- all required companion repos remain pinned to `v0.1.0-rc1` (`B001_PIN_MISMATCH_RC2_NOT_PINNED`),
- companion validation commands still reported blocking failures/timeouts,
- rollback readiness was not demonstrated as promotable.

## Next-RC focus

- keep strict common v1 API frozen,
- align companion pin references to the next candidate,
- resolve companion validation blockers while preserving facade/fallback and authority boundaries,
- rerun RC lifecycle with complete rollback verification.
