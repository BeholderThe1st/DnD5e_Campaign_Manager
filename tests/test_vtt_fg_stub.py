"""Tests for the FGUExporter Phase 1 stub — no API keys, no network, no FGU required."""
from __future__ import annotations

from pathlib import Path

import pytest

from dmops.vtt import VTTExporter
from dmops.vtt.fg import FGUExporter
from dmops.vtt.models import VTTExportBundle


class TestFGUExporterInterface:
    def test_is_vtt_exporter_subclass(self):
        assert issubclass(FGUExporter, VTTExporter)

    def test_implements_model_provider_protocol(self):
        exporter = FGUExporter()
        assert isinstance(exporter, VTTExporter)

    def test_vtt_name(self):
        exporter = FGUExporter()
        assert exporter.vtt_name == "Fantasy Grounds Unity"


class TestFGUExporterStub:
    def test_export_raises_not_implemented(self, tmp_path):
        exporter = FGUExporter()
        bundle = VTTExportBundle(campaign="broken_marches", arc="Arc I", location="Greywatch")
        with pytest.raises(NotImplementedError):
            exporter.export(bundle, tmp_path)

    def test_export_error_message_mentions_skill(self, tmp_path):
        exporter = FGUExporter()
        bundle = VTTExportBundle(campaign="broken_marches", arc="Arc I", location="Greywatch")
        with pytest.raises(NotImplementedError, match="SKILL.md"):
            exporter.export(bundle, tmp_path)

    def test_export_output_dir_not_required_to_exist(self, tmp_path):
        """Stub should raise NotImplementedError before touching the filesystem."""
        exporter = FGUExporter()
        bundle = VTTExportBundle(campaign="broken_marches", arc="Arc I", location="Greywatch")
        nonexistent = tmp_path / "does" / "not" / "exist"
        with pytest.raises(NotImplementedError):
            exporter.export(bundle, nonexistent)
