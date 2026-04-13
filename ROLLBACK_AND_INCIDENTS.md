# Rollback and Incidents

## Rollback rule

Rollback remains simple and conservative:
- repin to prior known-good stable tag,
- preserve consumer facade/fallback safety,
- record incident and recovery steps,
- do not require CLI/API redesign.

## Incident records

Incident records live under `evidence/incidents/` and must include:
- trigger and detection source,
- impacted candidate/stable tag,
- containment action (repin target),
- recovery validation state per consumer repo,
- closure status.

## Decision linkage

Candidate `DECISION.json` must reference rollback/incident records using `rollback_incident_references`.
