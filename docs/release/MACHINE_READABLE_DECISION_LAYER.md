# Machine-Readable Decision-Critical Layer

Narrative/operator context stays in markdown files. Decision-critical metadata is stored in JSON files in each candidate bundle.

## Required JSON files

- `CANDIDATE.json`
- `CONSUMER_SIGNOFF_SUMMARY.json`
- `DECISION.json`
- `ROLLBACK_OR_INCIDENT_REFERENCES.json`

## Required fields by file

### `CANDIDATE.json`
- `candidate_tag`
- `public_api_frozen`
- `single_shared_rc_tag_policy`
- `required_consumer_repos`
- `promotion_authority_role`
- `rollback_authority_role`

### `CONSUMER_SIGNOFF_SUMMARY.json`
- `candidate_tag`
- `consumer_signoffs` (one entry per required repo)
- `all_required_consumers_reported`
- `any_blocking_repo`

### `DECISION.json`
- `candidate_tag`
- `decision_status` (`pending`, `promoted`, `rejected`)
- `decision_authority_role`
- `promotion_prerequisites`
- `boundary_attestations`
- `rollback_incident_references`

### `ROLLBACK_OR_INCIDENT_REFERENCES.json`
- `candidate_tag`
- `rollback_ready`
- `rollback_target_tag`
- `open_incidents`
- `incident_record_paths`
