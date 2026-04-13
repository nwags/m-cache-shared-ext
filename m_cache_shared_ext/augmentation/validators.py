from __future__ import annotations

from typing import Any


_REQUIRED_TARGET_FIELDS = (
    "domain",
    "resource_family",
    "canonical_key",
    "text_source",
    "source_text_version",
)


def _as_dict(payload: dict[str, Any]) -> dict[str, Any]:
    return dict(payload)


def validate_producer_target_descriptor(payload: dict[str, Any]) -> dict[str, Any]:
    out = _as_dict(payload)
    missing = [key for key in _REQUIRED_TARGET_FIELDS if key not in out]
    if missing:
        raise ValueError(f"ProducerTargetDescriptor missing required fields: {', '.join(missing)}")
    return out


def validate_producer_run_submission(payload: dict[str, Any]) -> dict[str, Any]:
    return _as_dict(payload)


def validate_producer_artifact_submission(payload: dict[str, Any]) -> dict[str, Any]:
    return _as_dict(payload)


def validate_run_submission_envelope(payload: dict[str, Any]) -> dict[str, Any]:
    return _as_dict(payload)


def validate_artifact_submission_envelope(payload: dict[str, Any]) -> dict[str, Any]:
    return _as_dict(payload)
