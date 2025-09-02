from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Tuple

from mus1.plugins.base_plugin import BasePlugin
from mus1.core.metadata import PluginMetadata, ExperimentMetadata, ProjectState


class AssemblySkeleton(BasePlugin):
    """External skeleton project-assembly plugin."""

    def plugin_self_metadata(self) -> PluginMetadata:
        return PluginMetadata(
            name="AssemblySkeleton",
            date_created=datetime.now(),
            version="0.1.0",
            description="Skeleton project assembly plugin with CSV parsing and scan hooks.",
            author="MUS1",
            supported_experiment_types=[],
            supported_experiment_subtypes={},
            supported_processing_stages=[],
            readable_data_formats=["lab_experiments_csv"],
            analysis_capabilities=["assemble_project"],
            plugin_type="importer",
        )

    def readable_data_formats(self) -> List[str]:
        return ["lab_experiments_csv"]

    def analysis_capabilities(self) -> List[str]:
        return ["assemble_project"]

    def validate_experiment(self, experiment: ExperimentMetadata, project_state: ProjectState) -> None:
        return None

    def analyze_experiment(self, experiment: ExperimentMetadata, data_manager: 'DataManager', capability: str) -> Dict[str, Any]:
        return {"status": "failed", "error": "Not applicable for experiment-level", "capability_executed": capability}

    # ---- Project assembly helpers (optional) ----

    def parse_experiments_csv(self, csv_path: Path) -> List[Dict[str, Any]]:
        from .utils import extract_subject_experiment_records
        recs = extract_subject_experiment_records(csv_path)
        out: List[Dict[str, Any]] = []
        for sid, et, dt in recs:
            out.append({"subject_id": sid, "experiment_type": et, "date": dt})
        return out

    def suggest_recording_matches(self, *, project_media_dir: Path, subjects_to_find: List[str]) -> List[Tuple[Path, str]]:
        suggestions: List[Tuple[Path, str]] = []
        try:
            for p in project_media_dir.glob("**/*"):
                if not p.is_file():
                    continue
                name = p.name.lower()
                for sid in subjects_to_find:
                    if sid and sid.lower() in name:
                        suggestions.append((p, sid))
                        break
        except Exception:
            pass
        return suggestions

    def load_scan_hints(self) -> Dict[str, Any]:
        try:
            cfg = Path(__file__).parent / "config.yaml"
            if cfg.exists():
                import yaml
                with open(cfg, "r", encoding="utf-8") as f:
                    data = yaml.safe_load(f) or {}
                return (data.get("scan_hints", {}) or {})
        except Exception:
            pass
        return {}


