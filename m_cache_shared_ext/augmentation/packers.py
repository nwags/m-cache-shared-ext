from __future__ import annotations

from typing import Any

from .models import EventsViewRow, RunStatusView


def _optional_text(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    lowered = text.lower()
    if lowered in {"nan", "nat", "none"}:
        return None
    return text


def _optional_bool(value: Any) -> bool | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    return bool(value)


def _resolve_rows(*args: Any, **kwargs: Any) -> list[dict[str, Any]]:
    if len(args) > 1:
        raise TypeError("packer accepts at most 1 positional argument")
    if len(args) == 1 and "rows" in kwargs:
        raise TypeError("packer got multiple values for rows")

    rows = args[0] if len(args) == 1 else kwargs.pop("rows", None)
    if kwargs:
        unexpected = ", ".join(sorted(str(key) for key in kwargs.keys()))
        raise TypeError(f"packer got unexpected keyword arguments: {unexpected}")
    if rows is None:
        raise TypeError("packer missing required argument: 'rows'")
    if not isinstance(rows, list):
        raise TypeError("rows must be a list of dictionaries")
    return [dict(item) for item in rows]


def pack_run_status_view(*args: Any, **kwargs: Any) -> list[dict[str, Any]]:
    rows = _resolve_rows(*args, **kwargs)
    packed: list[dict[str, Any]] = []
    for row in rows:
        view = RunStatusView(
            run_id=str(row.get("run_id") or ""),
            augmentation_type=str(row.get("augmentation_type") or ""),
            canonical_key=str(row.get("canonical_key") or ""),
            source_text_version=str(row.get("source_text_version") or ""),
            producer_name=str(row.get("producer_name") or ""),
            producer_version=str(row.get("producer_version") or ""),
            status=str(row.get("status") or ""),
            success=bool(row.get("success")),
            reason_code=str(row.get("reason_code") or ""),
            persisted_locally=bool(row.get("persisted_locally")),
            idempotency_key=_optional_text(row.get("idempotency_key")),
            augmentation_stale=_optional_bool(row.get("augmentation_stale")),
            last_updated_at=_optional_text(row.get("last_updated_at")),
        )
        merged = dict(row)
        for key, value in view.model_dump().items():
            merged.setdefault(key, value)
        packed.append(merged)
    return packed


def pack_events_view(*args: Any, **kwargs: Any) -> list[dict[str, Any]]:
    rows = _resolve_rows(*args, **kwargs)
    packed: list[dict[str, Any]] = []
    for row in rows:
        event_code = _optional_text(row.get("event_code")) or str(
            row.get("status") or row.get("reason_code") or "event"
        )
        view = EventsViewRow(
            event_at=str(row.get("event_at") or ""),
            event_code=event_code,
            canonical_key=str(row.get("canonical_key") or ""),
            augmentation_type=_optional_text(row.get("augmentation_type")),
            run_id=_optional_text(row.get("run_id")),
            producer_name=_optional_text(row.get("producer_name")),
            producer_version=_optional_text(row.get("producer_version")),
            reason_code=_optional_text(row.get("reason_code")),
            success=_optional_bool(row.get("success")),
        )
        merged = dict(row)
        for key, value in view.model_dump().items():
            merged.setdefault(key, value)
        packed.append(merged)
    return packed
