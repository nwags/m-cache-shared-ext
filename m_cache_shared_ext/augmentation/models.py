from __future__ import annotations

from typing import Any


class _ModelBase:
    """Small pydantic-compatible subset used by strict-v1 consumers."""

    def __init__(self, **kwargs: Any) -> None:
        for key, value in kwargs.items():
            setattr(self, key, value)

    @classmethod
    def model_validate(cls, payload: dict[str, Any]) -> "_ModelBase":
        return cls(**payload)

    def model_dump(self) -> dict[str, Any]:
        return dict(self.__dict__)


class ProducerTargetDescriptor(_ModelBase):
    pass


class ProducerRunSubmission(_ModelBase):
    pass


class ProducerArtifactSubmission(_ModelBase):
    pass


class RunStatusView(_ModelBase):
    pass


class EventsViewRow(_ModelBase):
    pass


class ApiAugmentationMeta(_ModelBase):
    pass


ProducerTargetDescriptorModel = ProducerTargetDescriptor
ProducerRunSubmissionModel = ProducerRunSubmission
ProducerArtifactSubmissionModel = ProducerArtifactSubmission
RunStatusViewModel = RunStatusView
EventsViewRowModel = EventsViewRow


__all__ = [
    "ProducerTargetDescriptor",
    "ProducerRunSubmission",
    "ProducerArtifactSubmission",
    "RunStatusView",
    "EventsViewRow",
    "ApiAugmentationMeta",
    "ProducerTargetDescriptorModel",
    "ProducerRunSubmissionModel",
    "ProducerArtifactSubmissionModel",
    "RunStatusViewModel",
    "EventsViewRowModel",
]
