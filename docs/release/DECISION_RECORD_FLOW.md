# Promotion / Rejection / Rollback Record Flow

## Records used

- `evidence/candidates/<tag>/DECISION.json` (machine-readable decision summary)
- `evidence/candidates/<tag>/DECISION.md` (operator narrative)
- `evidence/candidates/<tag>/ROLLBACK_OR_INCIDENT_REFERENCES.json` (machine-readable rollback/incident links)
- `evidence/incidents/<incident-id>.md` (incident detail when needed)

## Flow

1. Keep `DECISION.json` at `pending` while evidence ingestion is incomplete.
2. Update prerequisite booleans as package tests and consumer signoffs land.
3. If all prerequisites pass and no blocking incident is open, set `decision_status` to `promoted`.
4. If any rejection condition is met, set `decision_status` to `rejected` and create/attach incident record references.
5. Keep `DECISION.md` synchronized with JSON status for operator clarity.
6. For rollback, update `ROLLBACK_OR_INCIDENT_REFERENCES.json` with rollback target and incident paths.
