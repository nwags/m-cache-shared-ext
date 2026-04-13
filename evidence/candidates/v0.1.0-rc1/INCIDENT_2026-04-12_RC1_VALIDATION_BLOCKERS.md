# Incident: RC1 Validation Blockers (2026-04-12)

## Candidate

- `v0.1.0-rc1`

## Summary

The first real shared RC cycle executed end-to-end and ingested all four companion inputs, but promotion is blocked.

## Blocking conditions recorded

- package-side test command did not provide a passing test run (`pytest -q` exit `5`, no tests collected),
- all four required consumer companions reported `signoff_state=block`,
- rollback readiness was not demonstrated as promotable (`rollback_ready=false`).

## Next-RC path

- preserve strict common v1 API freeze,
- address missing strict-v1 external surface required by companion validators,
- ensure package-side validation suite is runnable and passing,
- rerun full RC lifecycle with the next clean RC candidate.
