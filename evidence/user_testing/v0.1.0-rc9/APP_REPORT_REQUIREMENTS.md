# Per-App Report Requirements (RC9 User Testing)

Each repo report must include these sections.

## Required sections

1. Environment/setup validation
- repository revision and environment details,
- baseline pin confirmation for `v0.1.0-rc9`,
- source mode and dependency install details.

2. Operator workflows exercised
- explicit workflow list,
- command invocations and pass/fail outcomes,
- notable operator UX observations.

3. CLI behavior
- expected/observed command outputs,
- error handling and exit-code behavior,
- behavior drift notes if any.

4. API behavior
- expected/observed API contract behavior,
- compatibility checks with strict common v1 assumptions,
- behavior drift notes if any.

5. Storage / lookup / audit observations (as applicable)
- storage path/read-write observations,
- lookup and audit behavior notes,
- scope statement if not applicable.

6. Defects found
- defect identifier,
- severity,
- clear reproduction steps,
- expected vs observed,
- likely ownership (`m-cache-shared-ext` or consumer repo),
- blocker classification (`none`, `advisory`, `blocking`).

7. Rollback and safety observations
- rollback readiness notes,
- facade/fallback safety notes,
- applicability/authority boundary confirmation.

## File outputs per repo

- markdown report: `apps/<repo>/USER_TEST_REPORT.md`
- machine-readable report: `apps/<repo>/USER_TEST_REPORT.json`
