from __future__ import annotations

import importlib


def test_package_import_sanity() -> None:
    pkg = importlib.import_module("m_cache_shared_ext")
    aug = importlib.import_module("m_cache_shared_ext.augmentation")
    assert pkg is not None
    assert aug is not None


def test_strict_v1_surface_available_on_root_and_augmentation() -> None:
    pkg = importlib.import_module("m_cache_shared_ext")
    aug = importlib.import_module("m_cache_shared_ext.augmentation")
    required = (
        "ProducerTargetDescriptor",
        "ProducerRunSubmission",
        "ProducerArtifactSubmission",
        "RunStatusView",
        "EventsViewRow",
        "ApiAugmentationMeta",
        "AugmentationType",
        "ProducerKind",
        "RunStatus",
        "validate_producer_target_descriptor",
        "validate_producer_run_submission",
        "validate_producer_artifact_submission",
        "validate_run_submission_envelope",
        "validate_artifact_submission_envelope",
        "load_json_schema",
        "pack_run_status_view",
        "pack_events_view",
        "parse_json_input_payload",
    )
    for symbol in required:
        assert hasattr(aug, symbol), symbol
        assert hasattr(pkg, symbol), symbol


def test_strict_v1_submodules_importable() -> None:
    for mod in (
        "m_cache_shared_ext.augmentation.enums",
        "m_cache_shared_ext.augmentation.models",
        "m_cache_shared_ext.augmentation.validators",
        "m_cache_shared_ext.augmentation.schema_loaders",
        "m_cache_shared_ext.augmentation.packers",
        "m_cache_shared_ext.augmentation.cli_helpers",
    ):
        assert importlib.import_module(mod) is not None
