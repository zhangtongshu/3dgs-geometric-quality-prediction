from pathlib import Path

import build_units
import explain
import export_layer
import extract_features
import train_predictor


def test_demo_pipeline_runs(tmp_path, monkeypatch):
    root = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(root)
    config = root / "configs" / "example.yaml"

    build_units.run(str(config))
    extract_features.run(str(config))
    train_predictor.run(str(config))
    explain.run(str(config))
    export_layer.run(str(config))

    assert (root / "outputs" / "tables" / "features.csv").exists()
    assert (root / "outputs" / "tables" / "predictions.csv").exists()
    assert (root / "outputs" / "explanations" / "feature_importance.json").exists()
    assert (root / "outputs" / "gis" / "quality_layer.geojson").exists()
