from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def _parse_object(raw: str) -> dict[str, Any]:
    parsed = json.loads(raw)
    if not isinstance(parsed, dict):
        raise ValueError("Input must decode to a JSON object")
    return parsed


def parse_json_input_payload(*args: Any, **kwargs: Any) -> dict[str, Any]:
    """Accept strict-v1 call patterns across companion repos.

    Supported forms:
    - parse_json_input_payload(path)
    - parse_json_input_payload(json_payload)
    - parse_json_input_payload(path, json_payload)
    - parse_json_input_payload(payload_json=..., payload_file=...)
    """

    payload_json = kwargs.get("payload_json")
    payload_file = kwargs.get("payload_file")

    if len(args) == 1:
        value = args[0]
        if isinstance(value, Path):
            payload_file = value
        elif isinstance(value, str):
            if value.lstrip().startswith("{"):
                payload_json = value
            else:
                payload_file = value
    elif len(args) >= 2:
        first, second = args[0], args[1]
        if first is not None:
            payload_file = first
        if second is not None:
            payload_json = second

    if payload_file is not None and payload_json is not None and str(payload_json).strip():
        raise ValueError("Provide only one of payload_file/input_json or payload_json/json_payload.")

    if payload_file is not None:
        return _parse_object(Path(payload_file).read_text(encoding="utf-8"))

    if payload_json is not None and str(payload_json).strip():
        return _parse_object(str(payload_json))

    raise ValueError("Provide payload_file/input_json or payload_json/json_payload.")
