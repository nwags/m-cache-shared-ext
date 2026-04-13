from __future__ import annotations

from enum import Enum


class AugmentationType(str, Enum):
    """Strict common v1 augmentation type enum."""

    RUN_STATUS = "run_status"
    EVENTS_VIEW = "events_view"


class ProducerKind(str, Enum):
    """Strict common v1 producer kind enum."""

    EARNINGS = "earnings"
    NEWS = "news"
    FED = "fed"
    SEC = "sec"


class RunStatus(str, Enum):
    """Strict common v1 run-status enum."""

    ACCEPTED = "accepted"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
