# Public API Boundary (Strict Common v1)

Wave 7.2 enforces a strict common v1 API freeze.

## Rules

- No public API broadening in Wave 7.2.
- No opportunistic API additions during first RC execution.
- No runtime redesign in consumer repos as part of this wave.
- No domain-specific logic migration into `m-cache-shared-ext` in this wave.

## RC boundary attestation

Every RC decision record must explicitly attest:
- strict common v1 public API is unchanged,
- pilot vs non-pilot behavior is preserved,
- consumer applicability and authority boundaries are preserved.
