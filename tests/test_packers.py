from __future__ import annotations

import pytest

from m_cache_shared_ext.augmentation.packers import pack_events_view, pack_run_status_view


def test_pack_run_status_view_accepts_positional_rows() -> None:
    rows = [
        {
            "run_id": "r1",
            "canonical_key": "article:a",
            "augmentation_type": "entity_tagging",
            "source_text_version": "sha256:x",
            "producer_name": "p",
            "producer_version": "1",
            "status": "completed",
            "success": True,
            "reason_code": "completed",
            "persisted_locally": True,
            "domain": "news",
        }
    ]

    packed = pack_run_status_view(rows)
    assert packed[0]["run_id"] == "r1"
    assert packed[0]["domain"] == "news"
    assert packed[0]["idempotency_key"] is None


def test_pack_events_view_accepts_positional_rows_and_sets_event_code() -> None:
    rows = [
        {
            "event_at": "2026-04-08T17:04:00Z",
            "canonical_key": "article:a",
            "status": "completed",
            "producer_name": "p",
        }
    ]

    packed = pack_events_view(rows)
    assert packed[0]["canonical_key"] == "article:a"
    assert packed[0]["event_code"] == "completed"


def test_packers_reject_missing_rows() -> None:
    with pytest.raises(TypeError):
        pack_run_status_view()
    with pytest.raises(TypeError):
        pack_events_view()

