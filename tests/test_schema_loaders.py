from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from m_cache_shared_ext.augmentation.schema_loaders import load_json_schema


def _validate_outer_metadata_shape_local(payload: dict[str, Any], *, schema: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    required = schema.get("required", [])
    for key in required:
        if key not in payload:
            errors.append(f"missing_required:{key}")
    properties = schema.get("properties", {})
    for key, spec in properties.items():
        if key not in payload:
            continue
        enum_values = spec.get("enum")
        if enum_values is not None and payload[key] is not None and payload[key] not in enum_values:
            errors.append(f"invalid_enum:{key}")
    return errors


def test_load_json_schema_accepts_project_root_and_loads_file(tmp_path: Path) -> None:
    schema_dir = tmp_path / "schemas" / "wave7"
    schema_dir.mkdir(parents=True)
    schema_path = schema_dir / "news_schema.json"
    schema_path.write_text(json.dumps({"source": "project-root", "ok": True}), encoding="utf-8")

    loaded = load_json_schema(
        wave=7,
        schema_filename="news_schema.json",
        project_root=tmp_path,
    )

    assert loaded == {"source": "project-root", "ok": True}


def test_load_json_schema_project_root_missing_keeps_stable_fallback(tmp_path: Path) -> None:
    loaded = load_json_schema(
        wave=7,
        schema_filename="missing.json",
        project_root=tmp_path,
    )

    assert loaded == {"backend": "external", "wave": 7, "schema": "missing.json"}


def test_load_json_schema_accepts_wave_version_alias_with_project_root(tmp_path: Path) -> None:
    schema_dir = tmp_path / "schemas" / "wave7"
    schema_dir.mkdir(parents=True)
    schema_path = schema_dir / "news_schema.json"
    schema_path.write_text(json.dumps({"source": "wave-version-alias"}), encoding="utf-8")

    loaded = load_json_schema(
        wave_version=7,
        schema_filename="news_schema.json",
        project_root=tmp_path,
    )

    assert loaded == {"source": "wave-version-alias"}


def test_load_json_schema_accepts_positional_schema_filename_with_wave_version(
    tmp_path: Path,
) -> None:
    schema_dir = tmp_path / "schemas" / "wave7"
    schema_dir.mkdir(parents=True)
    schema_path = schema_dir / "news_schema.json"
    schema_path.write_text(json.dumps({"source": "positional-schema-name"}), encoding="utf-8")

    loaded = load_json_schema(
        "news_schema.json",
        wave_version=7,
        project_root=tmp_path,
    )

    assert loaded == {"source": "positional-schema-name"}


def test_load_json_schema_wave_and_wave_version_mismatch_raises() -> None:
    try:
        load_json_schema(
            wave=4,
            wave_version=5,
            schema_filename="missing.json",
        )
    except ValueError as exc:
        assert "must match" in str(exc)
    else:
        raise AssertionError("Expected ValueError for mismatched wave and wave_version")


def test_load_json_schema_accepts_positional_wave_with_project_root(tmp_path: Path) -> None:
    schema_dir = tmp_path / "schemas" / "wave6"
    schema_dir.mkdir(parents=True)
    schema_path = schema_dir / "news_schema.json"
    schema_path.write_text(json.dumps({"source": "positional-wave"}), encoding="utf-8")

    loaded = load_json_schema(
        6,
        schema_filename="news_schema.json",
        project_root=tmp_path,
    )

    assert loaded == {"source": "positional-wave"}


def test_load_json_schema_positional_wave_and_wave_version_mismatch_raises() -> None:
    try:
        load_json_schema(
            6,
            schema_filename="missing.json",
            wave_version=7,
        )
    except ValueError as exc:
        assert "must match" in str(exc)
    else:
        raise AssertionError("Expected ValueError for mismatched positional wave and wave_version")


def test_load_json_schema_missing_schema_filename_raises() -> None:
    try:
        load_json_schema(wave=7)
    except TypeError as exc:
        assert "schema_filename" in str(exc)
    else:
        raise AssertionError("Expected TypeError for missing schema_filename")


def test_load_json_schema_conflicting_schema_filename_forms_raise() -> None:
    try:
        load_json_schema(
            "a.json",
            wave=7,
            schema_filename="b.json",
        )
    except TypeError as exc:
        assert "multiple values for schema_filename" in str(exc)
    else:
        raise AssertionError("Expected TypeError for conflicting schema_filename inputs")


def test_load_json_schema_supports_required_wave_selector_forms(tmp_path: Path) -> None:
    wave3_dir = tmp_path / "schemas" / "wave3"
    wave4_dir = tmp_path / "schemas" / "wave4"
    wave3_dir.mkdir(parents=True)
    wave4_dir.mkdir(parents=True)
    (wave3_dir / "selector.json").write_text(json.dumps({"selected_wave": 3}), encoding="utf-8")
    (wave4_dir / "selector.json").write_text(json.dumps({"selected_wave": 4}), encoding="utf-8")

    assert load_json_schema(
        schema_filename="selector.json",
        wave=3,
        project_root=tmp_path,
    ) == {"selected_wave": 3}
    assert load_json_schema(
        schema_filename="selector.json",
        wave=4,
        project_root=tmp_path,
    ) == {"selected_wave": 4}
    assert load_json_schema(
        schema_filename="selector.json",
        wave_version=3,
        project_root=tmp_path,
    ) == {"selected_wave": 3}
    assert load_json_schema(
        schema_filename="selector.json",
        wave_version=4,
        project_root=tmp_path,
    ) == {"selected_wave": 4}
    assert load_json_schema(
        schema_filename="selector.json",
        wave_version="3",
        project_root=tmp_path,
    ) == {"selected_wave": 3}
    assert load_json_schema(
        schema_filename="selector.json",
        wave_version="4",
        project_root=tmp_path,
    ) == {"selected_wave": 4}
    assert load_json_schema(
        schema_filename="selector.json",
        wave_version="v3",
        project_root=tmp_path,
    ) == {"selected_wave": 3}
    assert load_json_schema(
        schema_filename="selector.json",
        wave_version="v4",
        project_root=tmp_path,
    ) == {"selected_wave": 4}
    assert load_json_schema(
        "selector.json",
        wave_version="v4",
        project_root=tmp_path,
    ) == {"selected_wave": 4}


def test_load_json_schema_invalid_wave_version_string_raises() -> None:
    try:
        load_json_schema(
            "selector.json",
            wave_version="vx",
            project_root=Path("."),
        )
    except ValueError as exc:
        assert "wave_version must be" in str(exc)
    else:
        raise AssertionError("Expected ValueError for invalid wave_version string")


def test_load_json_schema_submission_fallback_preserves_validation_failure_semantics(tmp_path: Path) -> None:
    schema = load_json_schema(
        "producer-run-submission.schema.json",
        wave_version="v4",
        project_root=tmp_path,
    )
    errors = _validate_outer_metadata_shape_local(
        {"domain": "news", "resource_family": "articles"},
        schema=schema,
    )

    assert errors
    assert any(err.startswith("missing_required:") for err in errors)
