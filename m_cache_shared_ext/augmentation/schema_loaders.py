from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Any

_SUBMISSION_SCHEMA_FALLBACKS: dict[str, dict[str, Any]] = {
    "producer-run-submission.schema.json": {
        "type": "object",
        "required": [
            "run_id",
            "domain",
            "resource_family",
            "canonical_key",
            "augmentation_type",
            "source_text_version",
            "producer_kind",
            "producer_name",
            "producer_version",
            "payload_schema_name",
            "payload_schema_version",
            "status",
            "success",
            "reason_code",
        ],
        "properties": {
            "augmentation_type": {
                "enum": ["entity_tagging", "temporal_expression_tagging"],
            },
            "producer_kind": {
                "enum": ["llm", "rules", "hybrid", "manual"],
            },
            "status": {
                "enum": ["queued", "running", "completed", "failed", "deferred", "skipped"],
            },
        },
    },
    "producer-artifact-submission.schema.json": {
        "type": "object",
        "required": [
            "domain",
            "resource_family",
            "canonical_key",
            "augmentation_type",
            "source_text_version",
            "producer_name",
            "producer_version",
            "payload_schema_name",
            "payload_schema_version",
            "success",
        ],
        "properties": {
            "augmentation_type": {
                "enum": ["entity_tagging", "temporal_expression_tagging"],
            },
        },
    },
}


def _iter_schema_bases(wave: int, project_root: str | Path | None) -> list[Path]:
    bases: list[Path] = []
    if project_root is not None:
        bases.append(Path(project_root).resolve() / "schemas" / f"wave{wave}")
    bases.append(Path(__file__).resolve().parent / "schemas" / f"wave{wave}")
    return bases


def _normalize_wave_value(value: int | str | None, *, field_name: str) -> int | None:
    if value is None:
        return None
    if isinstance(value, int):
        return value

    text = str(value).strip().lower()
    if text.startswith("v"):
        text = text[1:]
    if not text or not text.isdigit():
        raise ValueError(f"{field_name} must be an integer wave selector (for example: 3, 4, 'v3', 'v4')")
    return int(text)


def _resolve_wave(*, wave: int | str | None, wave_version: int | str | None) -> int:
    normalized_wave = _normalize_wave_value(wave, field_name="wave")
    normalized_wave_version = _normalize_wave_value(wave_version, field_name="wave_version")

    if normalized_wave is None and normalized_wave_version is None:
        raise TypeError("load_json_schema() missing required keyword argument: 'wave'")
    if (
        normalized_wave is not None
        and normalized_wave_version is not None
        and normalized_wave != normalized_wave_version
    ):
        raise ValueError("wave and wave_version must match when both are provided")
    return normalized_wave if normalized_wave is not None else int(normalized_wave_version)


def load_json_schema(
    *args: Any,
    wave: int | str | None = None,
    schema_filename: str | None = None,
    project_root: str | Path | None = None,
    wave_version: int | str | None = None,
) -> dict[str, Any]:
    """Return a deterministic schema payload for strict-v1 callers.

    If a local schema file exists under `schemas/wave{wave}/`, load it.
    Otherwise return a stable metadata object so callers can proceed without
    domain-specific schema coupling in this shared package.
    """

    if len(args) > 1:
        raise TypeError("load_json_schema() accepts at most 1 positional argument")

    if len(args) == 1:
        positional = args[0]
        if schema_filename is None:
            # Compatibility path for legacy calls like load_json_schema("foo.json", wave=...).
            schema_filename = str(positional)
        elif isinstance(positional, int):
            # Preserve prior compatibility where the wave can be passed positionally.
            if wave is not None and wave != positional:
                raise ValueError("positional wave and wave must match when both are provided")
            wave = positional
        else:
            raise TypeError("load_json_schema() got multiple values for schema_filename")

    if schema_filename is None:
        raise TypeError("load_json_schema() missing required argument: 'schema_filename'")

    resolved_wave = _resolve_wave(wave=wave, wave_version=wave_version)
    for base in _iter_schema_bases(wave=resolved_wave, project_root=project_root):
        candidate = (base / schema_filename).resolve()
        if candidate.is_file():
            return json.loads(candidate.read_text(encoding="utf-8"))
    if schema_filename in _SUBMISSION_SCHEMA_FALLBACKS:
        # Preserve schema-validation failure signaling for strict-v1 submission flows
        # when only the schema filename is known and local schema files are unavailable.
        return deepcopy(_SUBMISSION_SCHEMA_FALLBACKS[schema_filename])
    return {"backend": "external", "wave": resolved_wave, "schema": schema_filename}


def load_shared_schema(*, wave: int, schema_filename: str) -> dict[str, Any]:
    return load_json_schema(wave=wave, schema_filename=schema_filename)


def load_wave4_schema(schema_filename: str) -> dict[str, Any]:
    return load_json_schema(wave=4, schema_filename=schema_filename)


def load_wave5_schema(schema_filename: str) -> dict[str, Any]:
    return load_json_schema(wave=5, schema_filename=schema_filename)


__all__ = [
    "load_json_schema",
    "load_shared_schema",
    "load_wave4_schema",
    "load_wave5_schema",
]
