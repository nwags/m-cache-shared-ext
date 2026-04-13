from __future__ import annotations

import json
from pathlib import Path


def _read_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def test_candidate_and_decision_machine_fields_present() -> None:
    candidates_dir = Path("evidence") / "candidates"
    assert candidates_dir.is_dir()

    for candidate_dir in sorted(p for p in candidates_dir.iterdir() if p.is_dir()):
        candidate = _read_json(candidate_dir / "CANDIDATE.json")
        decision = _read_json(candidate_dir / "DECISION.json")
        summary = _read_json(candidate_dir / "CONSUMER_SIGNOFF_SUMMARY.json")
        rollback = _read_json(candidate_dir / "ROLLBACK_OR_INCIDENT_REFERENCES.json")

        for key in (
            "candidate_tag",
            "public_api_frozen",
            "single_shared_rc_tag_policy",
            "required_consumer_repos",
            "promotion_authority_role",
            "rollback_authority_role",
        ):
            assert key in candidate

        for key in (
            "candidate_tag",
            "decision_status",
            "decision_authority_role",
            "promotion_prerequisites",
            "boundary_attestations",
            "rollback_incident_references",
        ):
            assert key in decision

        for key in (
            "candidate_tag",
            "consumer_signoffs",
            "all_required_consumers_reported",
            "any_blocking_repo",
        ):
            assert key in summary

        for key in (
            "candidate_tag",
            "rollback_ready",
            "rollback_target_tag",
            "open_incidents",
            "incident_record_paths",
        ):
            assert key in rollback


def test_candidate_tag_matches_folder_name() -> None:
    candidates_dir = Path("evidence") / "candidates"
    for candidate_dir in sorted(p for p in candidates_dir.iterdir() if p.is_dir()):
        candidate = _read_json(candidate_dir / "CANDIDATE.json")
        assert candidate["candidate_tag"] == candidate_dir.name
